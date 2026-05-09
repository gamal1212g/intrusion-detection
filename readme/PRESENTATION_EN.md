# AI-Supported Intrusion Detection System
## دفاعی (Defensive) - Web Application Security Solution

---

## Slide 1: Title

# 🛡️ دفاعی (Defensive)
### AI-Supported Web Application Intrusion Detection System

**Graduation Project 2025**

---

## Slide 2: Overview

### What is دفاعی?

- Advanced Intrusion Detection System (IDS) for web applications
- Combines rule-based and AI-powered detection
- Real-time attack detection in under 1 second
- Achieves **99% accuracy** in threat detection

---

## Slide 3: The Problem

### Web Application Security Challenges

Web applications are continuously exposed to cyber attacks:

- 🔴 **SQL Injection**: Exploiting database vulnerabilities
- 🔴 **XSS Attacks**: Injecting malicious JavaScript code
- 🔴 **Command Injection**: Executing malicious system commands
- 🔴 **Path Traversal**: Accessing system files
- 🔴 **Other Attacks**: LDAP Injection, XML Injection, SSI Injection

**Need**: Real-time and accurate attack detection system

---

## Slide 4: Proposed Solution

### Hybrid Detection Approach

#### 1️⃣ Rule-Based Detection
- Instant pattern matching for known attacks
- Very fast (< 1 second)
- High accuracy for known attacks
- Customizable

#### 2️⃣ AI-Based Detection
- Detects unknown attack patterns
- Uses Logistic Regression with TF-IDF
- **99% accuracy** on test data
- Learns from new data

---

## Slide 5: Key Features

### What Makes دفاعی Special?

✅ **Real-time Detection**: Alerts in under 1 second  
✅ **Modern Web Interface**: Professional design with detailed display  
✅ **Comprehensive Logging**: All alerts saved with details  
✅ **Customizable Rules**: Easy to add new rules  
✅ **HTTPS Support**: Inspects encrypted traffic  
✅ **Model Training**: Train on custom datasets  
✅ **Audio Alerts**: Sound notification on attack detection  

---

## Slide 6: Technology Stack - Backend

### Backend Technologies

| Technology | Usage |
|------------|-------|
| **Flask** | Python web framework |
| **Flask-SocketIO** | Real-time server-client communication |
| **MITMProxy** | Intercept and analyze HTTP/HTTPS traffic |
| **scikit-learn** | Machine learning libraries |
| **pandas** | Data processing |
| **joblib** | Model serialization |

---

## Slide 7: Technology Stack - Frontend

### Frontend Technologies

| Technology | Usage |
|------------|-------|
| **HTML5 & CSS3** | Core interface and styling |
| **JavaScript (ES6+)** | Interactive programming |
| **Bootstrap 5** | Responsive design |
| **jQuery** | DOM manipulation |
| **Socket.IO Client** | Real-time communication |

---

## Slide 8: Machine Learning

### Model Architecture

#### TF-IDF Vectorization
- Converts text (URLs) to numerical vectors
- Gives higher weight to distinctive words
- Suitable for text classification

#### Logistic Regression
- Binary classification algorithm
- Fast training and prediction
- Interpretable results
- **99% accuracy** on test data

---

## Slide 9: System Architecture

### Main Components

```
┌─────────────┐
│   Client    │  ← Web browsers
└──────┬──────┘
       │
┌──────▼──────┐
│ MITMProxy   │  ← Request interception
└──────┬──────┘
       │
┌──────▼──────┐
│ Flask App   │  ← Detection engine
└──────┬──────┘
       │
┌──────▼──────┐
│  Frontend   │  ← Monitoring console
└─────────────┘
```

---

## Slide 10: Data Flow

### How the System Works

1. **Request Interception**: MITMProxy captures HTTP/HTTPS requests
2. **Data Extraction**: Method, URL, Headers, Content
3. **Rule Check**: Instant pattern matching for known attacks
4. **AI Check**: If no rule matches, use ML model
5. **Alert Generation**: If threat detected
6. **Real-time Notification**: Send alert to frontend via Socket.IO

