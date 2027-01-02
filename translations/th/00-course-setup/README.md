# การตั้งค่าหลักสูตร

## บทนำ

บทเรียนนี้จะอธิบายวิธีเรียกใช้ตัวอย่างโค้ดของหลักสูตรนี้

## เข้าร่วมกับผู้เรียนคนอื่นและขอความช่วยเหลือ

ก่อนเริ่มโคลน repo ของคุณ ให้เข้าร่วม [ช่อง Discord ของ AI Agents For Beginners](https://aka.ms/ai-agents/discord) เพื่อขอความช่วยเหลือในการตั้งค่า สอบถามเกี่ยวกับหลักสูตร หรือพูดคุยกับผู้เรียนคนอื่น

## โคลนหรือ Fork Repo นี้

เริ่มต้นโดยโคลนหรือ fork GitHub Repository ซึ่งจะสร้างสำเนาเนื้อหาหลักสูตรเป็นของคุณเอง เพื่อให้คุณเรียกใช้ ทดสอบ และปรับแต่งโค้ดได้!

ทำได้โดยคลิกลิงก์เพื่อ <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork repo</a>

ตอนนี้คุณควรมี fork ของหลักสูตรนี้เป็นของตนเองที่ลิงก์ต่อไปนี้:

![Repo ที่ Fork แล้ว](../../../translated_images/th/forked-repo.33f27ca1901baa6a.webp)

### โคลนแบบตื้น (แนะนำสำหรับเวิร์กช็อป / Codespaces)

  >repo ทั้งหมดอาจมีขนาดใหญ่ (~3 GB) เมื่อดาวน์โหลดประวัติและไฟล์ทั้งหมด หากคุณเข้าร่วมเฉพาะเวิร์กช็อปหรือต้องการเพียงโฟลเดอร์บทเรียนไม่กี่โฟลเดอร์ การโคลนแบบตื้น (หรือการโคลนแบบ sparse) จะดาวน์โหลดข้อมูลน้อยกว่ามาก

#### โคลนแบบตื้นอย่างรวดเร็ว — ประวัติน้อยที่สุด ไฟล์ทั้งหมด

แทนที่ `<your-username>` ในคำสั่งด้านล่างด้วย URL ของ fork ของคุณ (หรือใช้ URL ของ upstream หากต้องการ).

หากต้องการโคลนเฉพาะประวัติ commit ล่าสุด (ดาวน์โหลดขนาดเล็ก):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

หากต้องการโคลนสาขาที่ระบุ:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### โคลนแบบ (sparse) — blob น้อยที่สุด + เฉพาะโฟลเดอร์ที่เลือก

วิธีนี้ใช้ partial clone และ sparse-checkout (ต้องใช้ Git 2.25 ขึ้นไป และแนะนำให้ใช้ Git รุ่นใหม่ที่รองรับ partial clone):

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

หลังโคลนและตรวจสอบไฟล์แล้ว หากคุณต้องการเพียงไฟล์และต้องการเพิ่มพื้นที่ว่าง (ไม่มีประวัติ git)โปรดลบข้อมูลเมตาของ repository (💀ย้อนกลับไม่ได้ — คุณจะสูญเสียฟังก์ชันทั้งหมดของ Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### การใช้ GitHub Codespaces (แนะนำเพื่อหลีกเลี่ยงการดาวน์โหลดขนาดใหญ่ลงเครื่อง)

- สร้าง Codespace ใหม่สำหรับ repo นี้ผ่าน [หน้าเว็บ GitHub](https://github.com/codespaces).  

- ในเทอร์มินัลของ codespace ที่สร้างใหม่ ให้เรียกใช้คำสั่งโคลนแบบตื้นหรือแบบ/sparse ที่อยู่ด้านบนสักคำสั่ง เพื่อดึงเฉพาะโฟลเดอร์บทเรียนที่จำเป็นมายังพื้นที่ทำงาน Codespace
- ไม่บังคับ: หลังโคลนภายใน Codespaces ให้ลบ .git เพื่อเพิ่มพื้นที่ว่าง (ดูคำสั่งลบด้านบน).
- หมายเหตุ: หากคุณต้องการเปิด repo โดยตรงใน Codespaces (โดยไม่โคลนเพิ่มอีกชุด)โปรดทราบว่า Codespaces จะสร้างสภาพแวดล้อม devcontainer และอาจจัดเตรียมทรัพยากรมากกว่าที่คุณต้องการ

#### เคล็ดลับ

- เปลี่ยน URL สำหรับโคลนเป็น fork ของคุณเสมอ หากต้องการแก้ไขและ/commit
- หากภายหลังต้องการประวัติหรือไฟล์เพิ่มเติม คุณสามารถดึงข้อมูลเหล่านั้นหรือปรับ sparse-checkout เพื่อรวมโฟลเดอร์อื่นได้

## การเรียกใช้โค้ด

หลักสูตรนี้มีชุด Jupyter Notebooks ที่คุณสามารถเรียกใช้เพื่อฝึกสร้าง AI Agents ด้วยตนเอง

โน้ตบุ๊ก Foundry ใช้ **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ส่งคำขอไปยัง **Responses API ในโปรเจกต์ Foundry ของคุณ**. เอเจนต์และเครื่องมือ Python ทำงานในเคอร์เนล การเรียกใช้ `as_agent()` จะไม่เผยแพร่เอเจนต์ที่โฮสต์ไว้

คำแนะนำด้านล่างใช้กับ `*-python-agent-framework.ipynb` notebooks ตัวอย่าง Python อื่น ๆ รวมถึง notebooks สำหรับ Azure OpenAI แยกต่างหากและโมเดลภายในเครื่อง มีข้อกำหนดเบื้องต้นของตนเอง

## ข้อกำหนด

- Python 3.12 ขึ้นไป
  - **หมายเหตุ**: หากยังไม่ได้ติดตั้ง Python3.12 โปรดติดตั้งก่อน จากนั้นสร้าง venv โดยใช้ python3.12 เพื่อให้แน่ใจว่าได้ติดตั้งเวอร์ชันที่ถูกต้องตามไฟล์ requirements.txt
  
    >ตัวอย่าง

    สร้างไดเรกทอรี venv ของ Python:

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

- .NET 10 ขึ้นไป: สำหรับตัวอย่างโค้ดที่ใช้ .NET โปรดติดตั้ง [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) หรือใหม่กว่า จากนั้นตรวจสอบเวอร์ชัน .NET SDK ที่ติดตั้งไว้:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — จำเป็นสำหรับการตรวจสอบสิทธิ์ ติดตั้งจาก [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **การสมัครใช้งาน Azure** — สำหรับการเข้าถึง Microsoft Foundry และ Microsoft Foundry Agent Service
- **โปรเจกต์ Microsoft Foundry** — โปรเจกต์ที่มีโมเดลซึ่งปรับใช้แล้ว (เช่น `gpt-5-mini`)ดู [ขั้นตอนที่ 1](#step-1-create-a-microsoft-foundry-project) ด้านล่าง

เราได้รวมไฟล์ `requirements.txt` ไว้ที่รูทของ repository นี้ ซึ่งมีแพ็กเกจ Python ทั้งหมดที่จำเป็นสำหรับเรียกใช้ตัวอย่างโค้ด

คุณสามารถติดตั้งแพ็กเกจเหล่านี้ได้โดยเรียกใช้คำสั่งต่อไปนี้ในเทอร์มินัลที่รูทของ repository:

```bash
pip install -r requirements.txt
```

เราแนะนำให้สร้างสภาพแวดล้อมเสมือนของ Python เพื่อหลีกเลี่ยงความขัดแย้งและปัญหาต่าง ๆ

## ตั้งค่า VSCode

ตรวจสอบว่าคุณกำลังใช้ Python เวอร์ชันที่ถูกต้องใน VSCode

![ภาพ](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## ตั้งค่า Microsoft Foundry และ Microsoft Foundry Agent Service

### ขั้นตอนที่ 1: สร้างโปรเจกต์ Microsoft Foundry

คุณต้องมี **โปรเจกต์** Microsoft Foundry ที่มีโมเดลซึ่งปรับใช้แล้วเพื่อเรียกใช้ notebooks หากคุณมีสิทธิ์เข้าถึงอยู่แล้ว ให้ข้ามไปขั้นตอนที่ 2 มิฉะนั้น ให้สร้างโปรเจกต์ในประสบการณ์ใช้งาน Microsoft Foundry ปัจจุบัน โดยไม่จำเป็นต้องมีฮับ

1. ไปที่ [ai.azure.com](https://ai.azure.com) แล้วลงชื่อเข้าใช้ด้วยบัญชี Azure ของคุณ
2. เลือก **สร้างโปรเจกต์** แล้วทำตามคำแนะนำเพื่อสร้างโปรเจกต์
3. ในโปรเจกต์ ให้ไปที่ **Build** → **Models**, เลือกโมเดลที่รองรับแล้วปรับใช้

### ขั้นตอนที่ 2: ดึง Endpoint ของโปรเจกต์และชื่อการปรับใช้โมเดล

จากโปรเจกต์ของคุณในพอร์ทัล Microsoft Foundry:

- **Endpoint ของโปรเจกต์** — ไปที่หน้า **Overview** แล้วคัดลอก URL ของ endpoint

![สตริงการเชื่อมต่อโปรเจกต์](../../../translated_images/th/project-endpoint.8cf04c9975bbfbf1.webp)

- **ชื่อการปรับใช้โมเดล** — ไปที่ **Build** → **Models**, เลือกโมเดลที่ปรับใช้แล้วและจดชื่อการปรับใช้ไว้

### ขั้นตอนที่ 3: ลงชื่อเข้าใช้ Azure ด้วย `az login`

เรียกใช้ `az login` ในเทอร์มินัล **บนเครื่องหรือใน Codespace ที่ใช้เรียกใช้ Jupyter kernel**. เลือกการสมัครใช้งานที่มีโปรเจกต์จากขั้นตอนที่ 1

#### บัญชี Microsoft ส่วนบุคคล

บัญชี Microsoft ส่วนบุคคล (เช่น `@hotmail.com` หรือ `@outlook.com`) ที่มีการสมัครใช้งาน Azure แบบฟรีหรือแบบจ่ายตามการใช้งาน สามารถใช้ notebooks เหล่านี้ได้ คุณ **ไม่** จำเป็นต้องมีบัญชีที่ทำงานหรือโรงเรียน หรือ tenant ใหม่ การสมัครใช้งานของคุณเชื่อมโยงกับ Microsoft Entra tenant อยู่แล้ว ซึ่งมักเรียกว่า **Default Directory**. คุณยังต้องมีการปรับใช้โมเดลและโควตาที่พร้อมใช้งาน การเรียกใช้โมเดลอาจมีค่าใช้จ่าย

ในพอร์ทัล Azure ให้สลับไปยังไดเรกทอรีที่มีการสมัครใช้งาน แล้วคัดลอก **Microsoft Entra ID → Overview → Tenant ID**. หาก CLI เลือกการสมัครใช้งานที่ถูกต้องอยู่แล้ว `az account show --query tenantId -o tsv` จะให้ ID เดียวกัน แทนที่ค่าตัวอย่างด้านล่าง (รวมถึงเครื่องหมายวงเล็บแหลม):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **เพราะเหตุใด `az login`?** notebooks เหล่านี้ใช้ `AzureCliCredential` จึงใช้ข้อมูลประจำตัว CLI ที่คุณเลือก ไม่ใช่บัญชีอื่นที่แคชไว้ใน editor ของคุณ ไม่จำเป็นต้องใช้คีย์ API ของโมเดล โดยปกติคุณ **ไม่** ส่ง `--scope`: SDK จะร้องขอโทเค็นสำหรับบริการ หาก CLI ขอให้คุณลงชื่อเข้าใช้อีกครั้งอย่างชัดเจนสำหรับกลุ่มเป้าหมาย Foundry ให้ใช้ `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`เก็บคำนำหน้า `https://` ไว้

#### ให้สิทธิ์ผู้เรียนเข้าถึงโปรเจกต์

หากต้องการเรียกใช้ notebooks เหล่านี้กับการปรับใช้ที่มีอยู่ ให้ใช้ **Foundry User** (เดิมชื่อ **Azure AI User**) ใน **โปรเจกต์ Foundry**, หรือสิทธิ์ data-plane ที่เทียบเท่าซึ่งสืบทอดมาจากทรัพยากรระดับบน บทบาทนี้รองรับการอนุมานในโปรเจกต์และการสร้างเอเจนต์ สิทธิ์ดูหรือจัดการทรัพยากร Azure ไม่ได้ให้สิทธิ์เข้าถึง data-plane โดยอัตโนมัติ การสร้างโปรเจกต์และปรับใช้โมเดลในขั้นตอนที่ 1 เป็นงานดูแลระบบแยกต่างหาก

ในส่วน **การควบคุมการเข้าถึง (IAM)**, ให้ตรวจสอบสิทธิ์การเข้าถึงของผู้เรียนก่อนเพิ่มบทบาท หากจำเป็น ให้ขอความช่วยเหลือจากผู้ที่มีสิทธิ์กำหนดบทบาทในขอบเขตนั้น (เช่น **Owner** ในขอบเขตนั้น) เพื่อเรียกใช้คำสั่งต่อไปนี้ ใช้ **user object ID ของผู้เรียนใน tenant ของโปรเจกต์**, ไม่ใช่อีเมล tenant ID หรือ subscription ID ผู้เรียนสามารถรับ ID นี้ได้หลังลงชื่อเข้าใช้ด้วย `az ad signed-in-user show --query id -o tsv`คัดลอก Azure **resource ID** (ที่ลงท้ายด้วย `/accounts/<account>/projects/<project>`) จากคุณสมบัติในพอร์ทัลของโปรเจกต์ ซึ่ง **ไม่ใช่** HTTPS endpoint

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

เปิด `.env` แล้วกรอกค่าสองค่านี้:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| ตัวแปร | ตำแหน่งที่ค้นหา |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | พอร์ทัล Foundry → โปรเจกต์ของคุณ → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | พอร์ทัล Foundry → **Build** → **Models** → ชื่อการปรับใช้ของโมเดลที่คุณปรับใช้ |
| `AZURE_TENANT_ID` (ไม่บังคับ) | ตั้งค่าเป็น tenant ID จากขั้นตอนที่ 3 เพื่อกำหนดให้การร้องขอโทเค็นใช้ไดเรกทอรีของโปรเจกต์ หากไม่ตั้งค่า จะใช้ไดเรกทอรี CLI ที่กำลังใช้งาน |

เท่านี้ก็พร้อมสำหรับบทเรียนส่วนใหญ่แล้ว! notebooks จะตรวจสอบสิทธิ์โดยอัตโนมัติผ่านเซสชัน `az login` ของคุณ

### ขั้นตอนที่ 5: ติดตั้ง Dependencies ของ Python

```bash
pip install -r requirements.txt
```

เรียกใช้คำสั่งนี้ภายในสภาพแวดล้อมเสมือนที่สร้างไว้ก่อนหน้า จากนั้นเลือกสภาพแวดล้อมนั้นเป็น Jupyter kernel ของ notebook

### ตรวจสอบการตั้งค่า

- [ ] เรียกใช้ `az account show` ในสภาพแวดล้อมของ kernel ตรวจสอบ `tenantId` และการสมัครใช้งาน `id` ให้ตรงกับไดเรกทอรีและการสมัครใช้งานที่แสดงสำหรับโปรเจกต์ Foundry ในพอร์ทัล Azure
- [ ] เรียกใช้ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. เวลาที่แสดงหมายความว่า Entra ออกโทเค็น Foundry แล้ว คำสั่งนี้หลีกเลี่ยงการพิมพ์โทเค็นออกมา แต่ **ไม่** ได้ทดสอบสิทธิ์ของโปรเจกต์
- [ ] เปิดทรัพยากร Foundry และโปรเจกต์ของการสมัครใช้งานนั้น แล้วเปรียบเทียบ **Overview → Project endpoint** กับ `AZURE_AI_PROJECT_ENDPOINT` ใน `.env`ของคุณ รวมถึงชื่อโฮสต์บัญชีและ `/api/projects/<project-name>`. ตรวจสอบชื่อการปรับใช้ในโปรเจกต์เดียวกัน URL เพียงอย่างเดียวไม่ได้ระบุการสมัครใช้งานหรือ tenant
- [ ] หลังจาก `az login`, `az account set` หรือ `.env` แก้ไขแล้ว ให้เริ่ม Jupyter kernel ใหม่ จากนั้นเรียกใช้ notebook โดยเริ่มจากเซลล์แรก การตรวจสอบก่อนเรียกใช้จะตรวจสอบการกำหนดค่าและการรับโทเค็น ส่วนการเรียกใช้เอเจนต์ครั้งแรกจะตรวจสอบการเข้าถึงบริการ อย่าแชร์โทเค็นหรือข้อมูลบัญชีที่ยังไม่ได้ปกปิด เมื่อต้องการขอความช่วยเหลือ

## การตั้งค่าเพิ่มเติม (ไม่บังคับ): Foundry IQ (Azure AI Search; บทเรียนที่ 5 และ 16)

บทเรียนที่ 5 และ 16 ใช้ **ฐานความรู้ในหน่วยความจำ** เป็นค่าเริ่มต้น บทเรียนที่ 5 จะไม่เชื่อมต่อกับบริการ Search ส่วนบทเรียนที่ 16 จะเปลี่ยนไปใช้ดัชนีที่มีอยู่เมื่อกำหนด **ทั้งสองค่า** `AZURE_SEARCH_SERVICE_ENDPOINT` และ `AZURE_SEARCH_API_KEY` แล้วเท่านั้น โดยจะค้นหาจากดัชนีเท่านั้น ดังนั้นให้ใช้ **คีย์สำหรับ query**, ไม่ใช่คีย์ admin ดู [ข้อกำหนดเบื้องต้นของบทเรียนที่ 16](../16-deploying-scalable-agents/README.md#prerequisites) สำหรับฟิลด์ของดัชนี

ขั้นตอน RBAC ด้านล่างใช้กับคู่มือการสร้างดัชนีแยกต่างหากและโค้ดของคุณเอง ให้ข้ามขั้นตอนเหล่านี้สำหรับ notebooks ในบทเรียน เพราะขั้นตอนเหล่านี้ไม่ได้เปิดใช้ Search แบบไม่ใช้คีย์ในบทเรียนที่ 16

1. **เปิดใช้การเข้าถึงตามบทบาท** บนบริการ search ของคุณ:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **กำหนดบทบาทที่จำเป็นให้ตัวคุณเอง** (สร้าง/โหลดดัชนีและค้นหา):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **เพิ่ม endpoint** ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ตำแหน่งที่ค้นหา |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | พอร์ทัล Azure → ทรัพยากร **Azure AI Search** ของคุณ → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | สำหรับการผสานรวมบทเรียนที่ 16 ซึ่งเป็นทางเลือก: พอร์ทัล Azure → บริการ search ของคุณ → **Settings** → **Keys** → **จัดการคีย์สำหรับ query** |

> **เหตุใดจึงไม่ใช้คีย์?** คีย์ admin ให้สิทธิ์เขียนเต็มรูปแบบในบริการ search ของคุณ และอาจรั่วไหลผ่านไฟล์ `.env` แต่เมื่อใช้ RBAC จะใช้ `az login` ข้อมูลประจำตัวของคุณแทน ซึ่งเป็นรูปแบบ Entra ID แบบไม่ใช้คีย์เดียวกับที่ notebooks ในหลักสูตรใช้ (ผ่าน `AzureCliCredential` / `DefaultAzureCredential`). ดู [เชื่อมต่อ Azure AI Search โดยใช้บทบาท](https://learn.microsoft.com/azure/search/search-security-rbac).

ดู [คู่มือการตั้งค่า Azure AI Search](./AzureSearch.md) สำหรับตัวอย่างการสร้างดัชนีฉบับเต็มใน Python และ .NET

## การตั้งค่าเพิ่มเติมสำหรับ Notebooks ที่เรียกใช้ Azure OpenAI โดยตรง

รูปแบบ Azure OpenAI ในบทเรียนที่ 2 และโน้ตบุ๊กข้อความระบบในบทเรียนที่ 6 เรียกใช้ **Azure OpenAI** โดยตรงแทนการผ่านโปรเจกต์ Foundry ให้ตั้งค่าตัวแปรต่อไปนี้เฉพาะสำหรับตัวอย่างที่ใช้ตัวแปรเหล่านั้นเท่านั้น ไม่จำเป็นต้องใช้สำหรับ `*-python-agent-framework.ipynb`.

| ตัวแปร | ค้นหาได้จากที่ใด |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | พอร์ทัล Azure → ทรัพยากร **Azure OpenAI** ของคุณ → **คีย์และตำแหน่งข้อมูล** → ตำแหน่งข้อมูล (เช่น `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | ชื่อโมเดลที่คุณนำไปปรับใช้ (เช่น `gpt-5-mini`) ที่รองรับ Responses API |
| `AZURE_OPENAI_API_KEY` | ไม่บังคับ — ใช้เฉพาะเมื่อคุณใช้การยืนยันตัวตนด้วยคีย์แทน `az login` / Entra ID |

> Responses API ใช้ตำแหน่งข้อมูล `/openai/v1/` ที่เสถียร จึงไม่จำเป็นต้องใช้ `api-version` ลงชื่อเข้าใช้ด้วย `az login` เพื่อใช้การยืนยันตัวตน Entra ID แบบไม่ใช้คีย์

## ผู้ให้บริการทางเลือก: MiniMax (เข้ากันได้กับ OpenAI)

[MiniMax](https://platform.minimaxi.com/) มีโมเดลที่รองรับบริบทขนาดใหญ่ (สูงสุด 204K โทเค็น) ผ่าน API ที่เข้ากันได้กับ OpenAI เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับตำแหน่งข้อมูลที่เข้ากันได้กับ OpenAI ทุกแห่ง คุณจึงใช้ MiniMax แทนได้ทันทีสำหรับบทเรียนที่ใช้ `OpenAIChatClient`.

เพิ่มตัวแปรเหล่านี้ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ค้นหาได้จากที่ใด |
|----------|-----------------|
| `MINIMAX_API_KEY` | [แพลตฟอร์ม MiniMax](https://platform.minimaxi.com/) → คีย์ API |
| `MINIMAX_BASE_URL` | ใช้ค่า `https://api.minimax.io/v1` (เริ่มต้น) |
| `MINIMAX_MODEL_ID` | ชื่อโมเดลที่จะใช้ (เช่น `MiniMax-M3`) |

**โมเดลตัวอย่าง**: `MiniMax-M3` (แนะนำ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ตอบสนองได้เร็วกว่า). ชื่อโมเดลและความพร้อมใช้งานอาจเปลี่ยนแปลงได้เมื่อเวลาผ่านไป และการเข้าถึงโมเดลแต่ละรุ่นอาจขึ้นอยู่กับบัญชีของคุณ

ตัวอย่างโค้ดที่ใช้ `OpenAIChatClient` (เช่น เวิร์กโฟลว์จองโรงแรมในบทเรียนที่ 14) จะตรวจหาและใช้การกำหนดค่า MiniMax ของคุณโดยอัตโนมัติเมื่อกำหนดค่า `MINIMAX_API_KEY` แล้ว

## ผู้ให้บริการทางเลือก: Novita AI (เข้ากันได้กับ OpenAI)

[Novita AI](https://novita.ai/llm-api) มี API ที่เข้ากันได้กับ OpenAI สำหรับ LLM แบบโอเพนซอร์สและโมเดลชั้นนำ (เช่น DeepSeek, Llama, Qwen และอื่น ๆ). เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับตำแหน่งข้อมูลที่เข้ากันได้กับ OpenAI ทุกแห่ง คุณจึงใช้ Novita AI แทน Azure OpenAI หรือ OpenAI ได้ทันที

เพิ่มตัวแปรเหล่านี้ลงในไฟล์ `.env` ของคุณ:

| ตัวแปร | ค้นหาได้จากที่ใด |
|----------|-----------------|
| `NOVITA_API_KEY` | [แดชบอร์ด Novita AI](https://novita.ai/settings/key-management) → คีย์ API |
| `NOVITA_BASE_URL` | ใช้ค่า `https://api.novita.ai/openai/v1` (เริ่มต้น) |
| `NOVITA_MODEL_ID` | ชื่อโมเดลที่จะใช้ (เช่น `moonshotai/kimi-k3`) |

**โมเดลตัวอย่าง**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ยังให้บริการโมเดลโอเพนซอร์สตระกูลอื่น ๆ อีกมากมาย (เช่น Llama, Qwen, GLM และอื่น ๆ) — ดู [คลังโมเดล Novita AI](https://novita.ai/llm-api) เพื่อดูรายชื่อโมเดลที่พร้อมใช้งานและรหัสโมเดลล่าสุด

ตัวอย่างปัจจุบันไม่ได้ใช้ตัวแปร `NOVITA_*` โดยอัตโนมัติ หากต้องการใช้ Novita AI ให้ส่งค่าเหล่านี้อย่างชัดเจนเมื่อสร้าง `OpenAIChatClient` ในตัวอย่างที่คุณกำลังเรียกใช้

## ผู้ให้บริการทางเลือก: Foundry Local (เรียกใช้โมเดลบนอุปกรณ์)

[Foundry Local](https://foundrylocal.ai) เป็นรันไทม์ขนาดเล็กที่ดาวน์โหลด จัดการ และให้บริการโมเดลภาษา **บนเครื่องของคุณเองทั้งหมด** ผ่าน API ที่เข้ากันได้กับ OpenAI โดยไม่ต้องใช้คลาวด์

เนื่องจาก `OpenAIChatClient` ของ Microsoft Agent Framework ใช้งานได้กับตำแหน่งข้อมูลที่เข้ากันได้กับ OpenAI ทุกแห่ง Foundry Local จึงเป็นทางเลือกในเครื่องที่ใช้แทน Azure OpenAI ได้ทันที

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

**3. ติดตั้ง Python SDK** ซึ่งใช้โหลดโมเดลและเริ่มตำแหน่งข้อมูลในเครื่อง:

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

> **หมายเหตุ:** Foundry Local เปิดให้ใช้ **Chat Completions** ที่เข้ากันได้กับ OpenAI ใช้สำหรับการพัฒนาในเครื่องและสถานการณ์ที่ออฟไลน์ สำหรับชุดความสามารถทั้งหมดของ **Responses API** เช่น (การสนทนาแบบมีสถานะ เป็นต้น)ให้ใช้ Azure OpenAI หรือโปรเจกต์ Microsoft Foundry

## การตั้งค่าเพิ่มเติมสำหรับบทเรียนที่ 8 (เวิร์กโฟลว์ Bing Grounding)

ตัวอย่างเวิร์กโฟลว์แบบมีเงื่อนไขในบทเรียนที่ 8 ใช้ **Grounding ด้วย Bing Search**. โดยต้องมีทรัพยากร Bing แบบชำระเงินแยกต่างหากที่เชื่อมต่อกับโปรเจกต์ Foundry ของคุณ รวมถึงการปรับใช้โมเดลที่รองรับเครื่องมือนี้ ขอให้ผู้ดูแลโปรเจกต์จัดเตรียมและเชื่อมต่อทรัพยากรดังกล่าว ส่วนผู้ใช้โน้ตบุ๊กรายวันต้องมีเพียงสิทธิ์ใช้การเชื่อมต่อที่มีอยู่ในโปรเจกต์ ดู [การสร้างเอเจนต์ Grounding ด้วยเครื่องมือ Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) เพื่อดูขั้นตอนการตั้งค่าล่าสุด

ตั้งค่าตัวแปรนี้ใน `.env` หากคุณวางแผนจะเรียกใช้ตัวอย่าง:

| ตัวแปร | ค้นหาได้จากที่ใด |
|----------|-----------------|
| `BING_CONNECTION_ID` | ในโปรเจกต์ Foundry ของคุณ ให้เปิด **การเชื่อมต่อ**, เลือกการเชื่อมต่อ Bing Search แล้วคัดลอกรหัสการเชื่อมต่อโปรเจกต์แบบเต็ม ดู [คู่มือการตั้งค่า Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## การแก้ไขปัญหา

### “การยืนยันตัวตนกับผู้เช่าล้มเหลว” หรือข้อผิดพลาด AADSTS

ตรวจสอบไดเรกทอรีของโปรเจกต์ แล้วเรียกใช้ `az login --tenant "<tenant-id>"` และเลือกการสมัครใช้งานอีกครั้ง หากคุณตั้งค่า `AZURE_TENANT_ID`ไว้ ค่านั้นต้องตรงกัน ดำเนินการตามคำขอ MFA หรือคำขอให้ความยินยอมแบบโต้ตอบให้เสร็จสิ้น หากยังเกิดข้อผิดพลาด ให้ใช้รหัส AADSTS ที่ระบุเพื่อวินิจฉัยปัญหา การสร้างไดเรกทอรีใหม่ไม่ได้ให้สิทธิ์เข้าถึงโปรเจกต์ที่มีอยู่

### ข้อผิดพลาด 401 หรือ 403 PermissionDenied

ข้อผิดพลาด **401** มักหมายความว่าบริการไม่ยอมรับโทเค็น ให้ตรวจสอบการลงชื่อเข้าใช้ ผู้เช่า ตำแหน่งข้อมูลโปรเจกต์ และกลุ่มเป้าหมายของโทเค็นใน [ตรวจสอบการตั้งค่าของคุณ](#verify-your-setup)ส่วนข้อผิดพลาด **403** หลังจากได้รับโทเค็นสำเร็จแล้ว มักหมายความว่าตัวตนที่ลงชื่อเข้าใช้ไม่มีบทบาท **Foundry User** ในโปรเจกต์นั้น ตรวจสอบการกำหนดสิทธิ์ที่มีผล ขอบเขต และเวลาที่การเปลี่ยนแปลงมีผลก่อนลองอีกครั้ง การเรียกใช้โมเดล Azure OpenAI โดยตรงสำเร็จไม่ได้ยืนยันว่ามีสิทธิ์เข้าถึง Foundry Agent Service

### เทอร์มินัลใช้งานได้ แต่โน้ตบุ๊กใช้ไม่ได้

ใน VS Code ให้ใช้ **เลือกเคอร์เนล** เพื่อเลือกสภาพแวดล้อม Python ที่คุณติดตั้ง `requirements.txt`ไว้ หากไม่แน่ใจ ให้ตรวจสอบ `import sys; print(sys.executable)` ในโน้ตบุ๊ก เทอร์มินัลในเครื่อง เคอร์เนลระยะไกล และ Codespace อาจใช้เซสชัน CLI คนละชุดกัน ให้ลงชื่อเข้าใช้ในตำแหน่งที่เคอร์เนลทำงาน ตรวจสอบว่ามีตัวแปรเชลล์เก่ามาแทนที่ค่า `.env`หรือไม่ จากนั้นเริ่มเคอร์เนลใหม่และเรียกใช้ตั้งแต่เซลล์แรก บัญชี Azure ใน VS Code อาจไม่ใช่บัญชีเดียวกับ `az account show`; โน้ตบุ๊กเหล่านี้ตั้งใจใช้บัญชีหลัง

หากตัวอย่างอื่นใช้ `DefaultAzureCredential`, [สายโซ่ข้อมูลประจำตัว](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) ของมันอาจเลือกใช้ service principal ที่กำหนดค่าไว้ในสภาพแวดล้อม managed identity หรือข้อมูลประจำตัว VS Code ที่แคชไว้ก่อน CLI ให้ตรวจสอบว่าตัวตนใดมีบทบาทในโปรเจกต์ สำหรับแบบฝึกหัดในเครื่องที่ใช้ CLI ให้ใช้ `AzureCliCredential` แทนการกำหนดสิทธิ์ให้กับตัวตนที่ไม่ต้องการ

### หน้าต่างลงชื่อเข้าใช้ล้มเหลวบน Windows หรือเปิดจากระยะไกลไม่ได้

หากเกิดข้อผิดพลาดกับ Windows Web Account Manager (WAM) ให้ลองลงชื่อเข้าใช้ผ่านเบราว์เซอร์ โดยเรียกใช้ `az config set core.enable_broker_on_windows=false`แล้วตามด้วย `az login --tenant "<tenant-id>"`ตั้งค่าตัวเลือกกลับเป็น `true` เพื่อกลับไปใช้ WAM สำหรับ Codespaces, SSH หรือสภาพแวดล้อมอื่นที่ไม่มีเบราว์เซอร์ ให้เรียกใช้ `az login --tenant "<tenant-id>" --use-device-code` **ในเทอร์มินัลระยะไกล** แล้วทำตามคำแนะนำ ดู [การลงชื่อเข้าใช้ Azure CLI แบบโต้ตอบ](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### ข้อผิดพลาดการตรวจสอบใบรับรอง SSL บน macOS

หากคุณใช้ macOS และพบข้อผิดพลาดลักษณะนี้:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

นี่เป็นปัญหาที่ทราบกันดีของ Python บน macOS ซึ่งใบรับรอง SSL ของระบบไม่ได้รับความเชื่อถือโดยอัตโนมัติ ลองวิธีแก้ไขต่อไปนี้ตามลำดับ:

**ตัวเลือกที่ 1: เรียกใช้สคริปต์ Install Certificates ของ Python (แนะนำ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ตัวเลือกที่ 2: ติดตั้งและใช้ `truststore`**

```bash
pip install truststore
```

จากนั้นเพิ่มข้อความต่อไปนี้ไว้ตอนต้นของโน้ตบุ๊กหรือสคริปต์ก่อนเรียกใช้เครือข่ายใด ๆ:

```python
import truststore
truststore.inject_into_ssl()
```

## ติดปัญหาตรงไหนหรือไม่?

หากพบปัญหาในการตั้งค่านี้ แวะเข้าร่วม <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord ชุมชน Azure AI</a> หรือ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">สร้าง issue</a>.

## บทเรียนถัดไป

ตอนนี้คุณพร้อมเรียกใช้โค้ดของหลักสูตรนี้แล้ว ขอให้สนุกกับการเรียนรู้เพิ่มเติมเกี่ยวกับโลกของ AI Agent! 

[รู้จัก AI Agent และกรณีการใช้งาน Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->