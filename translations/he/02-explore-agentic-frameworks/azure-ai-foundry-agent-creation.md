# יצירת סוכן ב-Microsoft Foundry

בתרגיל הזה תיצרו סוכן הנחיות בפרויקט Microsoft Foundry ותבדקו אותו באמצעות מידע בדיוני על טיסות. Foundry מאחסן גרסה של המודל, הנחיות וכלים, ולאחר מכן מפעיל את לולאת סוכן ההנחיות כשמפעילים אותו. התרגיל הזה אינו מתחבר לחברת תעופה אמיתית ואינו מזמין טיסות.

## דרישות מוקדמות

- מנוי Azure ופרויקט Microsoft Foundry עם מודל צ'אט שנפרס.
- התפקיד **Foundry User** בפרויקט. פעלו לפי [הגדרת הקורס](../00-course-setup/README.md) כדי להיכנס ולאמת את הגישה.
- פריסת מודל זמינה באזור הפרויקט שלכם. קריאות למודל עשויות להיות כרוכות בתשלום.

## יצירת סוכן הנחיות

1. פתחו את [Microsoft Foundry](https://ai.azure.com) ובחרו את הפרויקט שלכם.
2. בדף הבית של הפרויקט, תחת **Build an agent**, בחרו **Create an agent**.
3. הזינו שם ייחודי לסוכן, כגון `flight-assistant-demo`.
4. בחרו מודל שנפרס.
5. הוסיפו הנחיות, למשל:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. בחרו **Create** כדי לפתוח את סביבת הניסוי של הסוכן. בדקו ושמרו את הגדרת הסוכן, אם תתבקשו.

## בדיקת שיחה מרובת פניות

1. שאלו: `What time does Northstar 204 depart?`
2. שאלו שאלת המשך: `Which cities does it connect?`
3. ודאו שהסוכן משיב על סמך ההנחיות הבדיוניות ומבין את שאלת ההמשך באותה שיחה.

לסוכן אין נתוני טיסות בזמן אמת. התשובות שלו מדגימות את אופן הפעולה של סוכן הנחיות שמבוסס על הוראות; הן אינן מידע על נסיעות.

## התנסות בתצוגה המקדימה של סביבת ההרצה של Microsoft Copilot

סביבת ההרצה של Microsoft Copilot היא סביבת הרצה אופציונלית עבור **סוכן הנחיות חדש**, ולא סוג סוכן נפרד. כדי לנסות אותה בפורטל, צרו סוכן הנחיות נוסף ובחרו **Use the Microsoft Copilot harness** במהלך היצירה. בתצוגה המקדימה הנוכחית אי אפשר להעביר סוכן קיים לסביבת הרצה זו.

הפרויקט חייב להיות באזור נתמך ולכלול מודל שתומך בהסקה ובקריאה לכלים. התצוגה המקדימה מפעילה כברירת מחדל כלי סביבת עבודה מבודדת, בכפוף למדיניות השירות והארגון. בדקו עם נתונים בדיוניים, עיינו במגבלות התצוגה המקדימה ב-[מדריך סביבת ההרצה של Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), ואל תשתמשו בתצוגה המקדימה לעומסי עבודה של ייצור.

למסלול SDK, עיינו ב-[דוגמה להרצת סוכן הנחיות](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). היא יוצרת סוכן בעל שם ייחודי, מפעילה אותו דרך נקודת קצה של Responses המוגדרת לסוכן, ומסירה את השיחה ואת הסוכן.

## בחירת סוכן מתארח כשנדרש לכם קוד משלכם

סוכן מתארח הוא מסלול פריסה שונה: אתם מספקים את קוד היישום ואת המסגרת, ו-Foundry מפעיל את השירות שנוצר. הפריסה דורשת הרשאות פרויקט נוספות והגדרת שירות; הגדרה של סוכן הנחיות או `ResponsesHostServer` מקומי לבדם אינם פורסים קוד.

פעלו לפי [המדריך המהיר הנוכחי לסוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ולפי [דוגמת Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). התיעוד מפרט הרשאות פרויקט, דרישות מוקדמות למודל ולמעקב, פריסה, הפעלה וניקוי. להבדל בין סוכני מסגרת מקומיים לסוכנים שנפרסו, עיינו ב-[שיעור 16](../16-deploying-scalable-agents/README.md).

## ניקוי

מחקו רק את סוכן ההדגמה שיצרתם אם אינכם זקוקים לו עוד. השאירו את הפרויקט המשותף ואת פריסת המודל אם שיעורים אחרים או לומדים אחרים משתמשים בהם. דוגמת סביבת ההרצה של SDK מסירה אוטומטית את הגרסה ואת השיחה שיצרה.

## קריאה נוספת

- [יצירת סוכן הנחיות](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [סוכני הנחיות ב-Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [שימוש בסביבת ההרצה של Microsoft Copilot עם סוכני הנחיות (תצוגה מקדימה)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [פריסת סוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [בקרת גישה מבוססת תפקידים של Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->