---

## Slide 11: Attack Types Detected

### Comprehensive Coverage

✅ **SQL Injection** (All types)
- UNION-based
- Boolean-based
- Time-based
- Error-based

✅ **XSS Attacks** (All types)
- Reflected XSS
- Stored XSS
- DOM-based XSS

✅ **Command Injection**
✅ **Path Traversal**
✅ **LDAP Injection**
✅ **XML Injection**
✅ **SSI Injection**
✅ **And more...**

---

## Slide 12: Performance

### Key Metrics

| Metric | Value |
|--------|-------|
| **Detection Speed** | < 1 second |
| **Model Accuracy** | **99%** |
| **Rule Matching** | Instant (0ms) |
| **AI Prediction** | ~50-100ms |
| **Concurrent Requests** | Multiple |

---

## Slide 13: User Interface

### Interface Features

- 📊 **Real-time Dashboard**: Live threat visualization
- 🚨 **Visual Alerts**: Beautiful alert cards with details
- 🔊 **Audio Notifications**: Sound alert on attack detection
- 📝 **Alert History**: View all alerts with timestamps
- 🎓 **Model Training**: Interface to train on custom data
- 📱 **Responsive Design**: Works on desktop and mobile

---

## Slide 14: Project Structure

### Main Files

```
diffai/
├── app.py              # Main server
├── mitm.py             # MITMProxy script
├── train.py            # Training script
├── rules.json          # Custom rules
├── model.joblib        # Trained model
├── alert.log           # Alert log
├── templates/
│   └── index.html      # Frontend interface
└── Dataset/
    ├── goodqueries.txt # Safe data
    └── badqueries.txt  # Malicious data
```

---

## Slide 15: Detection Example

### Real-World Scenario

**Suspicious Request:**
```
GET /search?q=UNION SELECT * FROM users--
```

**Detection Process:**
1. ✅ MITMProxy intercepts request
2. ✅ Rule check: Detects "UNION" in URL
3. ✅ Alert generation: "[!] UNION operator found in url!"
4. ✅ Frontend notification: Instant display in under 1 second
5. ✅ Logging: Saved to `alert.log`

**Result**: Instant attack detection!

---

## Slide 16: Results & Testing

### Test Results

✅ **High Accuracy**: 99% on test dataset  
✅ **Ultra Fast**: < 1 second per request  
✅ **Low False Positives**: Minimized through TF-IDF  
✅ **Concurrent Handling**: Successfully tested with multiple requests  
✅ **Stability**: Runs continuously without issues  

---

## Slide 17: Future Enhancements

### Planned Improvements

- [ ] Database integration for log storage
- [ ] RESTful API for external integrations
- [ ] Report generation (PDF, CSV export)
- [ ] Email/SMS notifications
- [ ] Advanced statistical dashboard
- [ ] Advanced ML models (Neural Networks)
- [ ] Multi-user support with authentication
- [ ] Attack pattern visualization

---

## Slide 18: Team

### Project Developers

👨‍💻 **Abdullah Irfan**  
[GitHub](https://github.com/dingavinga1)

👨‍💻 **Muhammad Huzaifa**  
[GitHub](https://github.com/huzaifi0604)

👩‍💻 **Aisha Irfan**  
[GitHub](https://github.com/aishairfan)

---

## Slide 19: Conclusion

### Why دفاعی?

✅ **Comprehensive Solution**: Combines rules and AI  
✅ **Real-time Detection**: Alerts in under 1 second  
✅ **High Accuracy**: 99% attack detection rate  
✅ **User-Friendly**: Simple and clear interface  
✅ **Customizable**: Editable rules  
✅ **Open Source**: Available for use and development  

---

## Slide 20: Thank You

# 🛡️ دفاعی
### AI-Supported Intrusion Detection System

**Graduation Project 2025**

### Questions?

---

**Developed by the دفاعی Team** 🛡️

