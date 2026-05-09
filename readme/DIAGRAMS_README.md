# PlantUML Diagrams Documentation

## المخططات المتوفرة | Available Diagrams

### 1. System Architecture Diagram (`system_diagram.puml`)
**مخطط معمارية النظام الكاملة**

يوضح:
- طبقات النظام (Client, Proxy, Detection, Frontend)
- المكونات الرئيسية
- الاتصالات بين المكونات
- قواعد البيانات

**كيفية العرض**:
```bash
# Online
http://www.plantuml.com/plantuml/uml/... (paste code)

# VS Code Extension
Install: PlantUML extension
Right-click → Preview Diagram

# Command Line
java -jar plantuml.jar system_diagram.puml
```

---

### 2. Data Flow Diagram (`data_flow_diagram.puml`)
**مخطط تدفق البيانات**

يوضح:
- تدفق البيانات من الطلب حتى الإنذار
- عملية الكشف (Rule-based vs AI-based)
- القرارات والشرطيات

**استخدام**: لفهم كيفية معالجة الطلبات خطوة بخطوة

---

### 3. Component Diagram (`component_diagram.puml`)
**مخطط المكونات**

يوضح:
- المكونات البرمجية
- الواجهات (Interfaces)
- العلاقات بين المكونات
- قواعد البيانات

**استخدام**: لفهم البنية البرمجية للمشروع

---

### 4. Sequence Diagram (`sequence_diagram.puml`)
**مخطط التسلسل**

يوضح:
- التفاعل بين المكونات عبر الزمن
- رسائل SocketIO
- عملية الكشف بالتفصيل
- تدفق الإنذارات

**استخدام**: لفهم التفاعل بين المكونات في سيناريو حقيقي

---

### 5. Training Process Diagram (`training_diagram.puml`)
**مخطط عملية التدريب**

يوضح:
- خطوات تدريب النموذج
- معالجة البيانات
- TF-IDF Vectorization
- حفظ النموذج

**استخدام**: لفهم كيفية تدريب نموذج التعلم الآلي

---

## كيفية استخدام المخططات | How to Use Diagrams

### الطريقة 1: PlantUML Online Editor
1. افتح: http://www.plantuml.com/plantuml/uml/
2. انسخ محتوى ملف `.puml`
3. الصق في المحرر
4. المخطط سيظهر تلقائياً
5. يمكنك تصديره كـ PNG أو SVG

### الطريقة 2: VS Code Extension
1. تثبيت إضافة "PlantUML"
2. فتح ملف `.puml`
3. اضغط `Alt+D` أو `Ctrl+Shift+P` → "PlantUML: Preview"
4. المخطط سيظهر في نافذة جانبية

### الطريقة 3: Command Line
```bash
# تثبيت PlantUML
# Download from: https://plantuml.com/download

# تحويل المخطط
java -jar plantuml.jar system_diagram.puml

# سيتم إنشاء ملف PNG
```

### الطريقة 4: IntelliJ IDEA / PyCharm
1. تثبيت إضافة PlantUML
2. فتح ملف `.puml`
3. المخطط سيظهر تلقائياً

---

## إضافة المخططات للتقرير | Adding to Report

### في Markdown
```markdown
![System Architecture](system_diagram.png)
```

### في Word
1. تصدير المخطط كـ PNG
2. إدراج الصورة في Word
3. إضافة عنوان وتوضيح

### في LaTeX
```latex
\begin{figure}[h]
    \centering
    \includegraphics[width=\textwidth]{system_diagram.png}
    \caption{System Architecture}
\end{figure}
```

---

## تخصيص المخططات | Customization

### تغيير الألوان
```plantuml
skinparam componentStyle rectangle
skinparam backgroundColor #FFFFFF
skinparam component {
    BackgroundColor #E8F4F8
    BorderColor #2E86AB
}
```

### تغيير الخط
```plantuml
skinparam defaultFontName "Arial"
skinparam defaultFontSize 12
```

### إضافة ملاحظات
```plantuml
note right of Component
    This is a note
    explaining the component
end note
```

---

## الملفات المتوفرة | Available Files

1. `system_diagram.puml` - مخطط المعمارية الكاملة
2. `data_flow_diagram.puml` - مخطط تدفق البيانات
3. `component_diagram.puml` - مخطط المكونات
4. `sequence_diagram.puml` - مخطط التسلسل
5. `training_diagram.puml` - مخطط عملية التدريب

---

## نصائح | Tips

1. **استخدم PlantUML Online** للعرض السريع
2. **VS Code Extension** أفضل للتطوير
3. **PNG** للتقارير، **SVG** للعروض التقديمية
4. **حافظ على المخططات بسيطة** وواضحة
5. **أضف ملاحظات** لتوضيح النقاط المهمة

---

**تم إنشاء المخططات باستخدام PlantUML** 📊


