---
name: jupyter-notebook
---
# מיומנות Jupyter Notebook

יצירת מחברות Jupyter נקיות וניתנות לשחזור לשני שימושים עיקריים:

- ניסויים וניתוח חקרני
- מדריכים והסברים המיועדים להוראה

העדיפו את התבניות המצורפות ואת סקריפט העזר, כדי לשמור על מבנה עקבי ולצמצם טעויות JSON.

## מתי להשתמש
- יצירת `.ipynb` מחברת מאפס.
- המרת הערות גולמיות או סקריפטים למחברת מובנית.
- ארגון מחדש של מחברת קיימת כדי לשפר את יכולת השחזור ואת נוחות הסריקה שלה.
- יצירת ניסויים או מדריכים שאנשים אחרים יקראו או יריצו מחדש.

## עץ החלטה
- אם הבקשה היא חקרנית, אנליטית או מונעת מהשערה, בחרו `experiment`.
- אם הבקשה היא הדרכתית, שלב אחר שלב או מותאמת לקהל מסוים, בחרו `tutorial`.
- בעת עריכת מחברת קיימת, התייחסו לכך כאל ארגון מחדש: שמרו על הכוונה ושפרו את המבנה.

## נתיב המיומנות (מגדירים פעם אחת)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

מיומנויות המותקנות עבור המשתמש נמצאות תחת `$CODEX_HOME/skills` (ברירת המחדל: `~/.codex/skills`).

## תהליך העבודה
1. הגדירו את הכוונה.
זהו את סוג המחברת: `experiment` או `tutorial`.
תעדו את המטרה, את קהל היעד ואת האופן שבו תיראה השלמה מוצלחת.

2. התחילו מתבנית.
השתמשו בסקריפט העזר כדי להימנע מכתיבה ידנית של JSON גולמי למחברת.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. מלאו את המחברת בשלבים קטנים שניתן להריץ.
מקדו כל תא קוד בשלב אחד.
הוסיפו תאי Markdown קצרים שמסבירים את המטרה ואת התוצאה הצפויה.
הימנעו מפלטים גדולים ורועשים כשסיכום קצר מספיק.

4. יישמו את התבנית המתאימה.
לניסויים, פעלו לפי `references/experiment-patterns.md`.
למדריכים, פעלו לפי `references/tutorial-patterns.md`.

5. ערכו בבטחה כשעובדים עם מחברות קיימות.
שמרו על מבנה המחברת; הימנעו מסידור מחדש של תאים, אלא אם הדבר משפר את הרצף מתחילתו ועד סופו.
העדיפו עריכות ממוקדות על פני שכתוב מלא.
אם עליכם לערוך JSON גולמי, עיינו ב- `references/notebook-structure.md` תחילה.

6. אמתו את התוצאה.
הריצו את המחברת מתחילתה ועד סופה, אם הסביבה מאפשרת זאת.
אם אי אפשר להריץ אותה, ציינו זאת במפורש והסבירו כיצד לאמת אותה באופן מקומי.
השתמשו ברשימת הבדיקה של הסבב האחרון ב- `references/quality-checklist.md`.

## תבניות וסקריפט עזר
- התבניות נמצאות ב- `assets/experiment-template.ipynb` וב- `assets/tutorial-template.ipynb`.
- סקריפט העזר טוען תבנית, מעדכן את תא הכותרת וכותב מחברת.

נתיב הסקריפט:
- `$JUPYTER_NOTEBOOK_CLI` (ברירת מחדל מותקנת: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## כללים לקובצי ביניים ולפלט
- השתמשו ב- `tmp/jupyter-notebook/` עבור קובצי ביניים; מחקו אותם בסיום.
- שמרו תוצרים סופיים תחת `output/jupyter-notebook/` כשעובדים במאגר הזה.
- השתמשו בשמות קבצים יציבים ותיאוריים (לדוגמה, `ablation-temperature.ipynb`).

## תלויות (התקינו רק כשנחוץ)
העדיפו את `uv` לניהול תלויות.

חבילות Python אופציונליות להרצת מחברות באופן מקומי:

```bash
uv pip install jupyterlab ipykernel
```

סקריפט השלד המצורף משתמש רק בספרייה הסטנדרטית של Python ואינו דורש תלויות נוספות.

## סביבה
אין משתני סביבה נדרשים.

## מפת הפניות
- `references/experiment-patterns.md`: מבנה ניסויים ועקרונות מנחים.
- `references/tutorial-patterns.md`: מבנה מדריכים וזרימת ההוראה.
- `references/notebook-structure.md`: מבנה JSON של מחברות וכללים לעריכה בטוחה.
- `references/quality-checklist.md`: רשימת בדיקה לאימות סופי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->