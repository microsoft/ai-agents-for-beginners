# Foundry IQ (Azure AI Search) מדריך הגדרה

מדריך זה מגדיר שירות ואינדקס של Azure AI Search עבור דוגמאות החיפוש הישיר בקורס. שם המוצר הנוכחי הוא **Foundry IQ (Azure AI Search)**. חיבור אינדקס ככלי מנוהל של סוכן Foundry הוא שילוב נפרד; ראו את [המדריך לכלי Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## דרישות מוקדמות

לפני שמתחילים, ודאו שיש ברשותכם את הפריטים הבאים:

- מינוי Azure. אם אין לכם מינוי Azure, תוכלו ליצור חשבון בחינם בכתובת [חשבון Azure בחינם](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## שלב 1: יצירת חשבון אחסון של Azure

1. פעלו לפי ההוראות [יצירת חשבון אחסון של Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)כדי ליצור חשבון אחסון חדש של Azure.
   **הערה**: ודאו שסוג חשבון האחסון הוא Standard General Purpose V2.

## שלב 2: יצירת Foundry IQ (Azure AI Search) כשירות

1. היכנסו אל [פורטל Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. בחלונית הניווט שבצד שמאל, לחצו על **יצירת משאב**.
3. בתיבת החיפוש, הקלידו "Azure AI Search" ובחרו באפשרות **Azure AI Search** מתוך רשימת התוצאות.
4. לחצו על הלחצן **יצירה** .
5. בכרטיסייה **יסודות** , ציינו את הפרטים הבאים:
   - **מינוי**: בחרו את מינוי Azure שלכם.
   - **קבוצת משאבים**: צרו קבוצת משאבים חדשה או בחרו קבוצת משאבים קיימת.
   - **שם המשאב**: הזינו שם ייחודי לשירות החיפוש שלכם.
   - **אזור**: בחרו את האזור הקרוב ביותר למשתמשים שלכם.
   - **רמת תמחור**: בחרו רמת תמחור המתאימה לדרישות שלכם. תוכלו להתחיל ברמה החינמית לצורכי בדיקה.
6. לחצו על **סקירה ויצירה**.
7. בדקו את ההגדרות ולחצו על **יצירה** כדי ליצור את שירות החיפוש.

## שלב 3: תחילת העבודה עם Foundry IQ (Azure AI Search)

1. לאחר השלמת הפריסה, עברו לשירות החיפוש שלכם בפורטל Azure.
2. בחלונית הסקירה הכללית של שירות החיפוש, העתיקו את כתובת ה-URL. היא אמורה להיראות כך `https://<service-name>.search.windows.net`.
3. **(מומלץ)** הפעילו גישה ללא מפתח באמצעות Microsoft Entra ID (RBAC) כפי שמוצג בשלב 4 להלן — אין צורך במפתח. הדוגמאות במדריך זה יוצרות/מעדכנות אינדקסים ומעלות מסמכים, פעולות הדורשות את התפקידים **Search Service Contributor** ו- **Search Index Data Contributor** או, לצורך אימות מבוסס-מפתח, את התפקיד (או, לצורך אימות מבוסס-מפתח, את **מפתח הניהול הראשי** — ולא את מפתח השאילתות). רק אם אינכם יכולים להשתמש ב-RBAC, פתחו את חלונית **הגדרות > מפתחות** והעתיקו את **מפתח הניהול הראשי**.
4. פעלו לפי השלבים שבדף [מדריך התחלה מהירה](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) כדי ליצור אינדקס, להעלות נתונים ולבצע חיפוש.

## שלב 4: שימוש בכלים של Azure AI Search

Azure AI Search משתלב עם מגוון כלים כדי לשפר את יכולות החיפוש שלכם. תוכלו להשתמש ב-Azure CLI, ב-SDK של Python, ב-SDK של .NET ובכלים נוספים לצורך הגדרות ופעולות מתקדמות.

### שימוש ב-Azure CLI

1. התקינו את Azure CLI לפי ההוראות שבכתובת [התקנת Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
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

    כאשר RBAC מופעל, דוגמאות ה-SDK של Python ושל .NET שלהלן מאמתות באמצעות `DefaultAzureCredential`, המשתמש בהפעלת `az login` שלכם במהלך פיתוח מקומי — אין צורך במפתח ניהול. ראו [התחברות ל-Azure AI Search באמצעות תפקידים](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(חלופה) אימות מבוסס-מפתח** — רק אם אינכם יכולים להשתמש ב-RBAC, שמרו גם את מפתח הניהול:

#### שמרו במשתני סביבה את נקודת הקצה ואת מפתח ה-API של מופע Azure AI Search.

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

### שימוש ב-SDK של Python

1. התקינו את ספריית הלקוח של Azure Cognitive Search ואת Azure Identity עבור Python:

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

### שימוש ב-SDK של .NET

1. באמצעות SDK של .NET 10, הריצו את הפקודה הבאה כדי ליצור אינדקס ולהעלות מסמכים:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    דוגמת .NET משתמשת ב- `DefaultAzureCredential`, שיכולה להשתמש בהתחברות שלכם ל-Azure CLI מתוך `az login` במהלך פיתוח מקומי.

2. ראו [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) עבור החבילות הנעולות לגרסאות ספציפיות, סכמת האינדקס, העלאת המסמכים ואימות אופציונלי מבוסס-מפתח.

למידע מפורט יותר, עיינו בתיעוד הבא:

- [יצירת Foundry IQ (Azure AI Search) כשירות](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [תחילת העבודה עם Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [כלי Foundry IQ (Azure AI Search) עבור סוכנים](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## סיכום

הגדרתם בהצלחה את Azure AI Search באמצעות פורטל Azure ושילבתם כלים. כעת תוכלו לבחון תכונות ויכולות מתקדמות יותר של Azure AI Search כדי לשפר את פתרונות החיפוש שלכם.

לקבלת עזרה נוספת, בקרו ב [Foundry IQ (Azure AI Search) תיעוד](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->