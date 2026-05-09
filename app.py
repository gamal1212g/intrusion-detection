from flask import Flask, render_template, jsonify, request, redirect, url_for, session, abort
from flask_socketio import SocketIO
import json
import os
import re
import secrets
from collections import Counter
from datetime import datetime

from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
import joblib
from dotenv import load_dotenv
import stripe

from urllib.parse import urlparse, unquote

import time

from train import train_model
from auth import login_required
from db import (
	delete_reservation_by_id,
	get_reservation_by_id,
	get_reservation_by_number,
	init_db,
	list_reservations,
	mark_reservation_paid_by_session,
	create_reservation,
	seed_owner_admin,
	update_reservation_checkout_session,
	verify_admin_credentials,
)

# Load environment variables from .env if present
load_dotenv()

# Creating a Socket-IO Wrapper for Flask Application
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "change-this-secret")
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
socketio = SocketIO(app)
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "")

PLAN_CATALOG = {
	"STARTER_MONTHLY": {
		"name": "Starter",
		"price_egp": 2999,
		"billing_cycle": "monthly",
		"description": "Best for schools and small communities.",
	},
	"BUSINESS_MONTHLY": {
		"name": "Business",
		"price_egp": 7999,
		"billing_cycle": "monthly",
		"description": "Best for SMEs and factories.",
	},
	"ENTERPRISE_YEARLY": {
		"name": "Enterprise",
		"price_egp": 24999,
		"billing_cycle": "yearly",
		"description": "Best for large organizations and groups.",
	},
}

COMPANY_TYPES = [
	"School",
	"Factory",
	"Company",
	"Hospital",
	"Government",
	"Non-Profit",
	"Community",
	"Other",
]

COUNTRIES = [
	"Egypt",
	"Saudi Arabia",
	"United Arab Emirates",
	"Qatar",
	"Kuwait",
	"Bahrain",
	"Oman",
	"Jordan",
	"Morocco",
	"Tunisia",
	"Libya",
	"Sudan",
	"Turkey",
	"Germany",
	"United Kingdom",
	"United States",
	"Canada",
	"Other",
]

COUNTRY_CODE_BY_NAME = {
	"Egypt": "eg",
	"Saudi Arabia": "sa",
	"United Arab Emirates": "ae",
	"Qatar": "qa",
	"Kuwait": "kw",
	"Bahrain": "bh",
	"Oman": "om",
	"Jordan": "jo",
	"Morocco": "ma",
	"Tunisia": "tn",
	"Libya": "ly",
	"Sudan": "sd",
	"Turkey": "tr",
	"Germany": "de",
	"United Kingdom": "gb",
	"United States": "us",
	"Canada": "ca",
	"Other": "un",
}


def country_flag_emoji(country_code):
	if not country_code or len(country_code) != 2:
		return "🌍"
	base = ord("🇦") - ord("A")
	cc = country_code.upper()
	if not cc.isalpha():
		return "🌍"
	return chr(base + ord(cc[0])) + chr(base + ord(cc[1]))


COUNTRY_OPTIONS = [
	{
		"name": c,
		"code": COUNTRY_CODE_BY_NAME.get(c, ""),
		"flag": country_flag_emoji(COUNTRY_CODE_BY_NAME.get(c, "")),
	}
	for c in COUNTRIES
]

# Reading all user-defined rules and parsing them
with open("rules.json", "r", encoding="utf-8") as rfile:
	rules = json.loads(rfile.read())


def init_storage():
	init_db()
	owner_email = os.environ.get("OWNER_ADMIN_EMAIL", "owner@diffai.local")
	owner_password = os.environ.get("OWNER_ADMIN_PASSWORD", "ChangeMe123!")
	seed_owner_admin(owner_email, owner_password, int(time.time()))


def get_csrf_token():
	token = session.get("_csrf_token")
	if not token:
		token = secrets.token_urlsafe(24)
		session["_csrf_token"] = token
	return token


def check_csrf():
	token = request.form.get("csrf_token", "")
	session_token = session.get("_csrf_token", "")
	return bool(token and session_token and secrets.compare_digest(token, session_token))


