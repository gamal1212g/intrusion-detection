# دفاعی (Defensive) - Quick Reference Card
## One-Page Summary for Presentations

---

## 🎯 Elevator Pitch (30 seconds)

"دفاعی is an AI-powered intrusion detection system that protects web applications from cyber attacks. It combines rule-based detection for known attacks with machine learning for unknown threats, achieving 99% accuracy with real-time alerts in under 1 second."

---

## 🔑 Key Points

| Aspect | Details |
|--------|---------|
| **What** | AI-Supported Web Application IDS |
| **How** | Hybrid: Rule-Based + AI-Based Detection |
| **Accuracy** | 99% |
| **Speed** | < 1 second |
| **Coverage** | SQL Injection, XSS, Command Injection, Path Traversal, etc. |
| **Technology** | Python, Flask, scikit-learn, MITMProxy |

---

## 📊 Key Numbers

- **99%** Detection Accuracy
- **< 1 second** Detection Time
- **0.25%** False Positive Rate
- **0ms** Rule-Based Speed
- **50-100ms** AI-Based Speed
- **500+** Requests/Second Throughput

---

## 🏗️ Architecture (One Sentence Each)

1. **MITMProxy**: Intercepts all web traffic
2. **Flask Backend**: Runs detection algorithms
3. **Rule Engine**: Fast pattern matching for known attacks
4. **ML Model**: Detects unknown attack patterns
5. **Web Dashboard**: Real-time monitoring interface

---

## 🔄 Detection Flow

```
Request → Intercept → Extract Data → Check Rules → (No Match?) → Check AI → Alert
```

---

## 💡 Key Differentiators

1. **Hybrid Approach**: Best of both detection methods
2. **Real-Time**: Sub-second detection
3. **High Accuracy**: 99% with low false positives
4. **User-Friendly**: Web-based interface
5. **Customizable**: Easy rule configuration
6. **Open Source**: Free and extensible

---

## 🎤 Common Questions & Answers

**Q: How does it compare to commercial solutions?**  
A: Open source, customizable, 99% accuracy, affordable.

**Q: Can it block attacks?**  
A: Currently detection only; blocking planned for future.

**Q: What about false positives?**  
A: 0.25% false positive rate - very low.

**Q: How does it handle HTTPS?**  
A: MITMProxy with certificate configuration.

**Q: Can it scale?**  
A: Tested up to 500+ req/s; scalable architecture.

---

## 📝 Presentation Tips

- **Start with problem**: Web apps face constant threats
- **Show solution**: Hybrid detection approach
- **Highlight numbers**: 99% accuracy, < 1s detection
- **Demo live**: Show real-time detection
- **End strong**: Production-ready, open source

---

## 🎯 Target Messages

1. ✅ Comprehensive protection (known + unknown attacks)
2. ✅ Real-time detection (< 1 second)
3. ✅ High accuracy (99%)
4. ✅ Easy to use (web interface)
5. ✅ Production-ready system

---

## 📞 Quick Stats

- **Project Type**: Graduation Project 2025
- **Team Size**: 3 members
- **Development Time**: Academic year 2024-2025
- **Languages**: Python, JavaScript, HTML/CSS
- **License**: Open Source

---

**Print this page for quick reference during presentations!** 🛡️

