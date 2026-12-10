# Foundry IQ (Azure AI Search) คู่มือการตั้งค่า

คู่มือนี้กำหนดค่าบริการและดัชนี Azure AI Search สำหรับตัวอย่างการค้นหาโดยตรงของหลักสูตร ชื่อผลิตภัณฑ์ปัจจุบันคือ **Foundry IQ (Azure AI Search)**. การเชื่อมต่อดัชนีเป็นเครื่องมือของเอเจนต์ Foundry ที่มีการจัดการเป็นการผสานรวมแยกต่างหาก โปรดดู [คู่มือเครื่องมือ Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## ข้อกำหนดเบื้องต้น

ก่อนเริ่มต้น โปรดตรวจสอบว่าคุณมีสิ่งต่อไปนี้:

- การสมัครใช้งาน Azure หากคุณยังไม่มีการสมัครใช้งาน Azure คุณสามารถสร้างบัญชีฟรีได้ที่ [บัญชี Azure ฟรี](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## ขั้นตอนที่ 1: สร้างบัญชี Azure Storage

1. ทำตามคำแนะนำนี้ [สร้างบัญชี Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)เพื่อสร้างบัญชี Azure Storage ใหม่
   **หมายเหตุ**: ตรวจสอบให้แน่ใจว่าชนิดของบัญชี Storage เป็น Standard General Purpose V2

## ขั้นตอนที่ 2: สร้างบริการ (Azure AI Search) ของ Foundry IQ

1. ลงชื่อเข้าใช้ [พอร์ทัล Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ในบานหน้าต่างนำทางด้านซ้าย คลิก **สร้างทรัพยากร**.
3. ในช่องค้นหา พิมพ์ "Azure AI Search" แล้วเลือก **Azure AI Search** จากรายการผลลัพธ์
4. คลิกปุ่ม **สร้าง** .
5. ในแท็บ **พื้นฐาน** ระบุข้อมูลต่อไปนี้:
   - **การสมัครใช้งาน**: เลือกการสมัครใช้งาน Azure ของคุณ
   - **กลุ่มทรัพยากร**: สร้างกลุ่มทรัพยากรใหม่หรือเลือกกลุ่มที่มีอยู่
   - **ชื่อทรัพยากร**: ป้อนชื่อที่ไม่ซ้ำกันสำหรับบริการค้นหาของคุณ
   - **ภูมิภาค**: เลือกภูมิภาคที่ใกล้กับผู้ใช้ของคุณมากที่สุด
   - **ระดับราคา**: เลือกระดับราคาที่เหมาะกับความต้องการของคุณ คุณสามารถเริ่มต้นด้วยระดับฟรีเพื่อทดสอบได้
6. คลิก **ตรวจสอบ + สร้าง**.
7. ตรวจสอบการตั้งค่า แล้วคลิก **สร้าง** เพื่อสร้างบริการค้นหา

## ขั้นตอนที่ 3: เริ่มต้นใช้งาน (Azure AI Search ของ Foundry IQ)

1. เมื่อการปรับใช้เสร็จสมบูรณ์ ให้ไปที่บริการค้นหาของคุณในพอร์ทัล Azure
2. ในบานหน้าต่างภาพรวมของบริการค้นหา ให้คัดลอก URL ซึ่งควรมีลักษณะดังนี้ `https://<service-name>.search.windows.net`.
3. **(แนะนำ)** เปิดใช้การเข้าถึงโดยไม่ใช้คีย์ด้วย Microsoft Entra ID (RBAC) ตามที่แสดงในขั้นตอนที่ 4 ด้านล่าง โดยไม่ต้องใช้คีย์ ตัวอย่างในคู่มือนี้สร้าง/และอัปเดตดัชนี รวมถึงอัปโหลดเอกสาร ซึ่งต้องใช้บทบาท **Search Service Contributor** และ **Search Index Data Contributor** หรือหากใช้การรับรองความถูกต้องด้วยคีย์ ให้ใช้บทบาท (หรือใช้ **คีย์ผู้ดูแลระบบหลัก** — ไม่ใช่คีย์การสืบค้น)เฉพาะกรณีที่คุณใช้ RBAC ไม่ได้ ให้เปิดบานหน้าต่าง **การตั้งค่า > คีย์** แล้วคัดลอก **คีย์ผู้ดูแลระบบหลัก**.
4. ทำตามขั้นตอนในหน้า [คู่มือเริ่มต้นใช้งานด่วน](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) เพื่อสร้างดัชนี อัปโหลดข้อมูล และดำเนินการค้นหา

## ขั้นตอนที่ 4: ใช้เครื่องมือ Azure AI Search

Azure AI Search ทำงานร่วมกับเครื่องมือต่าง ๆ เพื่อเพิ่มขีดความสามารถในการค้นหาของคุณ คุณสามารถใช้ Azure CLI, Python SDK, .NET SDK และเครื่องมืออื่น ๆ เพื่อกำหนดค่าและดำเนินการขั้นสูงได้

### การใช้ Azure CLI

1. ติดตั้ง Azure CLI โดยทำตามคำแนะนำที่ [ติดตั้ง Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. ลงชื่อเข้าใช้ Azure CLI ด้วยคำสั่ง:

   ```bash
   az login
   ```
3. **(แนะนำ) เปิดใช้การเข้าถึงโดยไม่ใช้คีย์ด้วย Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    เมื่อเปิดใช้ RBAC แล้ว ตัวอย่าง Python และ .NET ด้านล่างจะใช้การรับรองความถูกต้องด้วย `DefaultAzureCredential`ซึ่งใช้ `az login` เซสชันของคุณระหว่างการพัฒนาในเครื่อง โดยไม่ต้องใช้คีย์ผู้ดูแลระบบ ดู [เชื่อมต่อกับ Azure AI Search โดยใช้บทบาท](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(ทางเลือกสำรอง) การรับรองความถูกต้องด้วยคีย์** — ใช้เฉพาะกรณีที่คุณใช้ RBAC ไม่ได้ โดยจัดเก็บคีย์ผู้ดูแลระบบไว้ด้วย:

#### จัดเก็บทั้งปลายทางและคีย์ API ของอินสแตนซ์ Azure AI Search เป็นตัวแปรสภาพแวดล้อม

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

### การใช้ Python SDK

1. ติดตั้งไลบรารีไคลเอ็นต์ Azure Cognitive Search และ Azure Identity สำหรับ Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ใช้โค้ด Python ต่อไปนี้เพื่อสร้างดัชนีและอัปโหลดเอกสาร:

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

### การใช้ .NET SDK

1. ใช้ .NET 10 SDK แล้วเรียกใช้คำสั่งต่อไปนี้เพื่อสร้างดัชนีและอัปโหลดเอกสาร:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    ตัวอย่าง .NET ใช้ `DefaultAzureCredential`ซึ่งสามารถใช้การลงชื่อเข้าใช้ Azure CLI ของคุณจาก `az login` ระหว่างการพัฒนาในเครื่อง

2. ดู [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) สำหรับแพ็กเกจที่ระบุเวอร์ชันไว้ สคีมาดัชนี การอัปโหลดเอกสาร และการรับรองความถูกต้องด้วยคีย์ (ซึ่งเป็นทางเลือก)

ดูข้อมูลโดยละเอียดเพิ่มเติมได้จากเอกสารต่อไปนี้:

- [สร้างบริการ (Azure AI Search) ของ Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [เริ่มต้นใช้งาน Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [เครื่องมือ (Azure AI Search) ของ Foundry IQ สำหรับเอเจนต์](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## สรุป

คุณตั้งค่า Azure AI Search โดยใช้พอร์ทัล Azure และผสานรวมเครื่องมือต่าง ๆ เรียบร้อยแล้ว ตอนนี้คุณสามารถสำรวจฟีเจอร์และความสามารถขั้นสูงเพิ่มเติมของ Azure AI Search เพื่อยกระดับโซลูชันการค้นหาของคุณได้

หากต้องการความช่วยเหลือเพิ่มเติม โปรดไปที่ [Foundry IQ (Azure AI Search) เอกสารประกอบ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->