app.jinja_env.globals["csrf_token"] = get_csrf_token
init_storage()


def stripe_enabled():
	secret_key = os.environ.get("STRIPE_SECRET_KEY", "").strip()
	webhook_secret = os.environ.get("STRIPE_WEBHOOK_SECRET", "").strip()
	return secret_key.startswith("sk_") and webhook_secret.startswith("whsec_")


def stripe_config_error():
	secret_key = os.environ.get("STRIPE_SECRET_KEY", "").strip()
	webhook_secret = os.environ.get("STRIPE_WEBHOOK_SECRET", "").strip()
	if not secret_key:
		return "STRIPE_SECRET_KEY is missing in .env"
	if not secret_key.startswith("sk_"):
		return "STRIPE_SECRET_KEY must start with sk_ (you are using a non-secret key)."
	if not webhook_secret:
		return "STRIPE_WEBHOOK_SECRET is missing in .env"
	if not webhook_secret.startswith("whsec_"):
		return "STRIPE_WEBHOOK_SECRET must start with whsec_."
	return ""


def generate_reservation_number():
	date_part = datetime.utcnow().strftime("%Y%m%d")
	for _ in range(20):
		suffix = f"{secrets.randbelow(10000):04d}"
		candidate = f"DFI-{date_part}-{suffix}"
		if not get_reservation_by_number(candidate):
			return candidate
	raise RuntimeError("Could not generate unique reservation number")


def validate_registration_form(form):
	data = {
		"full_name": form.get("full_name", "").strip(),
		"email": form.get("email", "").strip().lower(),
		"phone": form.get("phone", "").strip(),
		"company_name": form.get("company_name", "").strip(),
		"company_type": form.get("company_type", "").strip(),
		"country": form.get("country", "").strip(),
		"plan_code": form.get("plan_code", "").strip(),
	}
	errors = []
	for key in ["full_name", "email", "phone", "company_name", "company_type", "country", "plan_code"]:
		if not data[key]:
			errors.append(f"{key.replace('_', ' ').title()} is required.")

	if data["email"] and not re.match(r"^[^@]+@[^@]+\.[^@]+$", data["email"]):
		errors.append("Email format is invalid.")

	if data["company_type"] and data["company_type"] not in COMPANY_TYPES:
		errors.append("Company type is invalid.")
	if data["plan_code"] and data["plan_code"] not in PLAN_CATALOG:
		errors.append("Plan is invalid.")

	return data, errors

# Debug Output for MITMProxy Connection
@socketio.on('connect', namespace="/")
def connect_handle():
    print("Proxy Connected")

# Debug Output for Frontend Connection
@socketio.on('connect', namespace="/web")
def connect_handle_web():
    print("Web Connected")


# Function to make predictions using our AI Model 
def predict(url):
	parsed_url=urlparse(url) #decoding URL
	url=parsed_url.path+parsed_url.params+parsed_url.query+parsed_url.fragment

	url=unquote(url)

	model, vectorizer=joblib.load('model.joblib') #loading saved model
	test=[{
		'url':url
	}]
	df=pd.DataFrame(test)
	X=vectorizer.transform(df['url'])

	# making a prediction on our new data
	y_pred=model.predict(X)

	if y_pred==1:
		return True
	else:
		return False

