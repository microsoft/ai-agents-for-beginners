# دليل تكامل خادم MCP

## المتطلبات الأساسية
- تثبيت Node.js (الإصدار 14 أو أحدث)
- مدير الحزم npm
- بيئة Python مع التبعيات المطلوبة

## خطوات الإعداد

1. **تثبيت حزمة خادم MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **بدء تشغيل خادم MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   ينبغي أن يبدأ الخادم ويعرض عنوان URL للاتصال.

3. **التحقق من الاتصال**
   - ابحث عن رمز القابس (🔌) في واجهة Chainlit لديك
   - رقم (1) ينبغي أن يظهر بجوار رمز القابس، مشيرًا إلى نجاح الاتصال
   - ينبغي أن تعرض وحدة التحكم: "GitHub plugin setup completed successfully" (إلى جانب أسطر حالة إضافية)

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

1. **تعارض المنافذ**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   الحل: غيّر المنفذ باستخدام:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **مشكلات المصادقة**
   - تأكد من إعداد بيانات اعتماد GitHub على النحو الصحيح
   - تحقق من أن ملف .env يحتوي على الرموز المطلوبة
   - تحقق من إمكانية الوصول إلى واجهة GitHub البرمجية

3. **فشل الاتصال**
   - تأكد من أن الخادم يعمل على المنفذ المتوقع
   - تحقق من إعدادات جدار الحماية
   - تحقق من أن بيئة Python تحتوي على الحزم المطلوبة

## التحقق من الاتصال

يكون خادم MCP متصلًا على النحو الصحيح عندما:
1. تعرض وحدة التحكم "GitHub plugin setup completed successfully"
2. تعرض سجلات الاتصال "✓ MCP Connection Status: Active"
3. تعمل أوامر GitHub في واجهة الدردشة

## متغيرات البيئة

مطلوبة في ملف .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## اختبار الاتصال

أرسل رسالة الاختبار هذه في الدردشة:
```
Show me the repositories for username: [GitHub Username]
```
ستعرض الاستجابة الناجحة معلومات المستودع.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->