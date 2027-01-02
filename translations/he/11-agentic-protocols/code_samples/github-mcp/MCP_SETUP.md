# מדריך לשילוב שרת MCP

## דרישות מקדימות
- Node.js מותקן (גרסה 14 ומעלה)
- מנהל החבילות npm
- סביבת Python עם התלויות הנדרשות

## שלבי ההתקנה

1. **התקנת חבילת שרת MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **הפעלת שרת MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   השרת אמור להתחיל לפעול ולהציג כתובת URL להתחברות.

3. **אימות החיבור**
   - חפשו את סמל התקע (🔌) בממשק Chainlit שלכם
   - מספר (1) אמור להופיע לצד סמל התקע, כדי לציין שהחיבור הצליח
   - במסוף אמורה להופיע ההודעה: "GitHub plugin setup completed successfully" (ולצדה שורות מצב נוספות)

## פתרון בעיות

### בעיות נפוצות

1. **התנגשות ביציאות**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   פתרון: שנו את היציאה באמצעות:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **בעיות אימות**
   - ודאו שפרטי הכניסה ל-GitHub מוגדרים כראוי
   - בדקו שקובץ .env מכיל את האסימונים הנדרשים
   - ודאו שיש גישה ל-GitHub API

3. **החיבור נכשל**
   - ודאו שהשרת פועל ביציאה הצפויה
   - בדקו את הגדרות חומת האש
   - ודאו שבסביבת Python מותקנות החבילות הנדרשות

## אימות החיבור

שרת MCP שלכם מחובר כראוי כאשר:
1. במסוף מופיעה ההודעה "GitHub plugin setup completed successfully"
2. ביומני החיבור מופיע "✓ MCP Connection Status: Active"
3. פקודות GitHub פועלות בממשק הצ'אט

## משתני סביבה

נדרש בקובץ .env שלכם:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## בדיקת החיבור

שלחו את הודעת הבדיקה הזו בצ'אט:
```
Show me the repositories for username: [GitHub Username]
```
תגובה מוצלחת תציג מידע על המאגר.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->