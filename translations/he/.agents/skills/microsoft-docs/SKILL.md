---
name: microsoft-docs
---
# Microsoft Docs

מיומנות מחקר עבור מערכת האקולוגית של טכנולוגיות Microsoft. מכסה את learn.microsoft.com ואת התיעוד שנמצא מחוץ לו (VS Code, GitHub, Aspire, מאגרי Agent Framework).

---

## ברירת מחדל: Microsoft Learn MCP

השתמש בכלים האלה עבור **כל מה שנמצא ב-learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ועוד. זהו הכלי העיקרי לרוב המכריע של השאילתות על תיעוד Microsoft.

| כלי | מטרה |
|------|---------|
| `microsoft_docs_search` | חיפוש ב-learn.microsoft.com — מושגים, מדריכים, הדרכות והגדרות |
| `microsoft_code_sample_search` | איתור קטעי קוד עובדים ממסמכי Learn. העבר `language` (`python`, `csharp`, וכו׳.) לקבלת התוצאות הטובות ביותר |
| `microsoft_docs_fetch` | קבלת תוכן מלא של עמוד מכתובת URL מסוימת (כשהקטעים מתוצאות החיפוש אינם מספיקים) |

השתמש ב- `microsoft_docs_fetch` אחרי החיפוש כשנדרשים מדריכים מלאים, כל אפשרויות ההגדרה, או כשתוצאות החיפוש נקטעות.

---

## חריגים: מתי להשתמש בכלים אחרים

הקטגוריות הבאות נמצאות **מחוץ ל-** learn.microsoft.com. השתמש במקום זאת בכלי שצוין.

### Aspire — השתמש בשרת Aspire MCP (מועדף) או Context7

התיעוד של Aspire נמצא ב- **aspire.dev**, ולא ב-Learn. הכלי המתאים ביותר תלוי בגרסת Aspire CLI שלך:

**CLI 13.2+** (מומלץ) — שרת Aspire MCP כולל כלי חיפוש מובנים בתיעוד:

| כלי MCP | תיאור |
|----------|-------------|
| `list_docs` | מציג את כל התיעוד הזמין באתר aspire.dev |
| `search_docs` | חיפוש לקסיקלי משוקלל בתוכן של aspire.dev |
| `get_doc` | אחזור מסמך מסוים לפי slug |

אלה כלולים ב-Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). לעדכון: `aspire update --self --channel daily`.

**CLI 13.1** — שרת MCP מספק חיפוש אינטגרציות (`list_integrations`, `get_integration_docs`) אבל **לא** חיפוש בתיעוד. השתמש ב-Context7 כחלופה:

| מזהה ספרייה | שימוש עבור |
|---|---|
| `/microsoft/aspire.dev` | העיקרי — מדריכים, אינטגרציות, עיון ב-CLI ופריסה |
| `/microsoft/aspire` | קוד המקור של סביבת הריצה — פרטי API פנימיים ופרטי מימוש |
| `/communitytoolkit/aspire` | אינטגרציות קהילתיות — Go, Java, Node.js, Ollama |

### VS Code — השתמש ב-Context7

התיעוד של VS Code נמצא ב- **code.visualstudio.com**, ולא ב-Learn.

| מזהה ספרייה | שימוש עבור |
|---|---|
| `/websites/code_visualstudio` | תיעוד למשתמשים — הגדרות, תכונות, איתור באגים ופיתוח מרוחק |
| `/websites/code_visualstudio_api` | API של הרחבות — webviews, TreeViews, פקודות ונקודות הרחבה |

### GitHub — השתמש ב-Context7

התיעוד של GitHub נמצא ב- **docs.github.com** וגם ב- **cli.github.com**.

| מזהה ספרייה | שימוש עבור |
|---|---|
| `/websites/github_en` | Actions, API, מאגרים, אבטחה, ניהול ו-Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) פקודות ודגלים |

### Agent Framework — השתמש ב-Learn MCP וב-Context7

המדריכים של Agent Framework נמצאים ב-learn.microsoft.com (השתמש ב- `microsoft_docs_search`), אך ה- **מאגר GitHub** מכיל פרטים ברמת ה-API שלעיתים קרובות מקדימים את התיעוד שפורסם — במיוחד הפניה ל-DevUI REST API, אפשרויות CLI ואינטגרציה עם .NET.

| מזהה ספרייה | שימוש עבור |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | הדרכות — מדריכי DevUI, מעקב ותזמור זרימות עבודה |
| `/microsoft/agent-framework` | פרטי API — נקודות קצה של DevUI REST, דגלי CLI, אימות ו-.NET `AddDevUI`/`MapDevUI` |

**טיפ ל-DevUI:** חפש במקור של אתר Learn מדריכים לביצוע משימות, ואז במקור המאגר פרטים ספציפיים ברמת ה-API (סכמות של נקודות קצה, הגדרות proxy, אסימוני אימות).

---

## הגדרת Context7

לכל שאילתה ב-Context7, פתור תחילה את מזהה הספרייה (פעם אחת בכל הפעלה):

1. הפעל את `mcp_context7_resolve-library-id` עם שם הטכנולוגיה
2. הפעל את `mcp_context7_query-docs` עם מזהה הספרייה שהוחזר ועם שאילתה ממוקדת

---

## כתיבת שאילתות יעילות

היה ספציפי — ציין גרסה, כוונה ושפה:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

כלול הקשר:
- **גרסה** כשזה רלוונטי (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **כוונת המשימה** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **שפה** לתיעוד רב-לשוני (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->