# Function to match user-defined rules and AI-based detection
def check_alert(data):
	log={'time': str(int(time.time()))}
	writeFlag=False
	threat_object = data.get('threat_object')
	
	# Decode URL for better pattern matching
	url_to_check = data.get('url', '')
	decoded_url = unquote(url_to_check)
	
	# First, check all user-defined rules
	for rule in rules:
		flag=True
		for key, value in rule.items():
			if key!='alert' and key!='headers':
				if key not in data:
					flag=False
					break
				# Check both original and decoded URL (case-insensitive)
				field_value = data[key].lower() if isinstance(data[key], str) else str(data[key]).lower()
				value_lower = value.lower()
				if key == 'url':
					# Check both encoded and decoded versions (case-insensitive)
					decoded_lower = decoded_url.lower()
					if value_lower not in field_value and value_lower not in decoded_lower:
						flag=False
						break
				else:
					if value_lower not in field_value:
						flag=False
						break

		if 'headers' in rule:
			for key, value in rule['headers'].items():
				if key not in data['headers']:
					flag=False
					break
				if value not in data['headers'][key]:
					flag=False
					break

		# If rule matches, trigger alert and return (don't check AI)
		if flag:
			socketio.emit('new_alert', {
				'alert': rule['alert'],
				'url': data.get('url', 'N/A'),
				'method': data.get('method', 'N/A'),
				'time': log['time'],
				'threat_object': threat_object
			}, namespace="/web")
			log['alert']=rule['alert']
			log['url']=data.get('url', 'N/A')
			writeFlag=True
			# Log and return - rule-based detection takes priority
			with open("alert.log", "a") as logfile:
				logfile.write(log['time']+" - "+log['alert']+" - URL: "+log['url']+"\n")
			return

	# If no rule matched, check AI-based detection
	try:
		# Use decoded URL for AI prediction
		pred=predict(decoded_url if decoded_url else data['url'])
		if pred:
			alert_msg = '[!] AI detected an anomaly with URL '+data['url']
			socketio.emit('new_alert', {
				'alert': alert_msg,
				'url': data.get('url', 'N/A'),
				'method': data.get('method', 'N/A'),
				'time': log['time'],
				'threat_object': threat_object
			}, namespace="/web")
			log['alert']=alert_msg
			log['url']=data.get('url', 'N/A')
			writeFlag=True
			with open("alert.log", "a") as logfile:
				logfile.write(log['time']+" - "+log['alert']+" - URL: "+log['url']+"\n")
			print(f"AI Alert triggered for: {data['url']}")
		else:
			print(f"No alert triggered for: {data['url']}")
	except Exception as e:
		print(f"Error in AI prediction: {e}")

# socket io event handler for new request 
@socketio.on('request', namespace="/")
def handle_request(data):
    # Debug: print received request
    print(f"Received request: {data.get('method', 'N/A')} {data.get('url', 'N/A')}")
    check_alert(dict(data))

# socket io event handler  for training model
@socketio.on('train', namespace="/web")
def handle_train(data):
    socketio.emit("train_log", {'log':"Processing... It is advised not to change the page during training. It may result in a crash."}, namespace="/web")
    socketio.start_background_task(train_model, data['goodpath'], data['badpath'])
    socketio.emit("train_log", {'log': ""}, namespace="/web")
    socketio.emit("train_log", {'log': "Model trained successfully"}, namespace="/web")

# ── Helper: parse alert.log into structured data ──────────────────────
def parse_alert_log():
	entries = []
	log_path = os.path.join(os.path.dirname(__file__), "alert.log")
	if not os.path.exists(log_path):
		return entries

	# Patterns: with URL and without URL
	pattern_with_url = re.compile(r'^(\d+)\s*-\s*(.+?)\s*-\s*URL:\s*(.+)$')
	pattern_no_url   = re.compile(r'^(\d+)\s*-\s*(.+)$')

	with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
		for line in f:
			line = line.strip()
			if not line:
				continue
			m = pattern_with_url.match(line)
			if m:
				entries.append({
					'timestamp': int(m.group(1)),
					'alert': m.group(2).strip(),
					'url': m.group(3).strip()
				})
			else:
				m2 = pattern_no_url.match(line)
				if m2:
					entries.append({
						'timestamp': int(m2.group(1)),
						'alert': m2.group(2).strip(),
						'url': 'N/A'
					})
	return entries


