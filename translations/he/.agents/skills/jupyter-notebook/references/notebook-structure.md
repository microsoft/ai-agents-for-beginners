# מבנה המחברת

מחברות Jupyter הן מסמכי JSON במבנה הכללי הבא:

- `nbformat` ו־ `nbformat_minor`
- `metadata`
- `cells` (רשימה של תאי Markdown ותאי קוד)

בעת עריכה של `.ipynb` קבצים באופן תוכנתי:

- יש לשמר את `nbformat` ו־ `nbformat_minor` מהתבנית.
- יש לשמור את `cells` כרשימה מסודרת; אין לשנות את הסדר אלא אם כן הדבר מכוון.
- בתאי קוד, יש להגדיר את `execution_count` ל־ `null` כאשר הוא אינו ידוע.
- בתאי קוד, יש להגדיר את `outputs` לרשימה ריקה בעת יצירת שלד.
- בתאי Markdown, יש לשמור על `cell_type="markdown"` ו־ `metadata={}`.

מומלץ ליצור שלד באמצעות התבניות המצורפות או `new_notebook.py` (לדוגמה, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) במקום לכתוב ידנית JSON גולמי של מחברת.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->