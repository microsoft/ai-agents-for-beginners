# יצירת סוכן ב-Microsoft Foundry

בתרגיל הזה תיצרו סוכן הנחיה בפרויקט Microsoft Foundry ותבדקו אותו באמצעות מידע בדיוני על טיסות. Foundry שומרת גרסה של המודל, ההוראות והכלים, ואז מפעילה את לולאת סוכן ההנחיה כשמפעילים אותו. התרגיל הזה אינו מתחבר לחברת תעופה אמיתית ואינו מזמין טיסות.

## דרישות מוקדמות

- מינוי Azure ופרויקט Microsoft Foundry עם מודל צ'אט שנפרס.
- התפקיד **Foundry User** בפרויקט. פעלו לפי [הגדרת הקורס](../00-course-setup/README.md) כדי להיכנס ולאמת את הגישה.
- פריסת מודל זמינה באזור של הפרויקט. קריאות למודל עשויות להיות כרוכות בחיובים.

## יצירת סוכן הנחיה

1. פתחו את [Microsoft Foundry](https://ai.azure.com) ובחרו בפרויקט שלכם.
2. בדף הבית של הפרויקט, תחת **בניית סוכן**, בחרו **יצירת סוכן**.
3. הזינו שם ייחודי לסוכן, לדוגמה `flight-assistant-demo`.
4. בחרו מודל שנפרס.
5. הוסיפו הוראות כגון:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. בחרו **יצירה** כדי לפתוח את סביבת המשחק של הסוכן. סקרו ושמרו את הגדרת הסוכן אם תתבקשו לעשות זאת.

## בדיקת שיחה מרובת תורות

1. שאלו: `What time does Northstar 204 depart?`
2. שאלו שאלת המשך: `Which cities does it connect?`
3. ודאו שהסוכן משיב על סמך ההוראות הבדיוניות ומבין את שאלת ההמשך באותה השיחה.

לסוכן אין נתוני טיסות בזמן אמת. תשובותיו מדגימות כיצד מתנהג סוכן הנחיה המבוסס על הוראות; הן אינן מידע על נסיעות.

## נסו את התצוגה המקדימה של Microsoft Copilot harness

Microsoft Copilot harness הוא סביבת הרצה אופציונלית עבור **סוכן הנחיה חדש**, ולא סוג סוכן נפרד. כדי לנסות אותו בפורטל, צרו סוכן הנחיה נוסף ובחרו באפשרות **שימוש ב-Microsoft Copilot harness** במהלך היצירה. בתצוגה המקדימה הנוכחית אי אפשר להעביר סוכן קיים לסביבת הרצה זו.

הפרויקט חייב להיות באזור נתמך ולהשתמש במודל שתומך בהסקה ובקריאה לכלים. התצוגה המקדימה מפעילה כברירת מחדל כלים מבודדים בסביבת העבודה, בכפוף למדיניות השירות והארגון. בדקו באמצעות נתונים בדיוניים, עיינו במגבלות התצוגה המקדימה ב [מדריך Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), ואל תשתמשו בתצוגה המקדימה לעומסי עבודה בסביבת ייצור.

לשימוש ב-SDK, עיינו ב [דוגמה להפעלה של harness של סוכן הנחיה](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). היא יוצרת סוכן בעל שם ייחודי, מפעילה אותו דרך נקודת קצה של Responses המוגדרת לסוכן ומסירה את השיחה ואת הסוכן.

## בחרו בסוכן מתארח כשאתם זקוקים לקוד משלכם

סוכן מתארח הוא מסלול פריסה שונה: אתם מספקים את קוד היישום ואת המסגרת, ו-Foundry מפעילה את השירות שנוצר. הפריסה דורשת הרשאות נוספות בפרויקט והגדרת שירות; הגדרת סוכן הנחיה או רכיב מקומי `ResponsesHostServer` לבדם אינם פורסים קוד.

פעלו לפי [מדריך ההתחלה המהירה העדכני לסוכנים מתארחים](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ודוגמת [Responses של Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). התיעוד מפרט את הרשאות הפרויקט, הדרישות המוקדמות למודל ולעקיבה, את הפריסה, ההפעלה והניקוי. להסבר על ההבדל בין סוכני מסגרת מקומיים לסוכנים שנפרסו, עיינו ב [שיעור 16](../16-deploying-scalable-agents/README.md).

## ניקוי

מחקו רק את סוכן ההדגמה שיצרתם, אם אינכם זקוקים לו עוד. השאירו את הפרויקט המשותף ואת פריסת המודל אם הם משמשים שיעורים או לומדים אחרים. דוגמת ה-SDK harness מסירה אוטומטית את הגרסה ואת השיחה שיצרה.

## קריאה נוספת

- [יצירת סוכן הנחיה](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [סוכני הנחיה ב-Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [שימוש ב-Microsoft Copilot harness עם סוכני הנחיה (תצוגה מקדימה)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [פריסת סוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [בקרת גישה מבוססת תפקידים ב-Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->