def categorize_alert(alert_text):
	"""Map an alert message to a high-level attack category."""
	text = alert_text.lower()
	if 'sql injection' in text or 'union' in text or 'drop table' in text or 'insert' in text or 'update' in text or 'delete' in text or 'select' in text or 'comment injection' in text or 'boolean' in text or 'blind' in text or "or condition" in text:
		return 'SQL Injection'
	if 'xss' in text or 'script' in text or 'onerror' in text or 'svg' in text or 'base64' in text:
		return 'XSS'
	if 'command injection' in text:
		return 'Command Injection'
	if 'path traversal' in text:
		return 'Path Traversal'
	if 'ldap' in text:
		return 'LDAP Injection'
	if 'xml' in text:
		return 'XML Injection'
	if 'ssi' in text:
		return 'SSI Injection'
	if 'ai detected' in text:
		return 'AI Detection'
	return 'Other'


# ── API: logs with statistics ─────────────────────────────────────────
@app.route("/api/logs")
def api_logs():
	entries = parse_alert_log()

	# Build per-entry response with category + readable time
	logs = []
	category_counter = Counter()
	date_counter = Counter()
	url_counter = Counter()

	now_ts = int(time.time())
	today_start = int(datetime(datetime.now().year, datetime.now().month, datetime.now().day).timestamp())

	alerts_today = 0

	for e in entries:
		cat = categorize_alert(e['alert'])
		category_counter[cat] += 1
		try:
			dt = datetime.fromtimestamp(e['timestamp'])
			date_key = dt.strftime('%Y-%m-%d')
		except Exception:
			date_key = 'Unknown'
			dt = None
		date_counter[date_key] += 1

		if e['url'] != 'N/A':
			url_counter[e['url']] += 1

		if e['timestamp'] >= today_start:
			alerts_today += 1

		logs.append({
			'timestamp': e['timestamp'],
			'time_readable': dt.strftime('%Y-%m-%d %H:%M:%S') if dt else 'N/A',
			'alert': e['alert'],
			'url': e['url'],
			'category': cat
		})

	# Most common attack
	most_common = category_counter.most_common(1)
	most_common_attack = most_common[0][0] if most_common else 'N/A'

	return jsonify({
		'logs': logs,
		'stats': {
			'total': len(logs),
			'today': alerts_today,
			'most_common_attack': most_common_attack,
			'unique_urls': len(url_counter),
			'categories': dict(category_counter),
			'by_date': dict(date_counter),
			'top_urls': dict(url_counter.most_common(10))
		}
	})


# ── Routes ────────────────────────────────────────────────────────────
@app.route("/")
def landing():
	return render_template("landing.html", plans=PLAN_CATALOG)


@app.route("/register")
def register():
	warn_message = request.args.get("warn", "").strip()
	config_error = stripe_config_error()
	if config_error:
		warn_message = config_error
	return render_template(
		"register.html",
		plans=PLAN_CATALOG,
		company_types=COMPANY_TYPES,
		countries=COUNTRIES,
		country_options=COUNTRY_OPTIONS,
		errors=[],
		form_data={},
		stripe_enabled=stripe_enabled(),
		warn_message=warn_message,
	)


@app.route("/api/reservations/create", methods=["POST"])
def create_reservation_request():
	if not check_csrf():
		abort(403)

	data, errors = validate_registration_form(request.form)
	if errors:
		return render_template(
			"register.html",
			plans=PLAN_CATALOG,
			company_types=COMPANY_TYPES,
			countries=COUNTRIES,
			country_options=COUNTRY_OPTIONS,
			errors=errors,
			form_data=data,
			stripe_enabled=stripe_enabled(),
		), 400

	plan = PLAN_CATALOG[data["plan_code"]]
	reservation_number = generate_reservation_number()
	create_reservation({
		"reservation_number": reservation_number,
		"full_name": data["full_name"],
		"email": data["email"],
		"phone": data["phone"],
		"company_name": data["company_name"],
		"company_type": data["company_type"],
		"country": data["country"],
		"plan_code": data["plan_code"],
		"plan_name": plan["name"],
		"plan_price_egp": plan["price_egp"],
		"billing_cycle": plan["billing_cycle"],
		"status": "pending_contact",
		"created_at": int(time.time()),
	})
	return redirect(url_for("reservation_success", reservation_number=reservation_number))


