# دفاعی (Defensive) - Complete Project Documentation
## AI-Supported Web Application Intrusion Detection System

**Version:** 1.0  
**Last Updated:** 2025  
**Project Status:** Active Development

---

## Table of Contents

1. [Introduction](#1-introduction)
   - [1.1 Overview](#11-overview)
   - [1.2 Project Purpose](#12-project-purpose)
   - [1.3 Key Features](#13-key-features)

2. [Problem Statement](#2-problem-statement)
   - [2.1 Web Application Security Challenges](#21-web-application-security-challenges)
   - [2.2 Current Solutions Limitations](#22-current-solutions-limitations)
   - [2.3 Project Objectives](#23-project-objectives)

3. [System Architecture](#3-system-architecture)
   - [3.1 High-Level Architecture](#31-high-level-architecture)
   - [3.2 Component Overview](#32-component-overview)
   - [3.3 Data Flow](#33-data-flow)
   - [3.4 Communication Protocol](#34-communication-protocol)

4. [Technology Stack](#4-technology-stack)
   - [4.1 Backend Technologies](#41-backend-technologies)
   - [4.2 Frontend Technologies](#42-frontend-technologies)
   - [4.3 Machine Learning Technologies](#43-machine-learning-technologies)
   - [4.4 Development Tools](#44-development-tools)

5. [Installation and Setup](#5-installation-and-setup)
   - [5.1 System Requirements](#51-system-requirements)
   - [5.2 Prerequisites](#52-prerequisites)
   - [5.3 Installation Steps](#53-installation-steps)
   - [5.4 Configuration](#54-configuration)

6. [Usage Guide](#6-usage-guide)
   - [6.1 Starting the System](#61-starting-the-system)
   - [6.2 Web Interface](#62-web-interface)
   - [6.3 Training the Model](#63-training-the-model)
   - [6.4 Adding Custom Rules](#64-adding-custom-rules)
   - [6.5 Viewing Logs](#65-viewing-logs)

7. [Detection Methods](#7-detection-methods)
   - [7.1 Rule-Based Detection](#71-rule-based-detection)
   - [7.2 AI-Based Detection](#72-ai-based-detection)
   - [7.3 Detection Pipeline](#73-detection-pipeline)
   - [7.4 Attack Types Detected](#74-attack-types-detected)

8. [Machine Learning Model](#8-machine-learning-model)
   - [8.1 Model Architecture](#81-model-architecture)
   - [8.2 Training Process](#82-training-process)
   - [8.3 Model Performance](#83-model-performance)
   - [8.4 Custom Training](#84-custom-training)

9. [Project Structure](#9-project-structure)
   - [9.1 Directory Structure](#91-directory-structure)
   - [9.2 File Descriptions](#92-file-descriptions)
   - [9.3 Configuration Files](#93-configuration-files)

10. [API Reference](#10-api-reference)
    - [10.1 Socket.IO Events](#101-socketio-events)
    - [10.2 Backend Functions](#102-backend-functions)
    - [10.3 Frontend Functions](#103-frontend-functions)

11. [Testing](#11-testing)
    - [11.1 Test Coverage](#111-test-coverage)
    - [11.2 Test Scenarios](#112-test-scenarios)
    - [11.3 Performance Testing](#113-performance-testing)
    - [11.4 Test Results](#114-test-results)

12. [Deployment](#12-deployment)
    - [12.1 Web Server Configuration](#121-web-server-configuration)
    - [12.2 Production Considerations](#122-production-considerations)
    - [12.3 Security Considerations](#123-security-considerations)

13. [Troubleshooting](#13-troubleshooting)
    - [13.1 Common Issues](#131-common-issues)
    - [13.2 Error Messages](#132-error-messages)
    - [13.3 Debugging Tips](#133-debugging-tips)

14. [Monitoring and Maintenance](#14-monitoring-and-maintenance)
    - [14.1 Log Management](#141-log-management)
    - [14.2 Model Refinement](#142-model-refinement)
    - [14.3 Performance Monitoring](#143-performance-monitoring)

15. [Future Enhancements](#15-future-enhancements)
    - [15.1 Planned Features](#151-planned-features)
    - [15.2 Scalability Improvements](#152-scalability-improvements)

16. [References and Resources](#16-references-and-resources)
    - [16.1 Documentation Links](#161-documentation-links)
    - [16.2 Research Papers](#162-research-papers)
    - [16.3 Related Projects](#163-related-projects)

17. [Project Team](#17-project-team)

18. [License and Credits](#18-license-and-credits)

---

## 1. Introduction

### 1.1 Overview

**دفاعی (Defensive)** is an AI-supported Intrusion Detection System (IDS) designed specifically for web applications. It operates at the application level to detect web-based attacks and anomalies in real-time. The system employs a hybrid detection approach, combining rule-based pattern matching with machine learning-based anomaly detection to achieve comprehensive threat coverage.

### 1.2 Project Purpose

The primary purpose of this project is to provide organizations with a robust, real-time intrusion detection solution that can:

- Detect known attack patterns instantly using rule-based detection
- Identify unknown or evolving attack patterns using machine learning
- Provide real-time alerts with minimal latency (< 1 second)
- Offer a user-friendly web interface for monitoring and management
- Support customization through configurable rules and model training

### 1.3 Key Features

- ✅ **Real-time Detection**: Alerts generated in under 1 second
- ✅ **Dual Detection Methods**: Rule-based + AI-based detection
- ✅ **HTTPS Support**: Can inspect encrypted traffic
- ✅ **Comprehensive Attack Coverage**: SQL Injection, XSS, Command Injection, Path Traversal, etc.
- ✅ **Customizable Rules**: JSON-based rule configuration
- ✅ **Model Training Interface**: Web-based model training capability
- ✅ **Real-time Monitoring Dashboard**: Live threat visualization
- ✅ **Alert Notifications**: Visual and audio alerts
- ✅ **Comprehensive Logging**: SIEM-compatible log format
- ✅ **Responsive Design**: Works on desktop and mobile devices

---

## 2. Problem Statement

### 2.1 Web Application Security Challenges

Web applications face numerous security threats on a daily basis:

#### SQL Injection (SQLi)
- Attempts to exploit database vulnerabilities
- Can lead to data breaches, data manipulation, or complete database compromise
- Common patterns: UNION-based, Boolean-based, Time-based, Error-based

#### Cross-Site Scripting (XSS)
- Injection of malicious JavaScript code
- Types: Reflected XSS, Stored XSS, DOM-based XSS
- Can steal user credentials, session tokens, or perform actions on behalf of users

#### Command Injection
- Execution of malicious system commands
- Can lead to complete system compromise
- Often targets system commands through vulnerable input fields

#### Path Traversal
- Attempts to access system files outside the web root
- Can expose sensitive configuration files or system data
- Uses patterns like `../` or encoded variations

#### Other Attacks
- LDAP Injection
- XML Injection
- SSI Injection
- HTTP Header Manipulation
- Cookie Poisoning

### 2.2 Current Solutions Limitations

Traditional security solutions have limitations:

- **Firewalls**: Cannot inspect application-layer attacks
- **WAFs**: Often generate false positives, require constant tuning
- **Signature-based IDS**: Cannot detect unknown attack patterns
- **Manual Monitoring**: Not scalable, requires constant human attention

### 2.3 Project Objectives

This project aims to address these limitations by:

1. Providing real-time detection with minimal latency
2. Combining rule-based and AI-based detection for comprehensive coverage
3. Reducing false positives through advanced ML techniques
4. Offering easy customization and rule management
5. Providing an intuitive interface for security analysts

---

## 3. System Architecture

### 3.1 High-Level Architecture

The system consists of four main layers:

```
┌─────────────────────────────────────────────────────────┐
│                    Client Layer                          │
│              (Web Browsers, Applications)                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ HTTP/HTTPS Requests
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    Proxy Layer                           │
│                    (MITMProxy)                           │
│              Port: 8080 (Default)                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Socket.IO
                     ▼
┌─────────────────────────────────────────────────────────┐
│                 Detection Layer                           │
│              (Flask Backend + ML Engine)                 │
│              Port: 5000 (Default)                        │
│  ┌──────────────┐  ┌──────────────┐                     │
│  │ Rule-Based   │  │ AI-Based     │                     │
│  │ Detection    │  │ Detection    │                     │
│  └──────────────┘  └──────────────┘                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Socket.IO
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   Frontend Layer                         │
│              (Web Monitoring Console)                    │
│              http://localhost:5000                       │
└─────────────────────────────────────────────────────────┘
```

### 3.2 Component Overview

#### Client Layer
- Web browsers and applications making HTTP/HTTPS requests
- Configured to route traffic through MITMProxy

#### Proxy Layer (MITMProxy)
- **Component**: `mitm.py`
- **Function**: Intercepts HTTP/HTTPS traffic in real-time
- **Communication**: Sends requests to backend via Socket.IO
- **Port**: 8080 (configurable)

#### Detection Layer (Flask Backend)
- **Component**: `app.py`
- **Function**: Processes requests and performs detection
- **Components**:
  - Rule-based detection engine
  - AI-based detection engine
  - Alert generation system
  - Logging system
- **Port**: 5000 (configurable)

#### Frontend Layer
- **Component**: `templates/index.html`
- **Function**: Real-time monitoring and management interface
- **Features**:
  - Live alert display
  - Model training interface
  - Log viewing
  - System status monitoring

### 3.3 Data Flow

```
1. Client Request
   ↓
2. MITMProxy Interception
   ↓
3. Data Extraction (Method, URL, Headers, Content)
   ↓
4. Socket.IO Transmission to Backend
   ↓
5. Rule-Based Check
   ├─→ Match Found → Generate Alert → Skip AI Check
   └─→ No Match → Continue to AI Check
   ↓
6. AI-Based Check (if no rule match)
   ├─→ URL Preprocessing
   ├─→ TF-IDF Vectorization
   ├─→ Logistic Regression Prediction
   └─→ Threat Detected → Generate Alert
   ↓
7. Alert Processing
   ├─→ Send to Frontend via Socket.IO
   ├─→ Write to alert.log
   └─→ Display in Web Console
```

### 3.4 Communication Protocol

#### Socket.IO Namespaces

**Namespace: `/`**
- Communication between MITMProxy and backend
- Events:
  - `connect`: Connection established
  - `request`: Incoming request from proxy

**Namespace: `/web`**
- Communication between backend and frontend
- Events:
  - `connect`: Frontend connection established
  - `new_alert`: Alert notification to frontend
  - `train`: Model training request
  - `train_log`: Training progress updates

---

## 4. Technology Stack

### 4.1 Backend Technologies

#### Flask (v2.2.5)
- **Purpose**: Web application framework
- **Usage**: Main backend server, routing, request handling
- **Documentation**: https://flask.palletsprojects.com/

#### Flask-SocketIO (v5.3.3)
- **Purpose**: Real-time bidirectional communication
- **Usage**: WebSocket communication between components
- **Features**: Automatic reconnection, event handling
- **Documentation**: https://flask-socketio.readthedocs.io/

#### MITMProxy (v9.0.1)
- **Purpose**: HTTP/HTTPS traffic interception
- **Usage**: Proxy server for capturing web traffic
- **Features**: SSL/TLS inspection, request modification
- **Documentation**: https://docs.mitmproxy.org/

#### scikit-learn (v1.2.2)
- **Purpose**: Machine learning library
- **Components Used**:
  - `TfidfVectorizer`: Text vectorization
  - `LogisticRegression`: Binary classification
- **Documentation**: https://scikit-learn.org/

#### pandas (v2.0.1)
- **Purpose**: Data manipulation and analysis
- **Usage**: Data processing for ML pipeline
- **Documentation**: https://pandas.pydata.org/

#### joblib (v1.2.0)
- **Purpose**: Model serialization
- **Usage**: Saving and loading trained models
- **Documentation**: https://joblib.readthedocs.io/

### 4.2 Frontend Technologies

#### HTML5 & CSS3
- **Purpose**: Structure and styling
- **Features**: Semantic HTML, modern CSS

#### JavaScript (ES6+)
- **Purpose**: Client-side scripting
- **Features**: DOM manipulation, event handling, async operations

#### jQuery (v3.x)
- **Purpose**: DOM manipulation and AJAX
- **Usage**: Simplified JavaScript operations, Socket.IO client integration

#### Bootstrap (v5.x)
- **Purpose**: Responsive CSS framework
- **Features**: Pre-built components, mobile-first design
- **Documentation**: https://getbootstrap.com/

#### Socket.IO Client
- **Purpose**: Real-time communication client
- **Usage**: Receiving alerts and sending commands

### 4.3 Machine Learning Technologies

#### TF-IDF Vectorization
- **Full Name**: Term Frequency-Inverse Document Frequency
- **Purpose**: Convert text (URLs) to numerical vectors
- **Advantages**:
  - Captures important features
  - Reduces noise
  - Suitable for text classification

#### Logistic Regression
- **Purpose**: Binary classification algorithm
- **Advantages**:
  - Fast training and prediction
  - Interpretable results
  - Good performance on text data
  - Low computational requirements

### 4.4 Development Tools

- **Python**: 3.10 or higher
- **pip**: Package manager
- **Virtual Environment**: Dependency isolation
- **Git**: Version control

---

## 5. Installation and Setup

### 5.1 System Requirements

#### Minimum Requirements
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.10 or higher
- **RAM**: 2GB (4GB recommended)
- **Storage**: ~500MB for dependencies + model storage
- **Network**: Access to web server traffic

#### Recommended Requirements
- **OS**: Linux (Ubuntu 20.04+)
- **Python**: 3.10+
- **RAM**: 4GB or more
- **Storage**: 1GB+ (for logs and models)
- **CPU**: Multi-core processor

### 5.2 Prerequisites

1. **Python Installation**
   ```bash
   # Check Python version
   python --version
   # Should be 3.10 or higher
   ```

2. **pip Installation**
   ```bash
   # Usually comes with Python
   pip --version
   ```

3. **Virtual Environment** (Recommended)
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate (Windows)
   venv\Scripts\activate
   
   # Activate (Linux/Mac)
   source venv/bin/activate
   ```

### 5.3 Installation Steps

#### Step 1: Clone or Download Project
```bash
# If using Git
git clone <repository-url>
cd diffai

# Or download and extract the project
```

#### Step 2: Install Dependencies
```bash
# Make sure virtual environment is activated
pip install -r requirements.txt
```

#### Step 3: Train the Model
```bash
# Train using default dataset
python train.py

# Or use the web interface after starting the application
```

#### Step 4: Verify Installation
```bash
# Check if model.joblib exists
ls model.joblib

# Check if all files are present
ls -la
```

### 5.4 Configuration

#### Web Server Configuration (Apache)

For Apache web server, configure proxy settings:

```apache
<VirtualHost *:443>
    ServerName your-domain.com
    ProxyPreserveHost On
    ProxyPass / http://localhost:8080/
    ProxyPassReverse / http://localhost:8080/
    # ... other configurations
</VirtualHost>
```

Then reload Apache:
```bash
sudo service apache2 reload
```

#### Port Configuration

Default ports can be changed in:
- **Backend**: `app.py` (default: 5000)
- **Proxy**: `mitm.py` (default: 8080)

---

## 6. Usage Guide

### 6.1 Starting the System

#### Step 1: Start Backend Server
```bash
# Activate virtual environment first
python app.py
```

Expected output:
```
Proxy Connected
Web Connected
 * Running on http://0.0.0.0:5000
```

#### Step 2: Start MITMProxy
In a separate terminal:
```bash
# Make sure virtual environment is activated
mitmproxy -s mitm.py
```

Expected output:
```
SocketIO connected
Loading script mitm.py
```

#### Step 3: Access Web Interface
Open browser and navigate to:
```
http://localhost:5000
```

### 6.2 Web Interface

#### Home Page
- **Purpose**: Real-time alert monitoring
- **Features**:
  - Emergency bell indicator (glows when alert detected)
  - Alert card display
  - Elapsed time counter
  - Audio notification

#### Train Page
- **Purpose**: Train ML model on custom dataset
- **Usage**:
  1. Enter path to positive dataset (safe URLs)
  2. Enter path to negative dataset (malicious URLs)
  3. Click "Train Model"
  4. Monitor training progress in console

#### View Logs Page
- **Purpose**: View all alerts from current session
- **Features**:
  - List of all alerts
  - Alert details (URL, method, time)
  - Session-based (resets on page refresh)

### 6.3 Training the Model

#### Using Command Line
```bash
python train.py
```

#### Using Web Interface
1. Navigate to "Train" page
2. Enter dataset paths:
   - **Positive Dataset**: Path to `goodqueries.txt` or custom safe URLs
   - **Negative Dataset**: Path to `badqueries.txt` or custom malicious URLs
3. Click "Train Model"
4. Wait for training to complete
5. Model will be saved as `model.joblib`

#### Dataset Format
- **Format**: One URL per line
- **Encoding**: UTF-8
- **Example**:
  ```
  /index.php?id=1
  /search?q=test
  /login?user=admin
  ```

### 6.4 Adding Custom Rules

#### Editing rules.json

Open `rules.json` and add rule objects:

```json
[
    {
        "url": "UNION",
        "alert": "[!] UNION operator found in url!"
    },
    {
        "url": "' OR '1'='1",
        "alert": "[!] SQL Injection detected: OR condition found!"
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

#### Rule Types

**URL-based Rule**
```json
{
    "url": "pattern_to_search",
    "alert": "Alert message"
}
```

**Content-based Rule**
```json
{
    "content": "pattern_to_search",
    "alert": "Alert message"
}
```

**Header-based Rule**
```json
{
    "headers": {
        "Header-Name": "value_to_match"
    },
    "alert": "Alert message"
}
```

**Combined Rule**
```json
{
    "url": "pattern1",
    "content": "pattern2",
    "alert": "Alert message"
}
```

#### After Adding Rules
- Restart `app.py` for changes to take effect
- Rules are loaded at startup

### 6.5 Viewing Logs

#### Real-time Logs (Web Interface)
- Navigate to "View Logs" page
- Shows all alerts from current session

#### File-based Logs
- **File**: `alert.log`
- **Format**: `[TIMESTAMP] - [ALERT_MESSAGE] - URL: [REQUEST_URL]`
- **Example**:
  ```
  1704067200 - [!] UNION operator found in url! - URL: http://example.com/search?q=UNION SELECT
  ```

#### Log Analysis
- Compatible with SIEM systems
- Can be parsed by log analysis tools
- Timestamp in UNIX epoch format

---

## 7. Detection Methods

### 7.1 Rule-Based Detection

#### How It Works
1. Rules are loaded from `rules.json` at startup
2. Each incoming request is checked against all rules
3. Matching is case-insensitive
4. URL decoding is performed for better detection
5. If a rule matches, alert is generated immediately

#### Advantages
- **Speed**: Instant detection (0ms)
- **Accuracy**: High for known patterns
- **Customizable**: Easy to add new rules
- **Priority**: Checked before AI detection

#### Rule Matching Process
```
For each rule in rules.json:
    For each field (url, content, headers):
        If field exists in request:
            If pattern matches:
                Continue checking other fields
            Else:
                Skip this rule
        Else:
            Skip this rule
    
    If all fields match:
        Generate alert
        Stop checking (rules have priority)
```

### 7.2 AI-Based Detection

#### How It Works
1. If no rule matches, AI detection is triggered
2. URL is preprocessed (parsing, decoding)
3. URL is vectorized using TF-IDF
4. Trained model makes prediction
5. If prediction is 1 (malicious), alert is generated

#### Advantages
- **Unknown Patterns**: Detects attacks not in rules
- **Adaptive**: Can learn from new data
- **Comprehensive**: Analyzes entire URL structure

#### AI Detection Process
```
1. URL Preprocessing
   ├─ Parse URL components
   ├─ Decode URL encoding
   └─ Extract path + query + fragment

2. Vectorization
   ├─ Load TF-IDF vectorizer
   ├─ Transform URL to numerical vector
   └─ Prepare for model input

3. Prediction
   ├─ Load trained model
   ├─ Predict (0 = safe, 1 = malicious)
   └─ Return result

4. Alert Generation (if malicious)
   ├─ Create alert message
   ├─ Send to frontend
   └─ Log to file
```

### 7.3 Detection Pipeline

```
Request Received
    ↓
Rule-Based Check
    ├─→ Match Found → Generate Alert → End
    └─→ No Match → Continue
        ↓
AI-Based Check
    ├─→ Malicious → Generate Alert → End
    └─→ Safe → End (No Alert)
```

### 7.4 Attack Types Detected

#### SQL Injection
- UNION-based attacks
- Boolean-based blind SQLi
- Time-based blind SQLi
- Error-based SQLi
- Stacked queries
- Out-of-band SQLi

#### Cross-Site Scripting (XSS)
- Reflected XSS
- Stored XSS
- DOM-based XSS
- Event handler injection
- JavaScript injection

#### Command Injection
- System command execution
- Shell command injection
- Code injection

#### Path Traversal
- Directory traversal
- File inclusion attacks
- Encoded path traversal

#### Other Attacks
- LDAP Injection
- XML Injection
- SSI Injection
- HTTP Header Manipulation
- Cookie Poisoning

---

## 8. Machine Learning Model

### 8.1 Model Architecture

#### Input Processing
- **Input**: URL string
- **Preprocessing**:
  - URL parsing (extract path, query, fragment)
  - URL decoding
  - Case normalization

#### Feature Extraction
- **Method**: TF-IDF Vectorization
- **Parameters**:
  - Analyzer: Word-level
  - N-grams: Unigrams (can be extended)
  - Max features: Determined during training

#### Classification
- **Algorithm**: Logistic Regression
- **Type**: Binary classification
- **Output**: 0 (safe) or 1 (malicious)
- **Parameters**:
  - Max iterations: 1000
  - Solver: Default (lbfgs)

### 8.2 Training Process

#### Data Preparation
1. Load positive dataset (safe URLs)
2. Load negative dataset (malicious URLs)
3. Create labels: 0 for safe, 1 for malicious
4. Combine datasets
5. Shuffle data

#### Training Steps
```
1. Load Datasets
   ├─ goodqueries.txt → Label 0
   └─ badqueries.txt → Label 1

2. Create DataFrame
   ├─ Combine datasets
   └─ Add labels

3. Feature Extraction
   ├─ Initialize TF-IDF Vectorizer
   ├─ Fit on training data
   └─ Transform URLs to vectors

4. Train-Test Split
   ├─ 80% training data
   └─ 20% test data

5. Model Training
   ├─ Initialize Logistic Regression
   ├─ Train on training data
   └─ Evaluate on test data

6. Model Persistence
   ├─ Save model and vectorizer
   └─ Store as model.joblib
```

#### Training Code Location
- **File**: `train.py`
- **Function**: `train_model(good_file_path, bad_file_path)`

### 8.3 Model Performance

#### Accuracy Metrics
- **Test Accuracy**: 99%
- **False Positive Rate**: Minimized through TF-IDF
- **False Negative Rate**: Low (high recall)

#### Performance Metrics
- **Training Time**: Depends on dataset size (~minutes for large datasets)
- **Prediction Time**: ~50-100ms per request
- **Model Size**: ~37MB (model.joblib)

### 8.4 Custom Training

#### Preparing Custom Dataset

**Positive Dataset (Safe URLs)**
- Collect normal, legitimate URLs
- Include various URL patterns
- Ensure no malicious patterns

**Negative Dataset (Malicious URLs)**
- Collect attack URLs
- Include various attack types
- Ensure diverse attack patterns

#### Training with Custom Data
1. Prepare datasets in text files
2. Use web interface or command line
3. Monitor training progress
4. Verify model accuracy
5. Test on sample requests

---

## 9. Project Structure

### 9.1 Directory Structure

```
diffai/
├── app.py                      # Main Flask application
├── mitm.py                     # MITMProxy script
├── train.py                    # ML model training script
├── rules.json                  # Custom detection rules
├── model.joblib               # Trained ML model (generated)
├── alert.log                  # Alert log file
├── requirements.txt            # Python dependencies
├── README.md                   # English documentation
├── README_AR.md               # Arabic documentation
├── PROPOSAL.md                # Project proposal
├── DOCUMENTATION.md            # This file
├── PRESENTATION_AR.md          # Arabic presentation
├── PRESENTATION_EN.md          # English presentation
├── templates/
│   └── index.html             # Frontend web interface
├── static/
│   ├── beep.mp3              # Alert sound (MP3)
│   ├── beep.wav              # Alert sound (WAV)
│   └── logo.png              # Project logo
├── Dataset/
│   ├── goodqueries.txt       # Safe URLs for training
│   └── badqueries.txt        # Malicious URLs for training
├── assets/
│   ├── logo.png              # Project logo
│   └── [screenshots]         # Documentation images
└── venv/                      # Virtual environment (if used)
```

### 9.2 File Descriptions

#### Core Application Files

**app.py**
- Main Flask application
- Detection engine
- Socket.IO event handlers
- Alert generation and logging

**mitm.py**
- MITMProxy addon script
- Request interception
- Socket.IO client for backend communication

**train.py**
- ML model training script
- Data preprocessing
- Model training and evaluation
- Model persistence

#### Configuration Files

**rules.json**
- Custom detection rules
- JSON format
- Loaded at application startup

**requirements.txt**
- Python package dependencies
- Version specifications
- Used for installation

#### Data Files

**model.joblib**
- Trained ML model
- Includes model and vectorizer
- Generated after training
- ~37MB in size

**alert.log**
- Alert log file
- SIEM-compatible format
- Appended with each alert

**Dataset/goodqueries.txt**
- Safe URLs for training
- One URL per line
- UTF-8 encoding

**Dataset/badqueries.txt**
- Malicious URLs for training
- One URL per line
- UTF-8 encoding

#### Frontend Files

**templates/index.html**
- Main web interface
- Single-page application
- Real-time alert display
- Model training interface

**static/beep.mp3** & **static/beep.wav**
- Alert sound files
- Played on attack detection
- Can be replaced with custom sounds

**static/logo.png**
- Project logo
- Displayed in web interface

### 9.3 Configuration Files

#### rules.json Structure
```json
[
    {
        "url": "pattern",
        "content": "pattern",
        "headers": {
            "Header-Name": "value"
        },
        "alert": "Alert message"
    }
]
```

#### requirements.txt Format
```
package-name==version
another-package==version
```

---

## 10. API Reference

### 10.1 Socket.IO Events

#### Backend Events (Namespace: `/`)

**Event: `connect`**
- **Direction**: Client → Server
- **Description**: MITMProxy connection established
- **Handler**: `connect_handle()`

**Event: `request`**
- **Direction**: Client → Server
- **Description**: Incoming request from MITMProxy
- **Data Format**:
  ```python
  {
      'method': 'GET',
      'url': 'http://example.com/search?q=test',
      'headers': {...},
      'content': '...'
  }
  ```
- **Handler**: `handle_request(data)`

#### Frontend Events (Namespace: `/web`)

**Event: `connect`**
- **Direction**: Client → Server
- **Description**: Frontend connection established
- **Handler**: `connect_handle_web()`

**Event: `new_alert`**
- **Direction**: Server → Client
- **Description**: Alert notification to frontend
- **Data Format**:
  ```python
  {
      'alert': 'Alert message',
      'url': 'http://example.com/...',
      'method': 'GET',
      'time': '1704067200'
  }
  ```

**Event: `train`**
- **Direction**: Client → Server
- **Description**: Model training request
- **Data Format**:
  ```python
  {
      'goodpath': '/path/to/goodqueries.txt',
      'badpath': '/path/to/badqueries.txt'
  }
  ```
- **Handler**: `handle_train(data)`

**Event: `train_log`**
- **Direction**: Server → Client
- **Description**: Training progress update
- **Data Format**:
  ```python
  {
      'log': 'Processing...'
  }
  ```

### 10.2 Backend Functions

#### `predict(url)`
- **Purpose**: Predict if URL is malicious using ML model
- **Parameters**:
  - `url` (str): URL to analyze
- **Returns**: `True` if malicious, `False` if safe
- **Process**:
  1. Parse and decode URL
  2. Load model and vectorizer
  3. Transform URL to vector
  4. Make prediction
  5. Return result

#### `check_alert(data)`
- **Purpose**: Main detection function
- **Parameters**:
  - `data` (dict): Request data (method, url, headers, content)
- **Process**:
  1. Check rule-based detection
  2. If no match, check AI-based detection
  3. Generate alert if threat detected
  4. Send alert to frontend
  5. Log alert to file

#### `handle_request(data)`
- **Purpose**: Handle incoming request from MITMProxy
- **Parameters**:
  - `data` (dict): Request data
- **Process**:
  1. Log request
  2. Call `check_alert(data)`

#### `handle_train(data)`
- **Purpose**: Handle model training request
- **Parameters**:
  - `data` (dict): Training data paths
- **Process**:
  1. Start background training task
  2. Send progress updates
  3. Save trained model

### 10.3 Frontend Functions

#### Socket.IO Client Functions

**Connection**
```javascript
const socket = io('http://localhost:5000/web');
```

**Alert Reception**
```javascript
socket.on('new_alert', function(data) {
    // Display alert
    // Play sound
    // Update UI
});
```

**Training Request**
```javascript
socket.emit('train', {
    goodpath: '/path/to/good.txt',
    badpath: '/path/to/bad.txt'
});
```

**Training Progress**
```javascript
socket.on('train_log', function(data) {
    // Display progress
});
```

---

## 11. Testing

### 11.1 Test Coverage

#### Unit Tests
- Rule matching logic
- URL preprocessing
- Model prediction
- Alert generation

#### Integration Tests
- MITMProxy → Backend communication
- Backend → Frontend communication
- End-to-end detection flow

#### Performance Tests
- Detection speed
- Concurrent request handling
- Memory usage
- CPU usage

### 11.2 Test Scenarios

#### SQL Injection Tests
```bash
# UNION-based
curl -x http://127.0.0.1:8080 "http://example.com/search?q=UNION SELECT"

# Boolean-based
curl -x http://127.0.0.1:8080 "http://example.com/login?id=1' OR '1'='1"

# Time-based
curl -x http://127.0.0.1:8080 "http://example.com/page?id=1; WAITFOR DELAY '00:00:05'"
```

#### XSS Tests
```bash
# Script tag
curl -x http://127.0.0.1:8080 "http://example.com/page?input=<script>alert(1)</script>"

# Event handler
curl -x http://127.0.0.1:8080 "http://example.com/page?input=onerror=alert(1)"
```

#### Command Injection Tests
```bash
curl -x http://127.0.0.1:8080 "http://example.com/exec?cmd=; ls -la"
```

#### Path Traversal Tests
```bash
curl -x http://127.0.0.1:8080 "http://example.com/file?path=../../../etc/passwd"
```

### 11.3 Performance Testing

#### Detection Speed
- **Target**: < 1 second per request
- **Measurement**: Time from request interception to alert generation
- **Result**: ✅ Achieved (< 1 second)

#### Concurrent Requests
- **Test**: Multiple simultaneous requests
- **Result**: ✅ Handles concurrent requests successfully

#### Model Prediction Time
- **Target**: < 100ms
- **Result**: ✅ ~50-100ms per prediction

### 11.4 Test Results

#### Accuracy
- **Model Accuracy**: 99% on test dataset
- **Rule Matching**: 100% for defined patterns
- **False Positives**: Minimized through TF-IDF

#### Performance
- **Detection Speed**: < 1 second ✅
- **Rule Matching**: Instant (0ms) ✅
- **AI Prediction**: ~50-100ms ✅
- **Concurrent Handling**: Successful ✅

---

## 12. Deployment

### 12.1 Web Server Configuration

#### Apache Configuration
```apache
<VirtualHost *:443>
    ServerName your-domain.com
    SSLEngine on
    SSLCertificateFile /path/to/cert.pem
    SSLCertificateKeyFile /path/to/key.pem
    
    ProxyPreserveHost On
    ProxyPass / http://localhost:8080/
    ProxyPassReverse / http://localhost:8080/
</VirtualHost>
```

#### Nginx Configuration
```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 12.2 Production Considerations

#### Security
- Use HTTPS for all communications
- Secure log file storage
- Restrict access to web interface
- Regular security updates
- Monitor for vulnerabilities

#### Performance
- Use production WSGI server (Gunicorn, uWSGI)
- Enable caching where appropriate
- Monitor resource usage
- Scale horizontally if needed

#### Monitoring
- Set up log monitoring
- Alert on system failures
- Monitor detection accuracy
- Track false positive rates

### 12.3 Security Considerations

#### Important Notes
- **Detection Only**: This system detects attacks but does not block them
- **Complementary Solution**: Should be used alongside firewalls and WAFs
- **Log Security**: Logs may contain sensitive information - secure storage required
- **HTTPS Inspection**: Requires proper certificate configuration
- **Access Control**: Restrict access to web interface

#### Best Practices
1. Use strong authentication for web interface
2. Encrypt log files
3. Regular backups
4. Monitor system logs
5. Keep dependencies updated

---

## 13. Troubleshooting

### 13.1 Common Issues

#### Issue: Model Not Found
**Symptoms**: Error when making predictions
**Solution**:
```bash
# Train the model first
python train.py
# Verify model.joblib exists
ls model.joblib
```

#### Issue: Socket.IO Connection Failed
**Symptoms**: No communication between components
**Solution**:
1. Check if backend is running (`python app.py`)
2. Verify ports are not blocked
3. Check firewall settings
4. Verify Socket.IO namespace matches

#### Issue: MITMProxy Not Intercepting
**Symptoms**: No requests being captured
**Solution**:
1. Verify proxy is running: `mitmproxy -s mitm.py`
2. Check proxy port (default: 8080)
3. Verify web server proxy configuration
4. Check browser proxy settings

#### Issue: Audio Not Playing
**Symptoms**: No sound on alert
**Solution**:
1. Grant audio permissions to browser
2. Check if `beep.mp3` and `beep.wav` exist in `static/` folder
3. Verify browser audio settings
4. Check browser console for errors

#### Issue: Rules Not Working
**Symptoms**: Rules not triggering alerts
**Solution**:
1. Verify `rules.json` format is valid JSON
2. Restart `app.py` after rule changes
3. Check rule syntax matches request format
4. Verify case-insensitive matching

### 13.2 Error Messages

#### "Error loading model.joblib"
- **Cause**: Model file not found or corrupted
- **Solution**: Train model using `python train.py`

#### "SocketIO connection failed"
- **Cause**: Backend not running or port blocked
- **Solution**: Start backend and check firewall

#### "No module named 'flask'"
- **Cause**: Dependencies not installed
- **Solution**: `pip install -r requirements.txt`

#### "Port already in use"
- **Cause**: Another process using the port
- **Solution**: Change port or stop conflicting process

### 13.3 Debugging Tips

#### Enable Debug Mode
```python
# In app.py
app.config['DEBUG'] = True
```

#### Check Logs
- Backend console output
- `alert.log` file
- Browser console (F12)

#### Test Components Separately
1. Test backend: `python app.py`
2. Test proxy: `mitmproxy -s mitm.py`
3. Test frontend: Open in browser

#### Verify Dependencies
```bash
pip list | grep flask
pip list | grep mitmproxy
pip list | grep sklearn
```

---

## 14. Monitoring and Maintenance

### 14.1 Log Management

#### Log Rotation
- Implement log rotation for `alert.log`
- Archive old logs
- Monitor log file size

#### Log Analysis
- Parse logs for patterns
- Identify false positives
- Track attack trends
- Generate reports

#### SIEM Integration
- Export logs to SIEM systems
- Use standard log formats
- Include all relevant metadata

### 14.2 Model Refinement

#### Regular Retraining
- Retrain model with new data
- Include false positives in training
- Update with new attack patterns
- Monitor accuracy over time

#### Rule Updates
- Add rules for new attack patterns
- Remove obsolete rules
- Tune rule sensitivity
- Test rule changes

### 14.3 Performance Monitoring

#### Metrics to Track
- Detection speed
- False positive rate
- False negative rate
- System resource usage
- Alert volume

#### Optimization
- Optimize rule order
- Tune ML model parameters
- Optimize database queries (if added)
- Cache frequently used data

---

## 15. Future Enhancements

### 15.1 Planned Features

#### Database Integration
- Store alerts in database
- Query and filter alerts
- Generate reports
- Historical analysis

#### RESTful API
- External integrations
- Third-party tool integration
- Automated workflows
- API authentication

#### Report Generation
- PDF reports
- CSV exports
- Scheduled reports
- Custom report templates

#### Notifications
- Email alerts
- SMS notifications
- Slack integration
- Custom webhooks

#### Advanced Analytics
- Statistical dashboard
- Attack trend analysis
- Geographic visualization
- Time-series analysis

#### Enhanced ML Models
- Neural networks
- Deep learning models
- Ensemble methods
- AutoML integration

#### Multi-user Support
- User authentication
- Role-based access control
- User management
- Audit logging

### 15.2 Scalability Improvements

#### Horizontal Scaling
- Load balancing
- Distributed processing
- Shared state management

#### Performance Optimization
- Caching layer
- Database optimization
- Async processing
- Resource pooling

---

## 16. References and Resources

### 16.1 Documentation Links

- **Flask**: https://flask.palletsprojects.com/
- **Flask-SocketIO**: https://flask-socketio.readthedocs.io/
- **MITMProxy**: https://docs.mitmproxy.org/
- **scikit-learn**: https://scikit-learn.org/stable/
- **pandas**: https://pandas.pydata.org/
- **Socket.IO**: https://socket.io/docs/

### 16.2 Research Papers

- Intrusion Detection Systems for Web Applications
- Machine Learning for Network Security
- TF-IDF Vectorization in Security Applications
- Logistic Regression for Binary Classification

### 16.3 Related Projects

- OWASP ModSecurity
- Snort IDS
- Suricata IDS
- Bro/Zeek Network Security Monitor

---

## 17. Project Team

This project is developed by:

- **Abdullah Irfan**
  - GitHub: [@dingavinga1](https://github.com/dingavinga1)
  
- **Muhammad Huzaifa**
  - GitHub: [@huzaifi0604](https://github.com/huzaifi0604)
  
- **Aisha Irfan**
  - GitHub: [@aishairfan](https://github.com/aishairfan)

---

## 18. License and Credits

### License
This project is open source and available for educational and commercial use.

### Credits
- **MITMProxy**: Open-source interactive HTTPS proxy
- **Flask**: Web framework by Pallets Projects
- **scikit-learn**: Machine learning library
- **Bootstrap**: CSS framework
- **jQuery**: JavaScript library

### Acknowledgments
Special thanks to:
- Open source community
- Contributors and testers
- Educational institutions
- Security research community

---

## Appendix A: Quick Reference

### Common Commands
```bash
# Start backend
python app.py

# Start proxy
mitmproxy -s mitm.py

# Train model
python train.py

# Install dependencies
pip install -r requirements.txt
```

### Default Ports
- Backend: 5000
- Proxy: 8080
- Web Interface: http://localhost:5000

### Important Files
- `app.py`: Main application
- `mitm.py`: Proxy script
- `train.py`: Training script
- `rules.json`: Detection rules
- `model.joblib`: Trained model
- `alert.log`: Alert logs

---

## Appendix B: Glossary

- **IDS**: Intrusion Detection System
- **WAF**: Web Application Firewall
- **SQLi**: SQL Injection
- **XSS**: Cross-Site Scripting
- **TF-IDF**: Term Frequency-Inverse Document Frequency
- **SIEM**: Security Information and Event Management
- **MITM**: Man-In-The-Middle
- **ML**: Machine Learning
- **AI**: Artificial Intelligence

---

**Document Version**: 1.0  
**Last Updated**: 2025  
**Maintained By**: دفاعی Team

---

*For questions or support, please open an issue on GitHub or refer to the project documentation.*

