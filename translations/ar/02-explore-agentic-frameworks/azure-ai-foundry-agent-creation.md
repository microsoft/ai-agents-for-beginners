# إنشاء وكيل في Microsoft Foundry

في هذا التمرين، ستنشئ وكيلًا موجّهًا في مشروع Microsoft Foundry، وستختبره باستخدام معلومات رحلات جوية خيالية. يخزّن Foundry إصدارًا من النموذج والتعليمات والأدوات، ثم يشغّل حلقة الوكيل الموجّه عند استدعائه. لا يتصل هذا التمرين بشركة طيران حقيقية ولا يحجز رحلات.

## المتطلبات الأساسية

- اشتراك Azure ومشروع Microsoft Foundry يتضمن نموذج محادثة منشورًا.
- دور **مستخدم Foundry** في المشروع. اتبع [إعداد الدورة التدريبية](../00-course-setup/README.md) لتسجيل الدخول والتحقق من إمكانية الوصول.
- توفر نشر نموذج في منطقة مشروعك. قد تترتب رسوم على استدعاءات النماذج.

## إنشاء وكيل موجّه

1. افتح [Microsoft Foundry](https://ai.azure.com) وحدد مشروعك.
2. في الصفحة الرئيسية للمشروع، ضمن **إنشاء وكيل**، حدد **إنشاء وكيل**.
3. أدخل اسمًا فريدًا للوكيل، مثل `flight-assistant-demo`.
4. اختر نموذجًا منشورًا.
5. أضف تعليمات مثل:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. حدد **إنشاء** لفتح ساحة اختبار الوكيل. راجع تعريف الوكيل واحفظه إذا طُلب منك ذلك.

## اختبار محادثة متعددة الأدوار

1. اسأل: `What time does Northstar 204 depart?`
2. اطرح سؤال متابعة: `Which cities does it connect?`
3. تأكد من أن الوكيل يجيب استنادًا إلى التعليمات الخيالية، ويفهم سؤال المتابعة ضمن المحادثة نفسها.

ليس لدى الوكيل بيانات رحلات جوية آنية. توضح إجاباته كيفية عمل الوكيل الموجّه المدعوم بالتعليمات؛ وهي ليست معلومات سفر.

## تجربة معاينة بيئة تشغيل Microsoft Copilot

بيئة تشغيل Microsoft Copilot هي بيئة تشغيل اختيارية لـ **وكيل موجّه جديد**، وليست نوعًا منفصلًا من الوكلاء. لتجربتها في المدخل، أنشئ وكيلًا موجّهًا آخر وحدد **استخدام بيئة تشغيل Microsoft Copilot** أثناء الإنشاء. لا يمكنك تبديل وكيل موجود إلى بيئة التشغيل هذه في المعاينة الحالية.

يجب أن يكون المشروع في منطقة مدعومة وأن يتضمن نموذجًا يدعم الاستدلال واستدعاء الأدوات. تتيح المعاينة أدوات مساحة العمل المعزولة افتراضيًا، وفقًا لسياسات الخدمة والمؤسسة. اختبر باستخدام بيانات خيالية، وراجع قيود المعاينة في [دليل بيئة تشغيل Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)، ولا تستخدم هذه المعاينة لأحمال عمل الإنتاج.

لمسار SDK، راجع [نموذج بيئة تشغيل الوكيل الموجّه القابل للتشغيل](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). ينشئ النموذج وكيلًا باسم فريد، ويستدعيه عبر نقطة نهاية Responses محددة النطاق بالوكيل، ويحذف المحادثة والوكيل.

## اختر وكيلًا مستضافًا عندما تحتاج إلى استخدام التعليمات البرمجية الخاصة بك

الوكيل المستضاف هو مسار نشر مختلف: فأنت توفر رمز التطبيق وإطاره، ويشغّل Foundry الخدمة الناتجة. يتطلب النشر أذونات إضافية للمشروع وإعداد الخدمة؛ ولا يؤدي تعريف وكيل موجّه أو `ResponsesHostServer` محلي وحده إلى نشر التعليمات البرمجية.

اتبع [دليل البدء السريع الحالي للوكيل المستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) و[نموذج Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). يوثّق الدليل أذونات المشروع ومتطلبات النموذج والتتبّع والنشر والاستدعاء والتنظيف. لمعرفة الفرق بين وكلاء إطار العمل المحليين والوكلاء المنشورين، راجع [الدرس 16](../16-deploying-scalable-agents/README.md).

## التنظيف

احذف الوكيل التجريبي الذي أنشأته فقط إذا لم تعد بحاجة إليه. أبقِ المشروع المشترك ونشر النموذج إذا كانا مستخدمين في دروس أخرى أو من متعلمين آخرين. يحذف نموذج بيئة تشغيل SDK الإصدار والمحادثة اللذين أنشأهما تلقائيًا.

## قراءات إضافية

- [إنشاء وكيل موجّه](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [الوكلاء الموجّهون في Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [استخدام بيئة تشغيل Microsoft Copilot مع الوكلاء الموجّهين (معاينة)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [نشر وكيل مستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [التحكم في الوصول المستند إلى الأدوار في Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->