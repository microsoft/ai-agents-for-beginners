# การตั้งค่าคอร์ส

## บทนำ

บทเรียนนี้จะอธิบายวิธีเรียกใช้ตัวอย่างโค้ดในคอร์สนี้

## เข้าร่วมกับผู้เรียนคนอื่นและรับความช่วยเหลือ

ก่อนเริ่มโคลน repo ของคุณ ให้เข้าร่วม [ช่อง Discord ของ AI Agents For Beginners](https://aka.ms/ai-agents/discord) เพื่อขอความช่วยเหลือในการตั้งค่า สอบถามเกี่ยวกับคอร์ส หรือพูดคุยกับผู้เรียนคนอื่น

## โคลนหรือ fork repo นี้

เริ่มต้นด้วยการโคลนหรือ fork GitHub Repository เพื่อสร้างสำเนาเนื้อหาคอร์สของคุณเองสำหรับเรียกใช้ ทดสอบ และปรับแต่งโค้ด!

คุณสามารถทำได้โดยคลิกลิงก์เพื่อ <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork repo</a>

ตอนนี้คุณควรมีสำเนาคอร์สที่ fork แล้วของตัวเองตามลิงก์ต่อไปนี้:

![Repo ที่ fork แล้ว](../../../translated_images/th/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (แนะนำสำหรับเวิร์กช็อป / Codespaces)

  >repo ฉบับเต็มอาจมีขนาดใหญ่ (~3 GB) เมื่อดาวน์โหลดประวัติและไฟล์ทั้งหมด หากคุณเข้าร่วมเฉพาะเวิร์กช็อปหรือต้องการเพียงไม่กี่โฟลเดอร์บทเรียน การทำ shallow clone (หรือ sparse clone) จะดาวน์โหลดข้อมูลน้อยกว่ามาก

#### Shallow clone อย่างรวดเร็ว — ประวัติน้อยที่สุด แต่มีไฟล์ทั้งหมด

แทนที่ `<your-username>` ในคำสั่งด้านล่างด้วย URL ของ fork ของคุณ (หรือ URL ต้นทางหากต้องการ).

หากต้องการโคลนเฉพาะประวัติ commit ล่าสุด (ดาวน์โหลดขนาดเล็ก):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

หากต้องการโคลน branch ที่ระบุ:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### การโคลนบางส่วน (sparse) — ดาวน์โหลด blob น้อยที่สุดและเฉพาะโฟลเดอร์ที่เลือก

วิธีนี้ใช้ partial clone และ sparse-checkout (ต้องใช้ Git 2.25+ และแนะนำให้ใช้ Git เวอร์ชันใหม่ที่รองรับ partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

เข้าไปยังโฟลเดอร์ repo:

```bash
cd ai-agents-for-beginners
```

จากนั้นระบุโฟลเดอร์ที่ต้องการ (ตัวอย่างด้านล่างแสดงสองโฟลเดอร์):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

หลังจากโคลนและตรวจสอบไฟล์แล้ว หากคุณต้องการเฉพาะไฟล์และต้องการเพิ่มพื้นที่ว่าง (ไม่มีประวัติ git)ให้ลบ metadata ของ repository (💀ไม่สามารถย้อนกลับได้ — คุณจะสูญเสียฟังก์ชันทั้งหมดของ Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### การใช้ GitHub Codespaces (แนะนำเพื่อหลีกเลี่ยงการดาวน์โหลดข้อมูลขนาดใหญ่ลงเครื่อง)

- สร้าง Codespace ใหม่สำหรับ repo นี้ผ่าน [GitHub UI](https://github.com/codespaces).  

- ในเทอร์มินัลของ codespace ที่สร้างใหม่ ให้เรียกใช้คำสั่ง shallow/sparse clone ข้างต้นคำสั่งใดคำสั่งหนึ่ง เพื่อนำเฉพาะโฟลเดอร์บทเรียนที่ต้องการเข้าสู่ workspace ของ Codespace
- ไม่บังคับ: หลังจากโคลนใน Codespaces ให้ลบ .git เพื่อคืนพื้นที่เพิ่มเติม (ดูคำสั่งลบด้านบน).
- หมายเหตุ: หากคุณต้องการเปิด repo โดยตรงใน Codespaces (โดยไม่โคลนเพิ่ม)โปรดทราบว่า Codespaces จะสร้างสภาพแวดล้อม devcontainer และอาจจัดสรรทรัพยากรมากกว่าที่คุณต้องการ

#### เคล็ดลับ

- แทนที่ URL สำหรับโคลนด้วย fork ของคุณเสมอ หากต้องการแก้ไข/commit
- หากภายหลังต้องการประวัติหรือไฟล์เพิ่มเติม คุณสามารถ fetch หรือปรับ sparse-checkout ให้รวมโฟลเดอร์เพิ่มเติมได้

## การเรียกใช้โค้ด

คอร์สนี้มี Jupyter Notebook หลายชุดให้คุณเรียกใช้เพื่อฝึกสร้าง AI Agent ด้วยตนเอง

Notebook ของ Foundry ใช้ **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ส่งคำขอไปยัง **Responses API ในโปรเจกต์ Foundry ของคุณ**. Agent และเครื่องมือ Python ของมันทำงานใน kernel ส่วนการเรียก `as_agent()` จะไม่เผยแพร่ hosted agent

คำแนะนำด้านล่างใช้กับ notebook `*-python-agent-framework.ipynb` ตัวอย่าง Python อื่น ๆ รวมถึง notebook แยกสำหรับ Azure OpenAI และโมเดลในเครื่อง มีข้อกำหนดเบื้องต้นของตนเอง

## ข้อกำหนด

- Python 3.12+
  - **หมายเหตุ**: หากยังไม่ได้ติดตั้ง Python3.12 ให้ติดตั้งก่อน จากนั้นสร้าง venv ด้วย python3.12 เพื่อให้ติดตั้งแพ็กเกจเวอร์ชันที่ถูกต้องจากไฟล์ requirements.txt
  
    >ตัวอย่าง

    สร้างไดเรกทอรี Python venv:

    ```bash
    python -m venv venv
    ```

    จากนั้นเปิดใช้งานสภาพแวดล้อม venv สำหรับ:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: สำหรับโค้ดตัวอย่างที่ใช้ .NET ให้ติดตั้ง [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) หรือใหม่กว่า จากนั้นตรวจสอบเวอร์ชัน .NET SDK ที่ติดตั้ง:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — จำเป็นสำหรับการยืนยันตัวตน ติดตั้งได้จาก [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — สำหรับเข้าถึง Microsoft Foundry และ Microsoft Foundry Agent Service
- **Microsoft Foundry Project** — โปรเจกต์ที่มีโมเดลซึ่ง deploy แล้ว (เช่น `gpt-5-mini`)ดู [ขั้นตอนที่ 1](#step-1-create-a-microsoft-foundry-project) ด้านล่าง

เราได้เตรียมไฟล์ `requirements.txt` ไว้ใน root ของ repository นี้ โดยมีแพ็กเกจ Python ทั้งหมดที่จำเป็นสำหรับเรียกใช้โค้ดตัวอย่าง

คุณสามารถติดตั้งได้โดยเรียกใช้คำสั่งต่อไปนี้ในเทอร์มินัลที่ root ของ repository:

```bash
pip install -r requirements.txt
```

เราแนะนำให้สร้าง Python virtual environment เพื่อหลีกเลี่ยงข้อขัดแย้งและปัญหาต่าง ๆ

## ตั้งค่า VSCode

ตรวจสอบว่าคุณใช้ Python เวอร์ชันที่ถูกต้องใน VSCode

![ภาพ](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## ตั้งค่า Microsoft Foundry และ Microsoft Foundry Agent Service

### ขั้นตอนที่ 1: สร้าง Microsoft Foundry Project

คุณต้องมี **โปรเจกต์** Microsoft Foundry ที่มีโมเดลซึ่ง deploy แล้วเพื่อเรียกใช้ notebook หากคุณมีสิทธิ์เข้าถึงอยู่แล้ว ให้ข้ามไปขั้นตอนที่ 2 มิฉะนั้นให้สร้างโปรเจกต์ใน Microsoft Foundry เวอร์ชันปัจจุบัน โดยไม่จำเป็นต้องมี hub

1. ไปที่ [ai.azure.com](https://ai.azure.com) และลงชื่อเข้าใช้ด้วยบัญชี Azure ของคุณ
2. เลือก **Create project** และทำตามคำแนะนำเพื่อสร้างโปรเจกต์
3. ในโปรเจกต์ ไปที่ **Build** → **Models**, เลือกโมเดลที่รองรับและ deploy

### ขั้นตอนที่ 2: ดึง endpoint ของโปรเจกต์และชื่อ deployment ของโมเดล

จากโปรเจกต์ของคุณในพอร์ทัล Microsoft Foundry:

- **Project Endpoint** — ไปที่หน้า **Overview** และคัดลอก URL ของ endpoint

![Project Connection String](../../../translated_images/th/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — ไปที่ **Build** → **Models**, เลือกโมเดลที่ deploy แล้วและจดชื่อ deployment

### ขั้นตอนที่ 3: ลงชื่อเข้าใช้ Azure ด้วย `az login`

เรียกใช้ `az login` ในเทอร์มินัล **บนเครื่องหรือใน Codespace ที่เรียกใช้ Jupyter kernel ของคุณ**. เลือก subscription ที่มีโปรเจกต์จากขั้นตอนที่ 1

#### บัญชี Microsoft ส่วนบุคคล

บัญชี Microsoft ส่วนบุคคล (เช่น `@hotmail.com` หรือ `@outlook.com`) ที่มี Azure subscription แบบฟรีหรือแบบจ่ายตามการใช้งานสามารถใช้ notebook เหล่านี้ได้ คุณ **ไม่** จำเป็นต้องมีบัญชีที่ทำงานหรือโรงเรียน หรือ tenant ใหม่ subscription ของคุณเชื่อมโยงกับ Microsoft Entra tenant อยู่แล้ว ซึ่งมักเรียกว่า **Default Directory**. คุณยังต้องมี deployment ของโมเดลและโควตาที่พร้อมใช้งาน โดยการเรียกใช้โมเดลอาจมีค่าใช้จ่าย

ใน Azure portal ให้สลับไปยังไดเรกทอรีที่มี subscription ของคุณและคัดลอก **Microsoft Entra ID → Overview → Tenant ID**. หาก CLI เลือก subscription ที่ถูกต้องอยู่แล้ว `az account show --query tenantId -o tsv` จะให้ ID เดียวกัน แทนที่ข้อความตัวแทนด้านล่าง (รวมถึงวงเล็บมุม):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ทำไมจึงใช้ `az login`?** Notebook เหล่านี้ใช้ `AzureCliCredential` จึงใช้ identity ของ CLI ที่คุณเลือก แทนบัญชีอื่นที่ editor แคชไว้ โดยไม่ต้องใช้ API key ของโมเดล ตามปกติคุณ **ไม่** ต้องส่ง `--scope`เพราะ SDK จะขอ token สำหรับบริการ หาก CLI ขอให้คุณลงชื่อเข้าใช้อีกครั้งสำหรับ Foundry audience อย่างชัดเจน ให้ใช้ `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`โดยคง prefix `https://` ไว้

#### ให้สิทธิ์ผู้เรียนเข้าถึงโปรเจกต์

หากต้องการเรียกใช้ notebook เหล่านี้กับ deployment ที่มีอยู่ ให้ใช้บทบาท **Foundry User** (เดิมชื่อ **Azure AI User**) บน **โปรเจกต์ Foundry**, หรือสิทธิ์ data-plane ที่เทียบเท่าซึ่งสืบทอดมาจาก resource แม่ บทบาทนี้รองรับการทำ inference ในโปรเจกต์และการสร้าง agent สิทธิ์ในการดูหรือจัดการ Azure resource เพียงอย่างเดียวไม่ได้ให้สิทธิ์เข้าถึง data-plane ส่วนการสร้างโปรเจกต์และ deploy โมเดลในขั้นตอนที่ 1 เป็นงานด้านการดูแลระบบที่แยกต่างหาก

ในส่วน **Access control (IAM)**, ของโปรเจกต์ ให้ตรวจสอบสิทธิ์ของผู้เรียนก่อนเพิ่มบทบาท หากจำเป็น ให้ขอให้ผู้ที่มีสิทธิ์กำหนดบทบาทใน scope นั้น (ตัวอย่างเช่น **Owner** ใน scope นั้น) เรียกใช้คำสั่งต่อไปนี้ โดยใช้ **user object ID ของผู้เรียนใน tenant ของโปรเจกต์**, ไม่ใช่อีเมล tenant ID หรือ subscription ID ของผู้เรียน ผู้เรียนสามารถรับ ID นี้ได้หลังลงชื่อเข้าใช้ด้วย `az ad signed-in-user show --query id -o tsv`คัดลอก **resource ID** (ที่ลงท้ายด้วย `/accounts/<account>/projects/<project>`) แบบเต็มของโปรเจกต์จาก properties ใน Azure portal โดยค่า ID นี้ **ไม่ใช่** HTTPS endpoint

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

นี่คือ role ID แบบคงที่ที่แนะนำใน [Microsoft Learn: การควบคุมการเข้าถึงตามบทบาทสำหรับ Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)โปรดรอสักครู่เพื่อให้การกำหนดบทบาทใหม่มีผล

### ขั้นตอนที่ 4: สร้างไฟล์ `.env` ของคุณ

คัดลอกไฟล์ตัวอย่าง:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

เปิด `.env` และกรอกสองค่าต่อไปนี้:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| ตัวแปร | ตำแหน่งที่ค้นหา |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | พอร์ทัล Foundry → โปรเจกต์ของคุณ → หน้า **Overview** ของโปรเจกต์ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | พอร์ทัล Foundry → **Build** → **Models** → ชื่อ deployment ของโมเดลที่คุณ deploy |
| `AZURE_TENANT_ID` (ไม่บังคับ) | ตั้งค่าเป็น tenant ID จากขั้นตอนที่ 3 เพื่อกำหนดให้คำขอ token ใช้ไดเรกทอรีของโปรเจกต์ หรือไม่ต้องตั้งค่าเพื่อใช้ไดเรกทอรีที่ใช้งานอยู่ใน CLI |

เท่านี้ก็เพียงพอสำหรับบทเรียนส่วนใหญ่! Notebook จะยืนยันตัวตนโดยอัตโนมัติผ่านเซสชัน `az login` ของคุณ

### ขั้นตอนที่ 5: ติดตั้ง Python dependencies

```bash
pip install -r requirements.txt
```

เรียกใช้คำสั่งนี้ใน virtual environment ที่สร้างไว้ก่อนหน้านี้ แล้วเลือก environment นั้นเป็น Jupyter kernel ของ notebook

### ตรวจสอบการตั้งค่า

- [ ] เรียกใช้ `az account show` ใน environment ของ kernel ตรวจสอบ `tenantId` และ subscription `id` เทียบกับไดเรกทอรีและ subscription ที่แสดงสำหรับโปรเจกต์ Foundry ใน Azure portal
- [ ] เรียกใช้ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`หากมี timestamp แสดงว่า Entra ได้ออก Foundry token แล้ว โดย query นี้จะไม่แสดงตัว token เอง การตรวจสอบนี้ **ไม่ได้** ทดสอบสิทธิ์ของโปรเจกต์
- [ ] เปิด Foundry resource และโปรเจกต์ของ subscription นั้น เปรียบเทียบ **Overview → Project endpoint** กับ `AZURE_AI_PROJECT_ENDPOINT` ใน `.env`ของคุณ รวมถึง hostname ของบัญชีและ `/api/projects/<project-name>`ตรวจสอบชื่อ deployment ในโปรเจกต์เดียวกันด้วย URL เพียงอย่างเดียวไม่สามารถระบุ subscription หรือ tenant ได้
- [ ] หลังจาก `az login`, `az account set` หรือแก้ไข `.env` ให้รีสตาร์ต Jupyter kernel แล้วเรียกใช้ notebook ตั้งแต่เซลล์แรก การตรวจสอบเบื้องต้นจะตรวจสอบการกำหนดค่าและการรับ token ส่วนการเรียกใช้ agent ครั้งแรกจะตรวจสอบการเข้าถึงบริการ อย่าแชร์ token หรือข้อมูลบัญชีที่ไม่ได้ปกปิดเมื่อขอความช่วยเหลือ

## การตั้งค่าเพิ่มเติม: Foundry IQ (Azure AI Search; บทเรียนที่ 5 และ 16)

บทเรียนที่ 5 และ 16 ใช้ **ฐานความรู้ในหน่วยความจำ** โดยค่าเริ่มต้น บทเรียนที่ 5 จะไม่ติดต่อบริการ Search เลย ส่วนบทเรียนที่ 16 จะเปลี่ยนไปใช้ index ที่มีอยู่ก็ต่อเมื่อกำหนด **ทั้ง** `AZURE_SEARCH_SERVICE_ENDPOINT` และ `AZURE_SEARCH_API_KEY` แล้วเท่านั้น โดยจะ query index เพียงอย่างเดียว ดังนั้นให้ใช้ **query key**, ไม่ใช่ admin key ดูฟิลด์ของ index ได้ใน [ข้อกำหนดเบื้องต้นของบทเรียนที่ 16](../16-deploying-scalable-agents/README.md#prerequisites) ที่ระบุไว้

ขั้นตอน RBAC ด้านล่างใช้กับคู่มือสร้าง index แยกต่างหากและโค้ดของคุณเอง ให้ข้ามขั้นตอนเหล่านี้สำหรับ notebook ของบทเรียน เพราะไม่ได้เปิดใช้งาน Search แบบไม่ใช้ key ในบทเรียนที่ 16

1. **เปิดใช้งานการเข้าถึงตามบทบาท** บนบริการ search ของคุณ:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **กำหนดบทบาทที่จำเป็นให้ตัวคุณเอง** (สร้าง/โหลด index และ query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **เพิ่ม endpoint** ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ตำแหน่งที่ค้นหา |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → resource **Azure AI Search** ของคุณ → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | สำหรับการเชื่อมต่อเพิ่มเติมในบทเรียนที่ 16: Azure portal → บริการ search ของคุณ → **Settings** → **Keys** → **Manage query keys** |

> **เหตุใดจึงไม่ใช้ key?** Admin key ให้สิทธิ์เขียนเต็มรูปแบบบนบริการ search และอาจรั่วไหลผ่านไฟล์ `.env` ได้ เมื่อใช้ RBAC จะใช้ identity `az login` ของคุณแทน ซึ่งเป็นรูปแบบ Entra ID แบบไม่ใช้ key เช่นเดียวกับที่ notebook ของคอร์สใช้ (ผ่าน `AzureCliCredential` / `DefaultAzureCredential`)ดู [เชื่อมต่อกับ Azure AI Search โดยใช้บทบาท](https://learn.microsoft.com/azure/search/search-security-rbac).

ดู [คู่มือการตั้งค่า Azure AI Search](./AzureSearch.md) สำหรับตัวอย่างการสร้าง index ฉบับสมบูรณ์ใน Python และ .NET

## การตั้งค่าเพิ่มเติมสำหรับ notebook ที่เรียกใช้ Azure OpenAI โดยตรง

เวอร์ชัน Azure OpenAI ในบทเรียนที่ 2 และโน้ตบุ๊ก system-message ในบทเรียนที่ 6 เรียกใช้ **Azure OpenAI** โดยตรง แทนการเรียกใช้ผ่านโปรเจกต์ Foundry ตั้งค่าตัวแปรต่อไปนี้เฉพาะสำหรับตัวอย่างที่ใช้ตัวแปรเหล่านี้เท่านั้น ตัวแปรเหล่านี้ไม่จำเป็นสำหรับ `*-python-agent-framework.ipynb`

| ตัวแปร | ดูได้จากที่ใด |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → ทรัพยากร **Azure OpenAI** ของคุณ → **Keys and Endpoint** → Endpoint (เช่น `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | ชื่อของโมเดลที่คุณปรับใช้ (เช่น `gpt-5-mini`) ซึ่งรองรับ Responses API |
| `AZURE_OPENAI_API_KEY` | ไม่บังคับ — ใช้เฉพาะเมื่อคุณใช้การตรวจสอบสิทธิ์ด้วยคีย์แทน `az login` / Entra ID |

> Responses API ใช้ endpoint `/openai/v1/` ที่เสถียร จึงไม่จำเป็นต้องใช้ `api-version` ลงชื่อเข้าใช้ด้วย `az login` เพื่อใช้การตรวจสอบสิทธิ์ Entra ID แบบไม่ใช้คีย์

## ผู้ให้บริการทางเลือก: MiniMax (เข้ากันได้กับ OpenAI)

[MiniMax](https://platform.minimaxi.com/) มีโมเดลที่รองรับบริบทขนาดใหญ่ (สูงสุด 204K โทเค็น) ผ่าน API ที่เข้ากันได้กับ OpenAI เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับ endpoint ที่เข้ากันได้กับ OpenAI ทุกรายการ คุณจึงใช้ MiniMax เป็นทางเลือกทดแทนได้ทันทีสำหรับบทเรียนที่ใช้ `OpenAIChatClient`

เพิ่มตัวแปรเหล่านี้ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ดูได้จากที่ใด |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ใช้ `https://api.minimax.io/v1` (ค่าเริ่มต้น) |
| `MINIMAX_MODEL_ID` | ชื่อโมเดลที่จะใช้ (เช่น `MiniMax-M3`) |

**ตัวอย่างโมเดล**: `MiniMax-M3` (แนะนำ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ตอบสนองเร็วกว่า) ชื่อและความพร้อมใช้งานของโมเดลอาจเปลี่ยนแปลงไปตามเวลา และการเข้าถึงโมเดลบางรายการอาจขึ้นอยู่กับบัญชีของคุณ

ตัวอย่างโค้ดที่ใช้ `OpenAIChatClient` (เช่น เวิร์กโฟลว์จองโรงแรมในบทเรียนที่ 14) จะตรวจหาและใช้การกำหนดค่า MiniMax ของคุณโดยอัตโนมัติเมื่อกำหนดค่า `MINIMAX_API_KEY`

## ผู้ให้บริการทางเลือก: Novita AI (เข้ากันได้กับ OpenAI)

[Novita AI](https://novita.ai/llm-api) มี API ที่เข้ากันได้กับ OpenAI สำหรับ LLM แบบโอเพนซอร์สและรุ่นล้ำสมัย (DeepSeek, Llama, Qwen และอื่น ๆ) เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับ endpoint ที่เข้ากันได้กับ OpenAI ทุกรายการ คุณจึงใช้ Novita AI เป็นทางเลือกทดแทน Azure OpenAI หรือ OpenAI ได้ทันที

เพิ่มตัวแปรเหล่านี้ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ดูได้จากที่ใด |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ใช้ `https://api.novita.ai/openai/v1` (ค่าเริ่มต้น) |
| `NOVITA_MODEL_ID` | ชื่อโมเดลที่จะใช้ (เช่น `moonshotai/kimi-k3`) |

**ตัวอย่างโมเดล**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731` นอกจากนี้ Novita AI ยังให้บริการตระกูลโมเดลโอเพนซอร์สอื่น ๆ อีกมากมาย (Llama, Qwen, GLM และอื่น ๆ) — ดู [คลังโมเดลของ Novita AI](https://novita.ai/llm-api) เพื่อดูรายการโมเดลและรหัสโมเดลที่พร้อมใช้งานในปัจจุบัน

ตัวอย่างปัจจุบันจะไม่ใช้ตัวแปร `NOVITA_*` โดยอัตโนมัติ หากต้องการใช้ Novita AI ให้ส่งค่าเหล่านี้อย่างชัดเจนเมื่อสร้าง `OpenAIChatClient` ในตัวอย่างที่คุณกำลังเรียกใช้

## ผู้ให้บริการทางเลือก: Foundry Local (เรียกใช้โมเดลบนอุปกรณ์)

[Foundry Local](https://foundrylocal.ai) เป็นรันไทม์ขนาดเล็กที่ดาวน์โหลด จัดการ และให้บริการโมเดลภาษา **บนเครื่องของคุณเองทั้งหมด** ผ่าน API ที่เข้ากันได้กับ OpenAI — ไม่จำเป็นต้องใช้คลาวด์

เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับ endpoint ที่เข้ากันได้กับ OpenAI ทุกรายการ Foundry Local จึงเป็นทางเลือกท้องถิ่นที่ใช้แทน Azure OpenAI ได้ทันที

**1. ติดตั้ง Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ดาวน์โหลดและเรียกใช้โมเดล** (การดำเนินการนี้จะเริ่มบริการในเครื่องด้วย):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. ติดตั้ง Python SDK** ที่ใช้โหลดโมเดลและเริ่ม endpoint ในเครื่อง:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. กำหนดให้ Microsoft Agent Framework ใช้โมเดลในเครื่องของคุณ:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **หมายเหตุ:** Foundry Local ให้บริการ endpoint **Chat Completions** ที่เข้ากันได้กับ OpenAI ใช้สำหรับการพัฒนาในเครื่องและกรณีที่ใช้งานแบบออฟไลน์ หากต้องการชุดฟีเจอร์ **Responses API** แบบเต็ม (การสนทนาแบบเก็บสถานะ และอื่น ๆ) ให้ใช้ Azure OpenAI หรือโปรเจกต์ Microsoft Foundry

## การตั้งค่าเพิ่มเติมสำหรับบทเรียนที่ 8 (เวิร์กโฟลว์ Bing Grounding)

ตัวอย่างเวิร์กโฟลว์แบบมีเงื่อนไขในบทเรียนที่ 8 ใช้ **Grounding with Bing Search** ซึ่งจำเป็นต้องมีทรัพยากร Bing แยกต่างหากที่มีค่าใช้จ่ายและเชื่อมต่อกับโปรเจกต์ Foundry ของคุณ รวมถึงการปรับใช้โมเดลที่รองรับเครื่องมือนี้ด้วย ขอให้ผู้ดูแลโปรเจกต์จัดเตรียมและเชื่อมต่อทรัพยากรดังกล่าว ผู้ใช้โน้ตบุ๊กทั่วไปต้องมีเพียงสิทธิ์ใช้การเชื่อมต่อโปรเจกต์ที่มีอยู่แล้วเท่านั้น ดู [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) เพื่อดูขั้นตอนการตั้งค่าปัจจุบัน

หากคุณวางแผนจะเรียกใช้ตัวอย่างนี้ ให้ตั้งค่าตัวแปรนี้ใน `.env`:

| ตัวแปร | ดูได้จากที่ใด |
|----------|-----------------|
| `BING_CONNECTION_ID` | ในโปรเจกต์ Foundry ให้เปิด **Connections** เลือกการเชื่อมต่อ Bing Search แล้วคัดลอกรหัสการเชื่อมต่อโปรเจกต์แบบเต็ม ดู [คู่มือการตั้งค่า Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) |

## การแก้ไขปัญหา

### “การตรวจสอบสิทธิ์กับ tenant ล้มเหลว” หรือข้อผิดพลาด AADSTS

ตรวจสอบไดเรกทอรีของโปรเจกต์ จากนั้นเรียกใช้ `az login --tenant "<tenant-id>"` แล้วเลือกการสมัครใช้งานอีกครั้ง หากคุณตั้งค่า `AZURE_TENANT_ID` ค่านั้นต้องตรงกัน ดำเนินการตามข้อความแจ้ง MFA หรือการยินยอมแบบโต้ตอบให้เสร็จสิ้น หากยังพบข้อผิดพลาด ให้ใช้รหัส AADSTS ที่ระบุเพื่อวินิจฉัยปัญหา การสร้างไดเรกทอรีใหม่ไม่ได้ให้สิทธิ์เข้าถึงโปรเจกต์ที่มีอยู่

### 401 หรือ 403 PermissionDenied

โดยปกติ **401** หมายความว่าบริการไม่ยอมรับโทเค็น: ตรวจสอบการลงชื่อเข้าใช้, tenant, endpoint ของโปรเจกต์ และกลุ่มเป้าหมายของโทเค็นใน [ตรวจสอบการตั้งค่าของคุณ](#verify-your-setup) ส่วน **403** หลังจากรับโทเค็นสำเร็จแล้ว โดยปกติหมายความว่าบัญชีผู้ใช้ที่ลงชื่อเข้าใช้ไม่มีบทบาท **Foundry User** ในโปรเจกต์นั้น ก่อนลองอีกครั้ง ให้ตรวจสอบการกำหนดสิทธิ์ที่มีผลจริง ขอบเขต และระยะเวลาที่ใช้ในการเผยแพร่สิทธิ์ การเรียกใช้โมเดล Azure OpenAI โดยตรงสำเร็จ ไม่ได้ยืนยันว่ามีสิทธิ์เข้าถึง Foundry Agent Service

### ใช้งานในเทอร์มินัลได้ แต่ใช้ในโน้ตบุ๊กไม่ได้

ใน VS Code ให้ใช้ **Select Kernel** เพื่อเลือกสภาพแวดล้อม Python ที่คุณติดตั้ง `requirements.txt` ตรวจสอบ `import sys; print(sys.executable)` ในโน้ตบุ๊กหากไม่แน่ใจ เทอร์มินัลในเครื่อง เคอร์เนลระยะไกล และ Codespace อาจมีเซสชัน CLI ที่แตกต่างกัน ลงชื่อเข้าใช้ในสภาพแวดล้อมที่เคอร์เนลทำงาน ตรวจสอบว่ามีตัวแปร shell เก่าที่เขียนทับ `.env` หรือไม่ จากนั้นเริ่มเคอร์เนลใหม่แล้วเรียกใช้ตั้งแต่เซลล์แรก บัญชี Azure ใน VS Code อาจแตกต่างจาก `az account show` โดยโน้ตบุ๊กเหล่านี้ตั้งใจใช้รายการหลัง

หากตัวอย่างอื่นใช้ `DefaultAzureCredential` [สายโซ่ข้อมูลประจำตัว](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) อาจเลือก service principal ที่กำหนดค่าในสภาพแวดล้อม, managed identity หรือข้อมูลประจำตัว VS Code ที่แคชไว้ ก่อนเลือก CLI ตรวจสอบว่าข้อมูลประจำตัวใดมีบทบาทในโปรเจกต์ สำหรับแบบฝึกหัดในเครื่องที่ใช้ CLI ให้ใช้ `AzureCliCredential` แทนการกำหนดสิทธิ์ให้กับข้อมูลประจำตัวที่ไม่ต้องการ

### หน้าต่างลงชื่อเข้าใช้มีปัญหาบน Windows หรือเปิดจากระยะไกลไม่ได้

หากพบข้อผิดพลาด Windows Web Account Manager (WAM) ให้ลองลงชื่อเข้าใช้ผ่านเบราว์เซอร์: เรียกใช้ `az config set core.enable_broker_on_windows=false` แล้วตามด้วย `az login --tenant "<tenant-id>"` ตั้งค่าตัวเลือกกลับเป็น `true` เพื่อเปิดใช้ WAM อีกครั้ง สำหรับ Codespaces, SSH หรือสภาพแวดล้อมอื่นที่ไม่มีเบราว์เซอร์ ให้เรียกใช้ `az login --tenant "<tenant-id>" --use-device-code` **ในเทอร์มินัลระยะไกล** แล้วทำตามคำแนะนำ ดู [การลงชื่อเข้าใช้ Azure CLI แบบโต้ตอบ](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest)

### ข้อผิดพลาดการตรวจสอบใบรับรอง SSL บน macOS

หากคุณใช้ macOS และพบข้อผิดพลาดลักษณะนี้:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

นี่เป็นปัญหาที่ทราบกันดีของ Python บน macOS ซึ่งใบรับรอง SSL ของระบบไม่ได้รับความเชื่อถือโดยอัตโนมัติ ลองใช้วิธีแก้ไขต่อไปนี้ตามลำดับ:

**ตัวเลือกที่ 1: เรียกใช้สคริปต์ Install Certificates ของ Python (แนะนำ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ตัวเลือกที่ 2: ติดตั้งและใช้ `truststore`**

```bash
pip install truststore
```

จากนั้นเพิ่มรายการต่อไปนี้ที่ด้านบนของโน้ตบุ๊กหรือสคริปต์ ก่อนเรียกใช้เครือข่ายใด ๆ:

```python
import truststore
truststore.inject_into_ssl()
```

## ติดขัดตรงไหนหรือไม่?

หากพบปัญหาในการเรียกใช้การตั้งค่านี้ เข้ามาที่ <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> ของเรา หรือ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">สร้าง issue</a>

## บทเรียนถัดไป

ตอนนี้คุณพร้อมเรียกใช้โค้ดสำหรับหลักสูตรนี้แล้ว ขอให้สนุกกับการเรียนรู้เพิ่มเติมเกี่ยวกับโลกของ AI Agents!

[บทนำเกี่ยวกับ AI Agents และกรณีการใช้งาน Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->