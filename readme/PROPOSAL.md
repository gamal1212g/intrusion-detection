# Project Proposal: دفاعی (Defensive) - AI-Supported Web Application Intrusion Detection System

## Executive Summary

**دفاعی (Defensive)** is an AI-supported Intrusion Detection System (IDS) for web applications. It detects web-based attacks and anomalies in real-time using a hybrid approach: rule-based detection for known attack patterns and machine learning (Logistic Regression with TF-IDF vectorization) for anomaly detection, achieving 99% accuracy. The system intercepts HTTP/HTTPS traffic via MITMProxy, analyzes requests in under 1 second, and provides a web-based monitoring console with real-time alerts, audio notifications, and comprehensive logging. It detects common attacks including SQL Injection, XSS, Command Injection, and Path Traversal, making it suitable for organizations seeking to protect their web infrastructure.

---

## 1. Project Overview

### 1.1 Problem Statement

Web applications are continuously exposed to various cyber attacks such as:
- **SQL Injection**: Attempts to exploit database vulnerabilities
- **Cross-Site Scripting (XSS)**: Injection of malicious JavaScript code
- **Command Injection**: Execution of malicious system commands
- **Path Traversal**: Attempts to access system files
- **Other attacks**: LDAP Injection, XML Injection, SSI Injection, and more

### 1.2 Solution Approach

This project implements a dual-layer detection system:
1. **Rule-Based Detection**: Fast pattern matching for known attack signatures
2. **AI-Based Detection**: Machine learning model for detecting unknown attack patterns

### 1.3 Target Users

Organizations with web applications/servers that are critical for business operations. This application helps identify intrusions timely so that organizations face minimal loss.

---

## 2. Technology Stack

### 2.1 Backend Technologies

#### **Flask** (v2.2.5)
- Lightweight Python web framework
- Used for building the web application backend
- Provides RESTful API endpoints
- Handles request routing and processing

#### **Flask-SocketIO** (v5.3.3)
- Real-time bidirectional communication
- Enables instant data transfer between:
  - MITMProxy and backend
  - Backend and frontend
- Uses WebSocket protocol for low-latency communication

#### **MITMProxy** (v9.0.1)
- Open-source interactive HTTPS proxy
- Intercepts HTTP/HTTPS traffic in real-time
- Allows inspection and modification of web traffic
- Supports transparent proxy mode for seamless integration

#### **scikit-learn** (v1.2.2)
- Machine learning library for Python
- Provides:
  - **TfidfVectorizer**: Text vectorization using TF-IDF
  - **LogisticRegression**: Binary classification algorithm
- Used for training and deploying the anomaly detection model

#### **pandas** (v2.0.1)
- Data manipulation and analysis library
- Used for processing training datasets
- Handles DataFrame operations for ML pipeline

#### **joblib** (v1.2.0)
- Efficient serialization library
- Used for saving and loading trained ML models
- Enables model persistence and reuse

### 2.2 Frontend Technologies

#### **HTML5 & CSS3**
- Modern web standards for structure and styling
- Semantic HTML for better accessibility
- Responsive design principles

#### **JavaScript (ES6+)**
- Client-side scripting
- DOM manipulation
- Event handling for real-time updates

#### **jQuery** (v3.x)
- JavaScript library for DOM manipulation
- Simplifies AJAX requests
- Socket.IO client integration
- Enables single-page application functionality

#### **Bootstrap** (v5.x)
- CSS framework for responsive design
- Pre-built UI components
- Mobile-first approach
- Consistent styling across browsers

#### **Socket.IO Client**
- JavaScript client for Socket.IO
- Real-time bidirectional communication
- Automatic reconnection handling
- Event-driven architecture

### 2.3 Machine Learning Technologies

#### **TF-IDF Vectorization**
- **Term Frequency-Inverse Document Frequency**
- Converts text (URLs) into numerical vectors
- Captures important features while reducing noise
- Suitable for text classification tasks

#### **Logistic Regression**
- Binary classification algorithm
- Fast training and prediction
- Interpretable results
- Achieves 99% accuracy on test data

### 2.4 Additional Tools & Libraries

#### **Python Standard Libraries**
- `urllib.parse`: URL parsing and decoding
- `json`: Configuration and data serialization
- `time`: Timestamp generation for logging
- `threading`: Background task execution

#### **Development Tools**
- **Python 3.10+**: Programming language
- **pip**: Package manager
- **Virtual Environment**: Dependency isolation

