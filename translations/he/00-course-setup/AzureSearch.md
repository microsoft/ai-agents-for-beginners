# מדריך הגדרה של Foundry IQ (Azure AI Search)

מדריך זה מגדיר שירות Azure AI Search ואינדקס עבור דוגמאות החיפוש הישיר של הקורס. שם המוצר הנוכחי הוא **Foundry IQ (Azure AI Search)**. חיבור אינדקס ככלי מנוהל של Foundry agent הוא שילוב נפרד; עיינו ב[מדריך הכלי Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## דרישות מוקדמות

לפני שתתחילו, ודאו שברשותכם הפריטים הבאים:

- מנוי Azure. אם אין לכם מנוי Azure, תוכלו ליצור חשבון בחינם בכתובת [חשבון Azure בחינם](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## שלב 1: יצירת חשבון Azure Storage

1. פעלו לפי ההוראות שב[יצירת חשבון Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) כדי ליצור חשבון Azure Storage חדש.
   **הערה**: ודאו שסוג חשבון Storage הוא Standard General Purpose V2.

## שלב 2: יצירת שירות Foundry IQ (Azure AI Search)

1. היכנסו ל[פורטל Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. בחלונית הניווט שבצד שמאל, לחצו על **יצירת משאב**.
3. בתיבת החיפוש, הקלידו "Azure AI Search" ובחרו **Azure AI Search** מרשימת התוצאות.
4. לחצו על הלחצן **יצירה**.
5. בכרטיסייה **יסודות**, ספקו את המידע הבא:
   - **מנוי**: בחרו את מנוי Azure שלכם.
   - **קבוצת משאבים**: צרו קבוצת משאבים חדשה או בחרו קבוצה קיימת.
   - **שם המשאב**: הזינו שם ייחודי לשירות החיפוש שלכם.
   - **אזור**: בחרו את האזור הקרוב ביותר למשתמשים שלכם.
   - **רמת תמחור**: בחרו רמת תמחור שמתאימה לדרישות שלכם. תוכלו להתחיל עם הרמה החינמית לצורכי בדיקה.
6. לחצו על **סקירה ויצירה**.
7. בדקו את ההגדרות ולחצו על **יצירה** כדי ליצור את שירות החיפוש.

## שלב 3: תחילת העבודה עם Foundry IQ (Azure AI Search)

1. לאחר השלמת הפריסה, נווטו אל שירות החיפוש שלכם בפורטל Azure.
2. בחלונית הסקירה הכללית של שירות החיפוש, העתיקו את כתובת ה-URL. היא אמורה להיראות כך: `https://<service-name>.search.windows.net`.
3. **(מומלץ)** הפעילו גישה ללא מפתח באמצעות Microsoft Entra ID (RBAC), כפי שמוצג בשלב 4 להלן — אין צורך במפתח. הדוגמאות במדריך זה יוצרות/מעדכנות אינדקסים ומעלות מסמכים, פעולות הדורשות את התפקידים **Search Service Contributor** ו-**Search Index Data Contributor** (או, עבור אימות מבוסס מפתח, את **המפתח הראשי של מנהל המערכת** — לא את מפתח השאילתה). רק אם אינכם יכולים להשתמש ב-RBAC, פתחו את החלונית **הגדרות > מפתחות** והעתיקו את **המפתח הראשי של מנהל המערכת**.
4. פעלו לפי השלבים שבדף [מדריך ההתחלה המהירה](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) כדי ליצור אינדקס, להעלות נתונים ולבצע חיפוש.

## שלב 4: שימוש בכלי Azure AI Search

Azure AI Search משתלב עם כלים שונים כדי לשפר את יכולות החיפוש שלכם. תוכלו להשתמש ב-Azure CLI, ב-Python SDK, ב-.NET SDK ובכלים נוספים עבור תצורות ופעולות מתקדמות.

### שימוש ב-Azure CLI

1. התקינו את Azure CLI לפי ההוראות שב[התקנת Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. היכנסו ל-Azure CLI באמצעות הפקודה:

   ```bash
   az login
   ```
3. **(מומלץ) הפעילו גישה ללא מפתח באמצעות Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    כאשר RBAC מופעל, דוגמאות ה-Python וה-.NET שלהלן מבצעות אימות באמצעות `DefaultAzureCredential`, שמשתמש בהפעלה שלכם של `az login` במהלך פיתוח מקומי — אין צורך במפתח מנהל מערכת. ראו [התחברות ל-Azure AI Search באמצעות תפקידים](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(חלופה) אימות מבוסס מפתח** — רק אם אינכם יכולים להשתמש ב-RBAC, שמרו גם את מפתח מנהל המערכת:

#### שמירת נקודת הקצה ומפתח ה-API של מופע Azure AI Search במשתני סביבה.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### שימוש ב-Python SDK

1. התקינו את ספריית הלקוח Azure Cognitive Search ואת Azure Identity עבור Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. השתמשו בקוד Python הבא כדי ליצור אינדקס ולהעלות מסמכים:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### שימוש ב-.NET SDK

1. עם .NET 10 SDK, הריצו את הפקודה הבאה כדי ליצור אינדקס ולהעלות מסמכים:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    דוגמת .NET משתמשת ב-`DefaultAzureCredential`, שיכול להשתמש בפרטי הכניסה שלכם ל-Azure CLI מתוך `az login` במהלך פיתוח מקומי.

2. ראו את [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) עבור החבילות המקובעות, סכמת האינדקס, העלאת המסמכים ואימות אופציונלי מבוסס מפתח.

לקבלת מידע מפורט יותר, עיינו בתיעוד הבא:

- [יצירת שירות Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [תחילת העבודה עם Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [כלי Foundry IQ (Azure AI Search) לסוכנים](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## סיכום

הגדרתם בהצלחה את Azure AI Search באמצעות פורטל Azure וכלים משולבים. כעת תוכלו לבחון תכונות ויכולות מתקדמות יותר של Azure AI Search כדי לשפר את פתרונות החיפוש שלכם.

לקבלת עזרה נוספת, בקרו ב[תיעוד של Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->