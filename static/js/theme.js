/* ============================================================
   PulseGuard — Language & Preference Manager
   Handles EN/AR toggle, RTL, mute state, localStorage persistence
   ============================================================ */

const PG = (() => {
  /* ── Translations dictionary ──────────────────────────────── */
  const T = {
    en: {
      /* Navbar */
      nav_home: 'Home', nav_features: 'Features', nav_pricing: 'Pricing',
      nav_console: 'Console', nav_dashboard: 'Dashboard', nav_admin: 'Admin',
      nav_get_started: 'Get Started', nav_login: 'Admin Login',

      /* Landing hero */
      hero_tag: 'AI-Powered Network Security',
      hero_title: 'Detect Threats in Real Time',
      hero_sub: 'PulseGuard monitors your HTTP traffic 24/7 using hybrid AI and rule-based detection, alerting you to intrusions before damage is done.',
      hero_cta_primary: 'Get Started Free',
      hero_cta_secondary: 'Watch Demo',

      /* Features */
      features_title: 'Built for Security Teams',
      features_sub: 'Everything you need to monitor, detect, and respond to web-layer threats.',
      feat1_title: 'AI Detection Engine',
      feat1_desc: 'TF-IDF + Logistic Regression model trained on thousands of benign and malicious URL patterns.',
      feat2_title: 'Rule-Based Alerts',
      feat2_desc: 'Custom JSON rules for SQL Injection, XSS, Command Injection, Path Traversal, and more.',
      feat3_title: 'Live Console',
      feat3_desc: 'Real-time Socket.IO alert stream with severity classification and audio notifications.',
      feat4_title: 'Analytics Dashboard',
      feat4_desc: 'Charts, timelines, attack category breakdowns, and top-target URL tracking.',
      feat5_title: 'MITM Proxy Bridge',
      feat5_desc: 'mitmproxy integration captures all HTTP/HTTPS traffic transparently without app modification.',
      feat6_title: 'Retrain On Demand',
      feat6_desc: 'Upload your own dataset and retrain the ML model directly from the browser.',

      /* Pricing */
      pricing_title: 'Simple, Transparent Pricing',
      pricing_sub: 'Choose a plan that matches your organization size. All plans include full IDS functionality.',
      plan_mo: '/ month', plan_yr: '/ year',
      plan_cta: 'Get Started', plan_contact: 'Contact Sales',
      pricing_note: 'All prices in EGP. Cancel anytime.',

      /* Console */
      console_title: 'Live Threat Console',
      console_subtitle: 'Real-time alert stream from mitmproxy',
      console_clear: 'Clear', console_mute: 'Mute', console_unmute: 'Unmute',
      console_search: 'Search alerts…', console_filter_all: 'All Categories',
      console_empty_title: 'No alerts yet',
      console_empty_desc: 'Waiting for traffic — start mitmproxy to begin monitoring.',
      console_train_title: 'Retrain Model',
      console_good_label: 'Good queries file path', console_bad_label: 'Bad queries file path',
      console_train_btn: 'Start Training',
      console_shortcuts: 'Keyboard shortcuts: / to search  ·  C to clear  ·  M to mute',

      /* Dashboard */
      dash_title: 'Analytics Dashboard',
      dash_subtitle: 'Historical threat analysis',
      dash_total: 'Total Alerts', dash_today: "Today's Alerts",
      dash_common: 'Top Attack Type', dash_unique: 'Unique URLs',
      dash_chart_timeline: 'Alert Timeline', dash_chart_cats: 'Attack Categories',
      dash_chart_urls: 'Top Targeted URLs', dash_export: 'Export CSV',
      dash_recent: 'Recent Alerts',

      /* Admin */
      admin_login_title: 'Admin Login',
      admin_email: 'Email Address', admin_pass: 'Password',
      admin_login_btn: 'Sign In',
      admin_requests_title: 'Subscription Requests',
      admin_filter: 'Filter', admin_reset: 'Reset',
      admin_export: 'Export CSV', admin_delete: 'Delete',
      admin_print: 'Print',

      /* Register */
      reg_title: 'Subscribe to PulseGuard',
      reg_sub: 'Protect your organization with AI-powered intrusion detection.',
      reg_plan: 'Select Plan', reg_info: 'Your Details',
      reg_name: 'Full Name', reg_email: 'Email Address',
      reg_phone: 'Phone Number', reg_company: 'Company / Organization',
      reg_type: 'Organization Type', reg_country: 'Country',
      reg_pay: 'Pay with Stripe', reg_reserve: 'Reserve (Contact for Payment)',

      /* Misc */
      copy_right: '© 2025 PulseGuard. All rights reserved.',
      loading: 'Loading…', error_generic: 'An error occurred.',
    },
    ar: {
      nav_home: 'الرئيسية', nav_features: 'المميزات', nav_pricing: 'الأسعار',
      nav_console: 'وحدة التحكم', nav_dashboard: 'لوحة التحكم', nav_admin: 'الإدارة',
      nav_get_started: 'ابدأ الآن', nav_login: 'تسجيل دخول الإدارة',

      hero_tag: 'أمان الشبكات بالذكاء الاصطناعي',
      hero_title: 'اكتشف التهديدات في الوقت الفعلي',
      hero_sub: 'تراقب PulseGuard حركة HTTP الخاصة بك على مدار الساعة باستخدام الكشف الهجين بالذكاء الاصطناعي والقواعد، وتنبهك للاختراقات قبل وقوع الضرر.',
      hero_cta_primary: 'ابدأ مجاناً',
      hero_cta_secondary: 'شاهد العرض',

      features_title: 'مصمم لفرق الأمن',
      features_sub: 'كل ما تحتاجه لمراقبة التهديدات واكتشافها والاستجابة لها على مستوى طبقة الويب.',
      feat1_title: 'محرك الكشف بالذكاء الاصطناعي',
      feat1_desc: 'نموذج TF-IDF + الانحدار اللوجستي مدرَّب على آلاف من أنماط URL الحميدة والضارة.',
      feat2_title: 'تنبيهات قائمة على القواعد',
      feat2_desc: 'قواعد JSON مخصصة لـ SQL Injection وXSS وCommand Injection وPath Traversal والمزيد.',
      feat3_title: 'وحدة تحكم مباشرة',
      feat3_desc: 'تدفق تنبيهات Socket.IO في الوقت الفعلي مع تصنيف الخطورة والإشعارات الصوتية.',
      feat4_title: 'لوحة تحليلات',
      feat4_desc: 'مخططات وجداول زمنية وتحليل تصنيفات الهجمات وتتبع أكثر عناوين URL استهدافاً.',
      feat5_title: 'جسر MITM Proxy',
      feat5_desc: 'تكامل mitmproxy يلتقط جميع حركة HTTP/HTTPS بشفافية دون تعديل التطبيق.',
      feat6_title: 'إعادة التدريب عند الطلب',
      feat6_desc: 'ارفع مجموعة بياناتك الخاصة وأعد تدريب نموذج ML مباشرة من المتصفح.',

      pricing_title: 'أسعار بسيطة وشفافة',
      pricing_sub: 'اختر خطة تناسب حجم مؤسستك. تشمل جميع الخطط وظائف IDS الكاملة.',
      plan_mo: '/ شهرياً', plan_yr: '/ سنوياً',
      plan_cta: 'ابدأ الآن', plan_contact: 'تواصل مع المبيعات',
      pricing_note: 'جميع الأسعار بالجنيه المصري. إلغاء في أي وقت.',

      console_title: 'وحدة التهديدات المباشرة',
      console_subtitle: 'تدفق التنبيهات في الوقت الفعلي من mitmproxy',
      console_clear: 'مسح', console_mute: 'كتم الصوت', console_unmute: 'تفعيل الصوت',
      console_search: 'البحث في التنبيهات…', console_filter_all: 'جميع الفئات',
      console_empty_title: 'لا توجد تنبيهات بعد',
      console_empty_desc: 'في انتظار حركة المرور — شغّل mitmproxy لبدء المراقبة.',
      console_train_title: 'إعادة تدريب النموذج',
      console_good_label: 'مسار ملف الاستعلامات الجيدة',
      console_bad_label: 'مسار ملف الاستعلامات السيئة',
      console_train_btn: 'بدء التدريب',
      console_shortcuts: 'اختصارات لوحة المفاتيح: / للبحث  ·  C للمسح  ·  M لكتم الصوت',

      dash_title: 'لوحة التحليلات',
      dash_subtitle: 'تحليل التهديدات التاريخية',
      dash_total: 'إجمالي التنبيهات', dash_today: 'تنبيهات اليوم',
      dash_common: 'أكثر نوع هجوم', dash_unique: 'عناوين URL فريدة',
      dash_chart_timeline: 'الجدول الزمني للتنبيهات',
      dash_chart_cats: 'فئات الهجمات',
      dash_chart_urls: 'أكثر عناوين URL استهدافاً',
      dash_export: 'تصدير CSV',
      dash_recent: 'التنبيهات الأخيرة',

      admin_login_title: 'تسجيل دخول الإدارة',
      admin_email: 'البريد الإلكتروني', admin_pass: 'كلمة المرور',
      admin_login_btn: 'تسجيل الدخول',
      admin_requests_title: 'طلبات الاشتراك',
      admin_filter: 'تصفية', admin_reset: 'إعادة تعيين',
      admin_export: 'تصدير CSV', admin_delete: 'حذف',
      admin_print: 'طباعة',

      reg_title: 'اشترك في PulseGuard',
      reg_sub: 'احمِ مؤسستك بنظام كشف التسلل المدعوم بالذكاء الاصطناعي.',
      reg_plan: 'اختر الخطة', reg_info: 'بياناتك',
      reg_name: 'الاسم الكامل', reg_email: 'البريد الإلكتروني',
      reg_phone: 'رقم الهاتف', reg_company: 'الشركة / المؤسسة',
      reg_type: 'نوع المؤسسة', reg_country: 'الدولة',
      reg_pay: 'الدفع عبر Stripe', reg_reserve: 'حجز (التواصل للدفع)',

      copy_right: '© 2025 PulseGuard. جميع الحقوق محفوظة.',
      loading: 'جار التحميل…', error_generic: 'حدث خطأ.',
    }
  };

  /* ── State ────────────────────────────────────────────────── */
  let currentLang  = localStorage.getItem('pg-lang')  || 'en';
  let isMuted      = localStorage.getItem('pg-mute')  === 'true';
  let currentTheme = localStorage.getItem('pg-theme') || 'dark';

  /* ── Language ─────────────────────────────────────────────── */
  function applyLang(lang) {
    currentLang = lang;
    localStorage.setItem('pg-lang', lang);
    const html = document.documentElement;
    html.setAttribute('lang', lang);
    html.setAttribute('dir', lang === 'ar' ? 'rtl' : 'ltr');

    const dict = T[lang] || T.en;

    // Elements with data-i18n attribute
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      const val = dict[key];
      if (val == null) return;
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
        if (el.placeholder !== undefined) el.placeholder = val;
      } else if (el.tagName === 'OPTION' && el.hasAttribute('data-i18n-val')) {
        // skip value-bearing options
      } else {
        el.textContent = val;
      }
    });

    // Update lang toggle buttons
    document.querySelectorAll('.pg-lang-btn').forEach(btn => {
      btn.textContent = lang === 'en' ? 'عربي' : 'English';
      btn.setAttribute('aria-label', lang === 'en' ? 'Switch to Arabic' : 'التبديل إلى الإنجليزية');
    });
  }

  function toggleLang() {
    applyLang(currentLang === 'en' ? 'ar' : 'en');
  }

  function t(key) {
    return (T[currentLang] || T.en)[key] || key;
  }

  /* ── Theme (dark / light) ─────────────────────────────────── */
  function applyTheme(theme) {
    currentTheme = theme;
    localStorage.setItem('pg-theme', theme);
    document.documentElement.setAttribute('data-theme', theme);

    document.querySelectorAll('.pg-theme-btn').forEach(btn => {
      if (theme === 'light') {
        btn.innerHTML = '<i class="fas fa-moon"></i>';
        btn.setAttribute('title', 'Switch to Dark Mode');
        btn.setAttribute('aria-label', 'Switch to Dark Mode');
      } else {
        btn.innerHTML = '<i class="fas fa-sun"></i>';
        btn.setAttribute('title', 'Switch to Light Mode');
        btn.setAttribute('aria-label', 'Switch to Light Mode');
      }
    });

    // Update Chart.js defaults if charts exist
    if (window.Chart) {
      const textColor   = theme === 'light' ? '#64748b' : '#94a3b8';
      const borderColor = theme === 'light' ? 'rgba(15,23,42,0.08)' : 'rgba(255,255,255,0.06)';
      Chart.defaults.color       = textColor;
      Chart.defaults.borderColor = borderColor;
    }
  }

  function toggleTheme() {
    applyTheme(currentTheme === 'dark' ? 'light' : 'dark');
  }

  /* ── Mute ─────────────────────────────────────────────────── */
  function getMuted() { return isMuted; }

  function setMuted(val) {
    isMuted = val;
    localStorage.setItem('pg-mute', val ? 'true' : 'false');
    document.querySelectorAll('.pg-mute-btn').forEach(btn => {
      btn.setAttribute('data-muted', val ? 'true' : 'false');
      const icon = btn.querySelector('i');
      if (icon) {
        icon.className = val ? 'fas fa-volume-mute' : 'fas fa-volume-up';
      }
      const label = btn.querySelector('.mute-label');
      if (label) label.textContent = t(val ? 'console_unmute' : 'console_mute');
    });
  }

  function toggleMute() { setMuted(!isMuted); }

  /* ── Toast ────────────────────────────────────────────────── */
  function toast(type, title, msg, duration = 4000) {
    let container = document.getElementById('pg-toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'pg-toast-container';
      document.body.appendChild(container);
    }
    const icons = { success: 'fa-check-circle', error: 'fa-times-circle', warning: 'fa-exclamation-triangle', info: 'fa-info-circle' };
    const el = document.createElement('div');
    el.className = `pg-toast pg-toast-${type}`;
    el.innerHTML = `
      <i class="fas ${icons[type] || icons.info} pg-toast-icon"></i>
      <div class="pg-toast-body">
        <div class="pg-toast-title">${title}</div>
        ${msg ? `<div class="pg-toast-msg">${msg}</div>` : ''}
      </div>
    `;
    container.appendChild(el);
    setTimeout(() => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(10px) scale(0.95)';
      el.style.transition = 'all 0.25s ease';
      setTimeout(() => el.remove(), 260);
    }, duration);
  }

  /* ── Severity ─────────────────────────────────────────────── */
  function getSeverity(category) {
    const map = {
      'SQL Injection':   { level: 'critical', label: 'Critical' },
      'XSS':             { level: 'high',     label: 'High' },
      'Command Injection': { level: 'critical', label: 'Critical' },
      'Path Traversal':  { level: 'high',     label: 'High' },
      'LDAP Injection':  { level: 'high',     label: 'High' },
      'XML Injection':   { level: 'medium',   label: 'Medium' },
      'SSI Injection':   { level: 'medium',   label: 'Medium' },
      'AI Detection':    { level: 'medium',   label: 'Medium' },
      'Other':           { level: 'low',      label: 'Low' },
    };
    return map[category] || { level: 'low', label: 'Low' };
  }

  function categorizeAlert(alertText) {
    const t = alertText.toLowerCase();
    if (t.includes('sql') || t.includes('union') || t.includes('drop table') || t.includes('insert') || t.includes('update') || t.includes('delete') || t.includes('select') || t.includes('comment') || t.includes('boolean') || t.includes('blind') || t.includes('or condition')) return 'SQL Injection';
    if (t.includes('xss') || t.includes('script') || t.includes('onerror') || t.includes('svg') || t.includes('base64')) return 'XSS';
    if (t.includes('command injection')) return 'Command Injection';
    if (t.includes('path traversal')) return 'Path Traversal';
    if (t.includes('ldap')) return 'LDAP Injection';
    if (t.includes('xml')) return 'XML Injection';
    if (t.includes('ssi')) return 'SSI Injection';
    if (t.includes('ai detected')) return 'AI Detection';
    return 'Other';
  }

  /* ── CSV Export ───────────────────────────────────────────── */
  function exportCSV(data, filename) {
    if (!data || !data.length) { toast('warning', 'No data', 'Nothing to export.'); return; }
    const keys = Object.keys(data[0]);
    const csv = [
      keys.join(','),
      ...data.map(row => keys.map(k => `"${String(row[k] ?? '').replace(/"/g, '""')}"`).join(','))
    ].join('\n');
    const blob = new Blob(['\uFEFF' + csv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'pulseguard-export.csv';
    a.click();
    URL.revokeObjectURL(url);
    toast('success', 'Exported', `${data.length} rows saved to ${filename}.`);
  }

  /* ── Init ─────────────────────────────────────────────────── */
  function init() {
    applyLang(currentLang);
    setMuted(isMuted);
    applyTheme(currentTheme);

    // Wire lang toggle buttons
    document.querySelectorAll('.pg-lang-btn').forEach(btn => {
      btn.addEventListener('click', toggleLang);
    });
    // Wire mute buttons
    document.querySelectorAll('.pg-mute-btn').forEach(btn => {
      btn.addEventListener('click', toggleMute);
    });
    // Wire theme toggle buttons
    document.querySelectorAll('.pg-theme-btn').forEach(btn => {
      btn.addEventListener('click', toggleTheme);
    });
    // Mobile sidebar toggle
    document.querySelectorAll('[data-sidebar-toggle]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelector('.pg-sidebar')?.classList.toggle('open');
      });
    });
  }

  document.addEventListener('DOMContentLoaded', init);

  /* ── Public API ───────────────────────────────────────────── */
  return { t, toast, getMuted, setMuted, toggleMute, exportCSV, getSeverity, categorizeAlert, toggleLang, getLang: () => currentLang, toggleTheme, getTheme: () => currentTheme };
})();