---

## 3. System Architecture

### 3.1 Component Overview

The system consists of four main layers:

1. **Client Layer**: Web browsers making HTTP/HTTPS requests
2. **Proxy Layer**: MITMProxy intercepting and forwarding traffic
3. **Detection Layer**: Backend processing and analysis engine
4. **Frontend Layer**: Web-based monitoring console

### 3.2 Data Flow

```
Client Request → MITMProxy → Socket.IO → Flask Backend → Detection Engine
                                                              ↓
                                                      [Rule Check / AI Prediction]
                                                              ↓
                                                      [Alert Generation]
                                                              ↓
                                    Socket.IO ← Frontend Console (Real-time Display)
```

### 3.3 Detection Pipeline

1. **Request Interception**: MITMProxy captures HTTP/HTTPS requests
2. **Data Extraction**: Method, URL, headers, and content are extracted
3. **Rule-Based Check**: Custom rules in `rules.json` are evaluated first
4. **AI-Based Check**: If no rule matches, ML model analyzes the request
5. **Alert Generation**: If threat detected, alert is generated and logged
6. **Real-time Notification**: Frontend receives alert via Socket.IO

---

## 4. Key Features

### 4.1 Detection Capabilities

- ✅ **Real-time Detection**: Alerts generated in < 1 second
- ✅ **Dual Detection Methods**: Rule-based + AI-based
- ✅ **HTTPS Support**: Can inspect encrypted traffic
- ✅ **Comprehensive Attack Coverage**: SQL Injection, XSS, Command Injection, Path Traversal, etc.
- ✅ **Customizable Rules**: JSON-based rule configuration
- ✅ **Header Analysis**: Detects attacks in HTTP headers

### 4.2 User Interface Features

- ✅ **Real-time Monitoring Dashboard**: Live threat visualization
- ✅ **Alert Notifications**: Visual and audio alerts
- ✅ **Alert History**: Session-based log viewing
- ✅ **Model Training Interface**: Custom dataset training
- ✅ **Responsive Design**: Works on desktop and mobile devices

### 4.3 Operational Features

- ✅ **Comprehensive Logging**: All alerts logged with timestamps
- ✅ **SIEM Integration**: Log format compatible with SIEM systems
- ✅ **Model Persistence**: Trained models saved for reuse
- ✅ **Background Processing**: Non-blocking operations

---

## 5. Technical Specifications

### 5.1 Performance Metrics

- **Detection Speed**: < 1 second per request
- **Model Accuracy**: 99% on test dataset
- **Rule Matching**: Instant (0ms)
- **AI Prediction**: ~50-100ms per request
- **Concurrent Requests**: Handles multiple simultaneous requests

### 5.2 System Requirements

- **Python**: 3.10 or higher
- **Operating System**: Windows, Linux, macOS
- **Memory**: Minimum 2GB RAM (4GB recommended)
- **Storage**: ~500MB for dependencies + model storage
- **Network**: Access to web server traffic (proxy configuration)

### 5.3 Security Considerations

- Works alongside fundamental security layers (Firewall, WAF)
- Detection-only system (does not block attacks)
- Logs may contain sensitive information (secure storage required)
- HTTPS traffic inspection requires proper certificate configuration

---

## 6. Project Structure

```
diffai/
├── app.py                      # Main Flask application and detection engine
├── mitm.py                     # MITMProxy script for traffic interception
├── train.py                    # ML model training script
├── rules.json                  # Custom detection rules (JSON)
├── model.joblib               # Trained ML model (generated after training)
├── alert.log                  # Alert log file with timestamps
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Frontend web interface
├── static/
│   ├── beep.mp3              # Alert sound file
│   ├── beep.wav              # Alert sound (backup)
│   └── logo.png              # Project logo
└── Dataset/
    ├── goodqueries.txt        # Safe URLs for training
    └── badqueries.txt         # Malicious URLs for training
```

---

## 7. Implementation Details

### 7.1 Detection Methods

#### Rule-Based Detection
- Pattern matching against predefined rules
- Supports URL, content, and header-based rules
- Case-insensitive matching
- URL decoding for better detection
- Priority: Rules are checked before AI prediction

#### AI-Based Detection
- TF-IDF vectorization of URLs
- Logistic Regression classification
- Binary output: Malicious (1) or Safe (0)
- Fallback when no rules match

### 7.2 Communication Protocol

