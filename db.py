import os
import sqlite3
from typing import Any, Dict, List, Optional

from werkzeug.security import check_password_hash, generate_password_hash


DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "app.db")


def get_db_path() -> str:
    return os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reservation_number TEXT UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                company_name TEXT NOT NULL,
                company_type TEXT NOT NULL,
                country TEXT NOT NULL,
                plan_code TEXT NOT NULL,
                plan_name TEXT NOT NULL,
                plan_price_egp INTEGER NOT NULL,
                billing_cycle TEXT NOT NULL,
                status TEXT NOT NULL,
                stripe_checkout_session_id TEXT,
                stripe_payment_intent TEXT,
                created_at INTEGER NOT NULL,
                paid_at INTEGER
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS admin_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at INTEGER NOT NULL
            )
            """
        )
        conn.execute("CREATE INDEX IF NOT EXISTS idx_reservation_number ON reservations(reservation_number)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_reservation_email ON reservations(email)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_reservation_status ON reservations(status)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_reservation_created_at ON reservations(created_at)")
        conn.commit()


def seed_owner_admin(email: str, password: str, created_at: int) -> None:
    normalized_email = email.strip().lower()
    with get_connection() as conn:
        row = conn.execute("SELECT id FROM admin_users WHERE email = ?", (normalized_email,)).fetchone()
        if row:
            return
        conn.execute(
            "INSERT INTO admin_users (email, password_hash, created_at) VALUES (?, ?, ?)",
            (normalized_email, generate_password_hash(password), created_at),
        )
        conn.commit()


def verify_admin_credentials(email: str, password: str) -> Optional[Dict[str, Any]]:
    normalized_email = email.strip().lower()
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, email, password_hash, created_at FROM admin_users WHERE email = ?",
            (normalized_email,),
        ).fetchone()
        if not row:
            return None
        if not check_password_hash(row["password_hash"], password):
            return None
        return {
            "id": row["id"],
            "email": row["email"],
            "created_at": row["created_at"],
        }


def create_reservation(data: Dict[str, Any]) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO reservations (
                reservation_number,
                full_name,
                email,
                phone,
                company_name,
                company_type,
                country,
                plan_code,
                plan_name,
                plan_price_egp,
                billing_cycle,
                status,
                stripe_checkout_session_id,
                stripe_payment_intent,
                created_at,
                paid_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["reservation_number"],
                data["full_name"],
                data["email"],
                data["phone"],
                data["company_name"],
                data["company_type"],
                data["country"],
                data["plan_code"],
                data["plan_name"],
                data["plan_price_egp"],
                data["billing_cycle"],
                data["status"],
                data.get("stripe_checkout_session_id"),
                data.get("stripe_payment_intent"),
                data["created_at"],
                data.get("paid_at"),
            ),
        )
        conn.commit()
        return int(cur.lastrowid)


def update_reservation_checkout_session(reservation_id: int, checkout_session_id: str) -> None:
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE reservations
            SET stripe_checkout_session_id = ?, status = 'pending_payment'
            WHERE id = ?
            """,
            (checkout_session_id, reservation_id),
        )
        conn.commit()


def mark_reservation_paid_by_session(
    checkout_session_id: str, payment_intent: Optional[str], paid_at: int
) -> Optional[Dict[str, Any]]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM reservations WHERE stripe_checkout_session_id = ?",
            (checkout_session_id,),
        ).fetchone()
        if not row:
            return None

        if row["status"] != "paid":
            conn.execute(
                """
                UPDATE reservations
                SET status = 'paid', stripe_payment_intent = ?, paid_at = ?
                WHERE stripe_checkout_session_id = ?
                """,
                (payment_intent, paid_at, checkout_session_id),
            )
            conn.commit()

        updated = conn.execute(
            "SELECT * FROM reservations WHERE stripe_checkout_session_id = ?",
            (checkout_session_id,),
        ).fetchone()
        return dict(updated) if updated else None


def get_reservation_by_number(reservation_number: str) -> Optional[Dict[str, Any]]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM reservations WHERE reservation_number = ?",
            (reservation_number,),
        ).fetchone()
        return dict(row) if row else None


def get_reservation_by_id(reservation_id: int) -> Optional[Dict[str, Any]]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM reservations WHERE id = ?",
            (reservation_id,),
        ).fetchone()
        return dict(row) if row else None


def delete_reservation_by_id(reservation_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM reservations WHERE id = ?", (reservation_id,))
        conn.commit()
        return cur.rowcount > 0


def list_reservations(filters: Dict[str, str]) -> List[Dict[str, Any]]:
    query = "SELECT * FROM reservations WHERE 1=1"
    args: List[Any] = []

    if filters.get("status"):
        query += " AND status = ?"
        args.append(filters["status"])
    if filters.get("plan_code"):
        query += " AND plan_code = ?"
        args.append(filters["plan_code"])
    if filters.get("company_type"):
        query += " AND company_type = ?"
        args.append(filters["company_type"])
    if filters.get("country"):
        query += " AND country = ?"
        args.append(filters["country"])
    if filters.get("from_date"):
        query += " AND date(created_at, 'unixepoch') >= date(?)"
        args.append(filters["from_date"])
    if filters.get("to_date"):
        query += " AND date(created_at, 'unixepoch') <= date(?)"
        args.append(filters["to_date"])

    query += " ORDER BY created_at DESC"

    with get_connection() as conn:
        rows = conn.execute(query, tuple(args)).fetchall()
        return [dict(r) for r in rows]