@app.route("/api/payments/create-checkout", methods=["POST"])
def create_checkout():
	if not check_csrf():
		abort(403)
	if not stripe_enabled():
		return render_template(
			"register.html",
			plans=PLAN_CATALOG,
			company_types=COMPANY_TYPES,
			countries=COUNTRIES,
			country_options=COUNTRY_OPTIONS,
			errors=[stripe_config_error() or "Stripe is not configured yet. Please use reserve-only option."],
			form_data={k: request.form.get(k, "") for k in ["full_name", "email", "phone", "company_name", "company_type", "country", "plan_code"]},
			stripe_enabled=False,
			warn_message=stripe_config_error(),
		), 400

	data, errors = validate_registration_form(request.form)
	if errors:
		return render_template(
			"register.html",
			plans=PLAN_CATALOG,
			company_types=COMPANY_TYPES,
			countries=COUNTRIES,
			country_options=COUNTRY_OPTIONS,
			errors=errors,
			form_data=data,
			stripe_enabled=stripe_enabled(),
		), 400

	plan = PLAN_CATALOG[data["plan_code"]]
	now = int(time.time())
	reservation_number = generate_reservation_number()
	reservation_id = create_reservation({
		"reservation_number": reservation_number,
		"full_name": data["full_name"],
		"email": data["email"],
		"phone": data["phone"],
		"company_name": data["company_name"],
		"company_type": data["company_type"],
		"country": data["country"],
		"plan_code": data["plan_code"],
		"plan_name": plan["name"],
		"plan_price_egp": plan["price_egp"],
		"billing_cycle": plan["billing_cycle"],
		"status": "pending_payment",
		"created_at": now,
	})

	try:
		checkout_session = stripe.checkout.Session.create(
			mode="payment",
			customer_email=data["email"],
			payment_method_types=["card"],
			line_items=[
				{
					"price_data": {
						"currency": "egp",
						"unit_amount": int(plan["price_egp"]) * 100,
						"product_data": {
							"name": f"DiffAI {plan['name']} Plan",
							"description": f"{plan['billing_cycle'].title()} subscription in EGP",
						},
					},
					"quantity": 1,
				}
			],
			metadata={
				"reservation_id": str(reservation_id),
				"reservation_number": reservation_number,
				"plan_code": data["plan_code"],
			},
			success_url=url_for("stripe_success", _external=True) + "?session_id={CHECKOUT_SESSION_ID}",
			cancel_url=url_for("register", _external=True) + "?payment=cancelled",
		)
	except stripe.error.AuthenticationError:
		return render_template(
			"register.html",
			plans=PLAN_CATALOG,
			company_types=COMPANY_TYPES,
			countries=COUNTRIES,
			country_options=COUNTRY_OPTIONS,
			errors=["Stripe authentication failed: please set a valid STRIPE_SECRET_KEY that starts with sk_."],
			form_data=data,
			stripe_enabled=False,
			warn_message="Current key is invalid.",
		), 400
	except stripe.error.StripeError as e:
		return render_template(
			"register.html",
			plans=PLAN_CATALOG,
			company_types=COMPANY_TYPES,
			countries=COUNTRIES,
			country_options=COUNTRY_OPTIONS,
			errors=[f"Stripe error: {str(e)}"],
			form_data=data,
			stripe_enabled=stripe_enabled(),
			warn_message="Stripe checkout request failed.",
		), 400

	update_reservation_checkout_session(reservation_id, checkout_session.id)
	return redirect(checkout_session.url, code=303)


@app.route("/reservation/stripe-success")
def stripe_success():
	session_id = request.args.get("session_id", "").strip()
	if not session_id or not stripe_enabled():
		abort(400)

	try:
		checkout_session = stripe.checkout.Session.retrieve(session_id)
	except stripe.error.StripeError:
		return redirect(url_for("register", warn="Could not verify Stripe session at the moment."))
	reservation_number = checkout_session.get("metadata", {}).get("reservation_number")
	if checkout_session.get("payment_status") == "paid":
		mark_reservation_paid_by_session(
			session_id,
			checkout_session.get("payment_intent"),
			int(time.time()),
		)

	if not reservation_number:
		abort(404)
	return redirect(url_for("reservation_success", reservation_number=reservation_number))