- **Socket.IO Namespaces**:
  - `/`: Communication between MITMProxy and backend
  - `/web`: Communication between backend and frontend
- **Events**:
  - `request`: Incoming request from proxy
  - `new_alert`: Alert notification to frontend
  - `train`: Model training request
  - `train_log`: Training progress updates

### 7.3 Logging System

- **Format**: `[TIMESTAMP] - [ALERT_MESSAGE] - URL: [REQUEST_URL]`
- **Storage**: Plain text file (`alert.log`)
- **Integration**: Compatible with SIEM systems
- **Timestamp**: UNIX epoch time for easy parsing

---

## 8. Deployment Configuration

### 8.1 Web Server Integration

For Apache web server, configure proxy settings:

```apache
<VirtualHost *:443>
    ProxyPreserveHost On
    ProxyPass / http://localhost:8080/
    ProxyPassReverse / http://localhost:8080/
</VirtualHost>
```

### 8.2 Running the System

1. **Start Backend**: `python app.py` (runs on port 5000)
2. **Start Proxy**: `mitmproxy -s mitm.py` (runs on port 8080)
3. **Access Console**: `http://localhost:5000`

---

## 9. Training and Customization

### 9.1 Model Training

- **Default Dataset**: Provided in `Dataset/` folder
- **Custom Training**: Via web interface or command line
- **Training Process**:
  1. Load positive and negative datasets
  2. TF-IDF vectorization
  3. Train-test split (80-20)
  4. Logistic Regression training
  5. Model persistence

### 9.2 Rule Customization

Rules can be added to `rules.json`:

```json
[
    {
        "url": "UNION",
        "alert": "[!] UNION operator found in url!"
    },
    {
        "content": "<script>",
        "alert": "[!] Possible XSS Attack."
    },
    {
        "headers": {
            "User-Agent": "sqlmap"
        },
        "alert": "[!] Suspicious User-Agent detected!"
    }
]
```

---

## 10. Testing and Validation

### 10.1 Test Coverage

- ✅ String matching (rule-based detection)
- ✅ Machine learning predictions
- ✅ Real-time alert generation
- ✅ Frontend-backend communication
- ✅ Proxy integration

### 10.2 Test Results

- **Accuracy**: 99% on test dataset
- **False Positives**: Minimized through TF-IDF vectorization
- **Response Time**: < 1 second per request
- **Concurrent Handling**: Successfully tested with multiple simultaneous requests

---

## 11. Future Enhancements

### 11.1 Planned Improvements

- [ ] Database integration for log storage
- [ ] RESTful API for external integrations
- [ ] Report generation (PDF, CSV export)
- [ ] Email/SMS notifications
- [ ] Statistical dashboard and analytics
- [ ] Advanced ML models (Neural Networks)
- [ ] Multi-user support with authentication
- [ ] Attack pattern visualization

### 11.2 Scalability Considerations

- Horizontal scaling support
- Load balancing capabilities
- Distributed logging
- Cloud deployment options

---

## 12. Project Team

This project is developed by:

- **Abdullah Irfan** - [GitHub](https://github.com/dingavinga1)
- **Muhammad Huzaifa** - [GitHub](https://github.com/huzaifi0604)
- **Aisha Irfan** - [GitHub](https://github.com/aishairfan)

---

## 13. Conclusion

**دفاعی (Defensive)** provides a comprehensive, AI-powered solution for web application intrusion detection. By combining rule-based and machine learning approaches, it offers both speed and accuracy in threat detection. The system's real-time monitoring capabilities, customizable rules, and user-friendly interface make it an effective tool for organizations seeking to enhance their web application security posture.

The hybrid detection approach ensures that known attacks are caught instantly through rules, while unknown or evolving attack patterns are identified through machine learning, providing comprehensive protection for web applications.

---

## 14. References and Documentation

- **Project Repository**: Available on GitHub
- **Documentation**: See `readme.md` and `README_AR.md` for detailed documentation
- **Diagrams**: See `DIAGRAMS_README.md` for system architecture diagrams
- **Technology Documentation**:
  - [Flask Documentation](https://flask.palletsprojects.com/)
  - [MITMProxy Documentation](https://docs.mitmproxy.org/)
  - [scikit-learn Documentation](https://scikit-learn.org/)
  - [Socket.IO Documentation](https://socket.io/docs/)

---

**Document Version**: 1.0  
**Last Updated**: 2025  
**Project Status**: Active Development

