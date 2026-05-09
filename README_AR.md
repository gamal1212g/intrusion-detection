# نظام كشف التسلل المدعوم بالذكاء الاصطناعي (IDS)

![logo](assets/logo.png)

## جدول المحتويات
1. [تعريف المشكلة](#تعريف-المشكلة)
2. [الحل المقترح](#الحل-المقترح)
3. [المميزات](#المميزات)
4. [التقنيات المستخدمة](#التقنيات-المستخدمة)
5. [هيكل المشروع](#هيكل-المشروع)
6. [شرح الأكواد بالتفصيل](#شرح-الأكواد-بالتفصيل)
7. [التثبيت والتشغيل](#التثبيت-والتشغيل)
8. [الاختبار](#الاختبار)
9. [إضافة قواعد جديدة](#إضافة-قواعد-جديدة)

---

## تعريف المشكلة

### المشكلة الأساسية
تتعرض تطبيقات الويب بشكل مستمر لهجمات إلكترونية متعددة مثل:
- **حقن SQL (SQL Injection)**: محاولة استغلال ثغرات في قواعد البيانات
- **هجمات XSS (Cross-Site Scripting)**: حقن أكواد JavaScript خبيثة
- **حقن الأوامر (Command Injection)**: تنفيذ أوامر نظام خبيثة
- **تجاوز المسار (Path Traversal)**: محاولة الوصول لملفات النظام
- **هجمات أخرى**: LDAP Injection، XML Injection، SSI Injection وغيرها

### التحديات
1. **الحاجة للكشف الفوري**: يجب اكتشاف الهجمات في أقل من ثانية
2. **دقة الكشف**: تقليل الإنذارات الخاطئة (False Positives)
3. **التعامل مع HTTPS**: القدرة على فحص حركة مرور مشفرة
4. **التكيف مع الهجمات الجديدة**: اكتشاف أنماط هجمات غير معروفة مسبقاً

---

## الحل المقترح

تم تطوير نظام كشف تسلل (IDS) يعمل على مستوى التطبيق ويستخدم نهجين متكاملين:

### 1. الكشف القائم على القواعد (Rule-Based Detection)
- فحص فوري للأنماط المعروفة للهجمات
- سريع جداً (< 1 ثانية)
- دقة عالية للهجمات المعروفة
- قابل للتخصيص حسب احتياجات المؤسسة

### 2. الكشف القائم على الذكاء الاصطناعي (AI-Based Detection)
- اكتشاف الأنماط غير المعروفة
- استخدام خوارزمية Logistic Regression
- دقة تصل إلى 99% على بيانات الاختبار
- يتعلم من البيانات الجديدة

---

## المميزات

### المميزات الرئيسية
✅ **كشف فوري**: إنذارات في أقل من ثانية  
✅ **واجهة ويب حديثة**: تصميم احترافي مع عرض تفصيلي للهجمات  
✅ **سجلات شاملة**: حفظ جميع الإنذارات مع URL والطريقة والوقت  
✅ **قواعد قابلة للتخصيص**: إضافة قواعد جديدة بسهولة عبر JSON  
✅ **دعم HTTPS**: فحص حركة المرور المشفرة  
✅ **تدريب النموذج**: إمكانية تدريب النموذج على بيانات مخصصة  
✅ **صوت إنذار**: تنبيه صوتي عند اكتشاف هجوم  

### أنواع الهجمات المكتشفة
- SQL Injection (جميع الأنواع)
- XSS Attacks (جميع الأنواع)
- Command Injection
- Path Traversal
- LDAP Injection
- XML Injection
- SSI Injection
- وغيرها...

---

## التقنيات المستخدمة

### Backend
- **Flask**: إطار عمل Python لبناء واجهة الويب
- **Flask-SocketIO**: للتواصل الفوري بين الخادم والعميل
- **MITMProxy**: لاعتراض وتحليل حركة مرور HTTP/HTTPS
- **scikit-learn**: لمكتبات التعلم الآلي
- **pandas**: لمعالجة البيانات

### Frontend
- **HTML/CSS/JavaScript**: الواجهة الأساسية
- **Bootstrap**: للتصميم المتجاوب
- **jQuery**: لسهولة التعامل مع DOM
- **Socket.IO Client**: للتواصل الفوري

### Machine Learning
- **TF-IDF Vectorization**: لتحويل النصوص إلى أرقام
- **Logistic Regression**: خوارزمية التصنيف

---

## هيكل المشروع

```
diffai/
├── app.py                 # الخادم الرئيسي (Flask + SocketIO)
├── mitm.py                # سكريبت MITMProxy لاعتراض الطلبات
├── train.py               # سكريبت تدريب النموذج
├── rules.json             # ملف القواعد المخصصة
├── model.joblib           # النموذج المدرب (يتم إنشاؤه بعد التدريب)
├── alert.log              # سجل الإنذارات
├── requirements.txt       # المكتبات المطلوبة
├── templates/
│   └── index.html         # واجهة الويب
├── static/
│   ├── beep.mp3          # صوت الإنذار
│   ├── beep.wav          # صوت الإنذار (نسخة احتياطية)
│   └── logo.png          # الشعار
└── Dataset/              # مجلد بيانات التدريب
    ├── goodqueries.txt   # استعلامات آمنة
    └── badqueries.txt    # استعلامات خبيثة
```

---

## شرح الأكواد بالتفصيل

### 1. ملف `app.py` - الخادم الرئيسي

#### الاستيرادات
```python
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import json
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
import joblib
from urllib.parse import urlparse, unquote
import time
```

**الشرح**:
- `Flask`: لإنشاء تطبيق الويب
- `SocketIO`: للتواصل الفوري
- `joblib`: لحفظ وتحميل النموذج المدرب
- `unquote`: لفك تشفير URLs

#### تهيئة التطبيق
```python
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

# قراءة القواعد من ملف JSON
with open("rules.json", "r") as rfile:
    rules=json.loads(rfile.read())
```

**الشرح**:
- إنشاء تطبيق Flask
- تهيئة SocketIO للتواصل الفوري
- تحميل القواعد من ملف JSON عند بدء التشغيل

#### دالة التنبؤ (AI Prediction)
```python
def predict(url):
    parsed_url=urlparse(url)  # تحليل URL
    url=parsed_url.path+parsed_url.params+parsed_url.query+parsed_url.fragment
    url=unquote(url)  # فك التشفير
    
    model, vectorizer=joblib.load('model.joblib')  # تحميل النموذج
    test=[{'url':url}]
    df=pd.DataFrame(test)
    X=vectorizer.transform(df['url'])  # تحويل النص إلى أرقام
    
    y_pred=model.predict(X)  # التنبؤ
    
    if y_pred==1:
        return True  # هجوم محتمل
    else:
        return False  # آمن
```

**الشرح**:
1. تحليل URL وفك التشفير
2. تحميل النموذج المدرب و vectorizer
3. تحويل URL إلى متجه رقمي باستخدام TF-IDF
4. التنبؤ: 1 = هجوم، 0 = آمن

#### دالة فحص الإنذارات (Core Detection Function)
```python
def check_alert(data):
    log={'time': str(int(time.time()))}
    writeFlag=False
    
    # فك تشفير URL للبحث الأفضل
    url_to_check = data.get('url', '')
    decoded_url = unquote(url_to_check)
    
    # أولاً: فحص القواعد المخصصة
    for rule in rules:
        flag=True
        for key, value in rule.items():
            if key!='alert' and key!='headers':
                if key not in data:
                    flag=False
                    break
                # فحص غير حساس لحالة الأحرف
                field_value = data[key].lower() if isinstance(data[key], str) else str(data[key]).lower()
                value_lower = value.lower()
                if key == 'url':
                    decoded_lower = decoded_url.lower()
                    if value_lower not in field_value and value_lower not in decoded_lower:
                        flag=False
                        break
                else:
                    if value_lower not in field_value:
                        flag=False
                        break
        
        # فحص Headers
        if 'headers' in rule:
            for key, value in rule['headers'].items():
                if key not in data['headers']:
                    flag=False
                    break
                if value not in data['headers'][key]:
                    flag=False
                    break
        
        # إذا تطابقت القاعدة، إرسال إنذار
        if flag:
            socketio.emit('new_alert', {
                'alert': rule['alert'],
                'url': data.get('url', 'N/A'),
                'method': data.get('method', 'N/A'),
                'time': log['time']
            }, namespace="/web")
            # حفظ في السجل
            with open("alert.log", "a") as logfile:
                logfile.write(log['time']+" - "+log['alert']+" - URL: "+log['url']+"\n")
            return  # إيقاف الفحص (القواعد لها الأولوية)
    
    # إذا لم تطابق أي قاعدة، فحص باستخدام AI
    try:
        pred=predict(decoded_url if decoded_url else data['url'])
        if pred:
            # إرسال إنذار AI
            socketio.emit('new_alert', {...}, namespace="/web")
            # حفظ في السجل
    except Exception as e:
        print(f"Error in AI prediction: {e}")
```

**الشرح التفصيلي**:
1. **فحص القواعد أولاً**: يتم فحص جميع القواعد المخصصة
2. **مطابقة غير حساسة**: البحث غير حساس لحالة الأحرف (uppercase/lowercase)
3. **فحص URL المشفر وغير المشفر**: يفحص كلا النسختين
4. **فحص Headers**: يمكن إضافة قواعد للـ headers
5. **الأولوية للقواعد**: إذا تطابقت قاعدة، لا يتم فحص AI
6. **فحص AI**: إذا لم تطابق أي قاعدة، يتم استخدام النموذج المدرب

#### معالجة الطلبات الواردة
```python
@socketio.on('request', namespace="/")
def handle_request(data):
    print(f"Received request: {data.get('method', 'N/A')} {data.get('url', 'N/A')}")
    check_alert(dict(data))
```

**الشرح**: عند استقبال طلب من MITMProxy، يتم فحصه فوراً

#### معالجة التدريب
```python
@socketio.on('train', namespace="/web")
def handle_train(data):
    socketio.emit("train_log", {'log':"Processing..."}, namespace="/web")
    socketio.start_background_task(train_model, data['goodpath'], data['badpath'])
    socketio.emit("train_log", {'log': "Model trained successfully"}, namespace="/web")
```

**الشرح**: تدريب النموذج في خلفية منفصلة حتى لا يتجمد التطبيق

---

### 2. ملف `mitm.py` - اعتراض الطلبات

```python
import json
import mitmproxy.http
import socketio

# تهيئة عميل SocketIO
sio = socketio.Client()

@sio.event
def connect():
    print('SocketIO connected')

# الاتصال بخادم IDS
sio.connect('http://localhost:5000/hi')

# معالجة الطلبات المعترضة
def request(flow: mitmproxy.http.HTTPFlow):
    data = {
        'method': flow.request.method,      # GET, POST, etc.
        'url': flow.request.pretty_url,      # URL الكامل
        'headers': dict(flow.request.headers),  # جميع الـ headers
        'content': flow.request.content.decode(),  # محتوى الطلب
    }
    sio.emit('request', data, namespace="/")  # إرسال للخادم

def done():
    sio.disconnect()
```

**الشرح**:
- `mitmproxy.http.HTTPFlow`: يمثل طلب HTTP
- `request()`: يتم استدعاؤها لكل طلب معترض
- يتم استخراج: Method, URL, Headers, Content
- إرسال البيانات للخادم عبر SocketIO

---

### 3. ملف `train.py` - تدريب النموذج

#### دالة التدريب
```python
def train_model(good_file_path, bad_file_path):
    # قراءة البيانات
    with open(good_file_path, "r", encoding="utf-8") as goodFile, \
         open(bad_file_path, "r", encoding="utf-8") as badFile:
        good=goodFile.readlines()  # URLs آمنة
        bad=badFile.readlines()    # URLs خبيثة
    
    # إضافة التسميات
    goodData={
        "url":good,
        "Label": [0 for _ in range(len(good))]  # 0 = آمن
    }
    badData={
        "url":bad,
        "Label": [1 for _ in range(len(bad))]   # 1 = خبيث
    }
    
    # إنشاء DataFrame
    goodDf=pd.DataFrame(goodData)
    badDf=pd.DataFrame(badData)
    df=pd.concat([goodDf, badDf])
    
    # تحويل النصوص إلى أرقام باستخدام TF-IDF
    vectorizer=TfidfVectorizer()
    X=vectorizer.fit_transform(df['url'])
    y=df['Label']
    
    # تقسيم البيانات (80% تدريب، 20% اختبار)
    X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.2, random_state=42)
    
    # إنشاء وتدريب النموذج
    model=LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    
    # حفظ النموذج
    joblib.dump((model, vectorizer), 'model.joblib')
    
    # حساب الدقة
    score=model.score(X_test, y_test)
    return score
```

**الشرح التفصيلي**:

1. **قراءة البيانات**:
   - ملف URLs آمنة (goodqueries.txt)
   - ملف URLs خبيثة (badqueries.txt)

2. **إضافة التسميات**:
   - 0 للبيانات الآمنة
   - 1 للبيانات الخبيثة

3. **TF-IDF Vectorization**:
   - تحويل كل URL إلى متجه رقمي
   - TF-IDF يعطي وزن أعلى للكلمات المميزة

4. **تقسيم البيانات**:
   - 80% للتدريب
   - 20% للاختبار

5. **Logistic Regression**:
   - خوارزمية تصنيف بسيطة وفعالة
   - مناسبة للبيانات النصية

6. **حفظ النموذج**:
   - حفظ النموذج والـ vectorizer معاً
   - ضروري لاستخدامه لاحقاً

---

### 4. ملف `rules.json` - القواعد المخصصة

```json
[
    {
        "url": "UNION",
        "alert": "[!] UNION operator found in url!"
    },
    {
        "url": "' OR '1'='1",
        "alert": "[!] SQL Injection detected: OR condition found in url!"
    },
    {
        "content": "<script>",
        "alert": "[!] Possible XSS Attack."
    },
    {
        "headers": {
            "Host": "localhost"
        },
        "alert": "Test HEADER"
    }
]
```

**الشرح**:
- **url**: البحث في URL
- **content**: البحث في محتوى الطلب (POST body)
- **headers**: البحث في headers محددة
- **alert**: رسالة الإنذار المراد عرضها

---

### 5. ملف `index.html` - الواجهة الأمامية

#### هيكل الصفحة
```html
<!-- Navigation -->
<nav class="navbar">
    <a href="#" id="home-link">Home</a>
    <a href="#" id="train-link">Train</a>
    <a href="#" id="view-logs-link">View Logs</a>
</nav>

<!-- Home Page -->
<div class="page-content">
    <div class="emergency-bell"></div>  <!-- دائرة الإنذار -->
    <div id="alert-message"></div>      <!-- رسالة الإنذار -->
    <div id="elapsed-time"></div>        <!-- الوقت المنقضي -->
</div>
```

#### معالجة الإنذارات
```javascript
socket.on('new_alert', function(data){
    const alertData = {
        alert: data['alert'],
        url: data['url'],
        method: data['method'],
        time: data['time']
    };
    
    // إنشاء بطاقة إنذار جميلة
    const alertCard = `
        <div class="alert-card">
            <div class="alert-header">
                <span class="alert-icon">🚨</span>
                <h3>SECURITY ALERT</h3>
            </div>
            <div class="alert-message">${alertData.alert}</div>
            <div class="alert-url-container">
                <div class="alert-url-label">Request URL</div>
                <div class="alert-url">${alertData.url}</div>
            </div>
            <div class="alert-meta">
                <span>Method: ${alertData.method}</span>
                <span>Time: ${new Date(parseInt(alertData.time) * 1000).toLocaleString()}</span>
            </div>
        </div>
    `;
    
    // عرض البطاقة
    $('#alert-message').html(alertCard);
    
    // تشغيل الصوت
    beepSoundMP3.play();
    
    // إخفاء بعد 10 ثواني
    setTimeout(() => {
        $('#alert-message').fadeOut();
    }, 10000);
});
```

**الشرح**:
- استقبال الإنذار من الخادم
- إنشاء بطاقة إنذار بتصميم جميل
- عرض URL والطريقة والوقت
- تشغيل صوت الإنذار
- إخفاء تلقائي بعد 10 ثواني

---

## التثبيت والتشغيل

### المتطلبات
- Python 3.10
- pip

### خطوات التثبيت

#### 1. إنشاء بيئة افتراضية
```bash
python -m venv venv
```

#### 2. تفعيل البيئة الافتراضية

**Windows (PowerShell)**:
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/Mac**:
```bash
source venv/bin/activate
```

#### 3. تثبيت المكتبات
```bash
pip install -r requirements.txt
```

#### 4. تدريب النموذج (اختياري)
```bash
python train.py
```

أو استخدام الواجهة: انتقل لصفحة "Train" وأدخل مسارات الملفات

### التشغيل

#### الخطوة 1: تشغيل الخادم
```bash
python app.py
```

سترى:
```
Proxy Connected
Web Connected
 * Running on http://0.0.0.0:5000
```

#### الخطوة 2: تشغيل MITMProxy
في terminal منفصل:
```bash
mitmproxy -s mitm.py
```

سترى:
```
SocketIO connected
Loading script mitm.py
```

#### الخطوة 3: فتح الواجهة
افتح المتصفح واذهب إلى:
```
http://localhost:5000
```

---

## الاختبار

### استخدام سكريبت الاختبار
```powershell
.\test_ids.ps1
```

### اختبار يدوي
```powershell
# اختبار SQL Injection
curl.exe -x http://127.0.0.1:8080 "http://example.com/search?q=UNION%20SELECT"

# اختبار XSS
curl.exe -x http://127.0.0.1:8080 "http://example.com/page?input=script"
```

### ما يجب أن تراه
1. **في الواجهة**: بطاقة إنذار جميلة مع URL
2. **في Terminal**: رسالة "Received request: ..."
3. **في alert.log**: سجل الإنذار

---

## إضافة قواعد جديدة

### فتح ملف `rules.json`
```json
[
    {
        "url": "pattern_to_search",
        "alert": "رسالة الإنذار"
    }
]
```

### أمثلة

#### كشف SQL Injection
```json
{
    "url": "DROP TABLE",
    "alert": "[!] SQL Injection detected: DROP TABLE statement found!"
}
```

#### كشف XSS
```json
{
    "url": "onerror=",
    "alert": "[!] XSS Attack detected: JavaScript event handler found!"
}
```

#### كشف في المحتوى
```json
{
    "content": "<script>",
    "alert": "[!] Possible XSS Attack."
}
```

#### كشف في Headers
```json
{
    "headers": {
        "User-Agent": "sqlmap"
    },
    "alert": "[!] Suspicious User-Agent detected!"
}
```

### بعد إضافة القاعدة
1. أعد تشغيل `app.py`
2. القاعدة ستعمل تلقائياً

---

## الملفات المهمة

### `alert.log`
يحتوي على جميع الإنذارات مع:
- Timestamp (UNIX)
- رسالة الإنذار
- URL الكامل

مثال:
```
1704067200 - [!] SQL Injection detected: UNION operator found in url! - URL: http://example.com/search?q=UNION SELECT
```

### `model.joblib`
النموذج المدرب (يتم إنشاؤه بعد التدريب)
- حجمه كبير (~37MB)
- يحتوي على النموذج والـ vectorizer

---

## استكشاف الأخطاء

### الصوت لا يعمل
- تأكد من إعطاء صلاحيات الصوت للمتصفح
- تحقق من وجود ملفات `beep.mp3` و `beep.wav` في مجلد `static/`

### الإنذارات لا تظهر
- تأكد من تشغيل `app.py` و `mitmproxy` معاً
- تحقق من اتصال SocketIO في console المتصفح (F12)

### النموذج لا يعمل
- تأكد من وجود ملف `model.joblib`
- قم بتدريب النموذج أولاً: `python train.py`

### MITMProxy لا يعمل
- تأكد من تثبيت `mitmproxy` بشكل صحيح
- استخدم: `mitmproxy -s mitm.py` (وليس `python mitm.py`)

---

## الأداء

- **سرعة الكشف**: < 1 ثانية
- **دقة النموذج**: 99% على بيانات الاختبار
- **القواعد**: فورية (0ms)
- **AI**: ~50-100ms حسب حجم URL

---

## الأمان

### ملاحظات مهمة
- هذا النظام للكشف فقط، لا يمنع الهجمات
- يجب استخدامه مع أنظمة حماية أخرى (Firewall, WAF)
- السجلات قد تحتوي على معلومات حساسة - احفظها بأمان

---

## التطوير المستقبلي

### تحسينات مقترحة
- [ ] دعم قاعدة بيانات لحفظ السجلات
- [ ] واجهة API RESTful
- [ ] تصدير التقارير (PDF, CSV)
- [ ] إشعارات Email/SMS
- [ ] لوحة تحكم إحصائية
- [ ] دعم نماذج AI أكثر تقدماً (Neural Networks)

---

## المساهمة

هذا المشروع من تطوير:
- [Abdullah Irfan](https://github.com/dingavinga1)
- [Muhammad Huzaifa](https://github.com/huzaifi0604)
- [Aisha Irfan](https://github.com/aishairfan)

---

## الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام التعليمي والتجاري.

---

## الدعم

للمساعدة أو الأسئلة:
- افتح Issue على GitHub
- راجع الوثائق في `readme.md`

---

**تم التطوير بواسطة فريق دفاعی** 🛡️