@app.route("/stripe/webhook", methods=["POST"])
def stripe_webhook():
	webhook_secret = os.environ.get("STRIPE_WEBHOOK_SECRET", "")
	if not webhook_secret:
		return "Webhook secret is not configured.", 400

	payload = request.get_data()
	signature = request.headers.get("Stripe-Signature", "")
	try:
		event = stripe.Webhook.construct_event(payload, signature, webhook_secret)
	except Exception:
		return "Invalid webhook signature.", 400

	if event.get("type") == "checkout.session.completed":
		obj = event.get("data", {}).get("object", {})
		checkout_session_id = obj.get("id")
		if checkout_session_id:
			mark_reservation_paid_by_session(
				checkout_session_id,
				obj.get("payment_intent"),
				int(time.time()),
			)

	return "", 200


@app.route("/reservation/<reservation_number>")
def reservation_success(reservation_number):
	reservation = get_reservation_by_number(reservation_number)
	if not reservation:
		abort(404)
	return render_template("reservation_success.html", reservation=reservation)


@app.route("/console")
def console():
	return render_template("console.html")


@app.route("/dashboard")
def dashboard():
	return render_template("dashboard.html")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
	error = None
	if request.method == "POST":
		if not check_csrf():
			abort(403)
		email = request.form.get("email", "").strip().lower()
		password = request.form.get("password", "")
		admin_user = verify_admin_credentials(email, password)
		if not admin_user:
			error = "Invalid email or password."
		else:
			session["admin_user_id"] = admin_user["id"]
			session["admin_email"] = admin_user["email"]
			next_url = request.args.get("next")
			return redirect(next_url or url_for("admin_requests"))
	return render_template("admin_login.html", error=error)


@app.route("/admin/logout")
def admin_logout():
	session.pop("admin_user_id", None)
	session.pop("admin_email", None)
	return redirect(url_for("admin_login"))


@app.route("/admin/requests")
@login_required
def admin_requests():
	msg = request.args.get("msg", "").strip()
	filters = {
		"status": request.args.get("status", "").strip(),
		"plan_code": request.args.get("plan_code", "").strip(),
		"company_type": request.args.get("company_type", "").strip(),
		"country": request.args.get("country", "").strip(),
		"from_date": request.args.get("from_date", "").strip(),
		"to_date": request.args.get("to_date", "").strip(),
	}
	rows = list_reservations(filters)
	for row in rows:
		try:
			row["created_at_readable"] = datetime.fromtimestamp(int(row["created_at"])).strftime("%Y-%m-%d %H:%M:%S")
		except Exception:
			row["created_at_readable"] = str(row.get("created_at", "N/A"))
	return render_template(
		"admin_requests.html",
		reservations=rows,
		plans=PLAN_CATALOG,
		company_types=COMPANY_TYPES,
		countries=COUNTRIES,
		filters=filters,
		admin_email=session.get("admin_email", ""),
		msg=msg,
	)


@app.route("/admin/reservations/<int:reservation_id>/print")
@login_required
def admin_print_reservation(reservation_id):
	reservation = get_reservation_by_id(reservation_id)
	if not reservation:
		abort(404)
	try:
		reservation["created_at_readable"] = datetime.fromtimestamp(int(reservation["created_at"])).strftime("%Y-%m-%d %H:%M:%S")
	except Exception:
		reservation["created_at_readable"] = str(reservation.get("created_at", "N/A"))
	return render_template("admin_reservation_print.html", reservation=reservation)


@app.route("/admin/reservations/<int:reservation_id>/delete", methods=["POST"])
@login_required
def admin_delete_reservation(reservation_id):
	if not check_csrf():
		abort(403)
	deleted = delete_reservation_by_id(reservation_id)
	if deleted:
		return redirect(url_for("admin_requests", msg="Reservation deleted successfully"))
	return redirect(url_for("admin_requests", msg="Reservation not found"))


if __name__ == '__main__':
    socketio.run(app, host="0.0.0.0", port=5000)
