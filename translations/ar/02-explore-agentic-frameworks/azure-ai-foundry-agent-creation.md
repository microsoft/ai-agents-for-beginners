# إنشاء وكيل في Microsoft Foundry

في هذا التمرين، ستنشئ وكيلًا موجّهًا في مشروع Microsoft Foundry وتختبره باستخدام معلومات رحلات جوية خيالية. يخزّن Foundry إصدارًا من النموذج والتعليمات والأدوات، ثم يشغّل حلقة الوكيل الموجّه عند استدعائه. لا يتصل هذا التمرين بشركة طيران حقيقية ولا يحجز رحلات.

## المتطلبات الأساسية

- اشتراك Azure ومشروع Microsoft Foundry يتضمنان نموذج دردشة منشورًا.
- دور **Foundry User** في المشروع. اتبع [إعداد الدورة التدريبية](../00-course-setup/README.md) لتسجيل الدخول والتحقق من الوصول.
- يجب أن يكون نشر نموذج متاحًا في منطقة مشروعك. قد تترتب رسوم على استدعاءات النموذج.

## إنشاء وكيل موجّه

1. افتح [Microsoft Foundry](https://ai.azure.com) وحدد مشروعك.
2. في الصفحة الرئيسية للمشروع، ضمن **إنشاء وكيل**, حدد **إنشاء وكيل**.
3. أدخل اسمًا فريدًا للوكيل، مثل `flight-assistant-demo`.
4. اختر نموذجًا منشورًا.
5. أضف تعليمات مثل:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. حدد **إنشاء** لفتح مساحة تجربة الوكيل. راجع تعريف الوكيل واحفظه إذا طُلب منك ذلك.

## اختبار محادثة متعددة الأدوار

1. اسأل: `What time does Northstar 204 depart?`
2. اطرح سؤالًا للمتابعة: `Which cities does it connect?`
3. تأكد من أن الوكيل يجيب استنادًا إلى التعليمات الخيالية ويفهم سؤال المتابعة ضمن المحادثة نفسها.

لا يملك الوكيل بيانات رحلات جوية آنية. توضح إجاباته كيفية تصرف وكيل موجّه يستند إلى التعليمات؛ وهي ليست معلومات سفر.

## جرّب معاينة Microsoft Copilot harness

يُعد Microsoft Copilot harness بيئة تشغيل اختيارية لـ **وكيل موجّه جديد**, وليس نوعًا مستقلًا من الوكلاء. لتجربته في البوابة، أنشئ وكيلًا موجّهًا آخر وحدد **استخدام Microsoft Copilot harness** أثناء الإنشاء. لا يمكنك تبديل وكيل موجود إلى بيئة التشغيل هذه في المعاينة الحالية.

يجب أن يكون المشروع في منطقة مدعومة وأن يتضمن نموذجًا يدعم الاستدلال واستدعاء الأدوات. تتيح المعاينة أدوات مساحة العمل المعزولة افتراضيًا، وفقًا لسياسات الخدمة والمؤسسة. اختبر باستخدام بيانات خيالية، وراجع قيود المعاينة في [دليل Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)، ولا تستخدم هذه المعاينة لأعباء العمل الإنتاجية.

للتعرّف على مسار SDK، راجع [نموذج harness للوكيل الموجّه القابل للتشغيل](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)القابل للتشغيل. ينشئ النموذج وكيلًا ذا اسم فريد، ويستدعيه عبر نقطة نهاية Responses مقيّدة بنطاق الوكيل، ثم يزيل المحادثة والوكيل.

## اختر وكيلًا مستضافًا عندما تحتاج إلى استخدام التعليمات البرمجية الخاصة بك

يختلف الوكيل المستضاف باعتباره مسار نشر مختلفًا: إذ توفر التعليمات البرمجية للتطبيق وإطاره، ويشغّل Foundry الخدمة الناتجة. يتطلب النشر أذونات إضافية للمشروع وإعدادًا للخدمة؛ أما تعريف الوكيل الموجّه أو `ResponsesHostServer` بمفرده فلا ينشر التعليمات البرمجية.

اتبع [دليل البدء السريع للوكيل المستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) الحالي و [نموذج Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). يوثّق هذا الدليل أذونات المشروع ومتطلبات النموذج والتتبّع والنشر والاستدعاء والتنظيف. لمعرفة الفرق بين وكلاء إطار العمل المحليين والوكلاء المنشورين، راجع [الدرس 16](../16-deploying-scalable-agents/README.md).

## التنظيف

احذف الوكيل التجريبي الذي أنشأته فقط إذا لم تعد بحاجة إليه. اترك المشروع المشترك ونشر النموذج إذا كانا مستخدمين في دروس أو من متعلمين آخرين. يزيل نموذج SDK harness الإصدار والمحادثة اللذين أنشأهما تلقائيًا.

## قراءات إضافية

- [إنشاء وكيل موجّه](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [الوكلاء الموجّهون في Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [استخدام Microsoft Copilot harness مع الوكلاء الموجّهين (معاينة)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [نشر وكيل مستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [التحكم في الوصول المستند إلى الأدوار في Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->