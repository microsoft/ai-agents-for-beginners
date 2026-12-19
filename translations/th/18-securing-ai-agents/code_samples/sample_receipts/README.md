# ชุดไฟล์ตัวอย่างใบเสร็จ

ไฟล์ใบเสร็จที่สร้างไว้ล่วงหน้าสี่ไฟล์สำหรับตรวจสอบโดยไม่ต้องเรียกใช้โน้ตบุ๊ก

| ไฟล์ | คำอธิบาย |
|---|---|
| `01_valid_receipt.json` | ใบเสร็จที่ลงลายเซ็นถูกต้องสำหรับ `lookup_flights` การเรียกใช้เครื่องมือ การตรวจสอบให้ผลเป็น True |
| `02_tampered_receipt.json` | ใบเสร็จเดียวกันที่มีการแก้ไขฟิลด์หนึ่งรายการหลังลงลายเซ็น การตรวจสอบให้ผลเป็น False |
| `03_chain_three_receipts.json` | ห่วงโซ่ของใบเสร็จที่ถูกต้องสามรายการ (search, hold, book) โดย `previous_receipt_hash` เชื่อมโยงแต่ละรายการกับรายการก่อนหน้า |
| `04_resigned_receipt.json` | ใบเสร็จเดียวกันที่ถูกแก้ไขและลงลายเซ็นใหม่โดยผู้โจมตี โดยฝังคีย์สาธารณะของผู้โจมตีไว้ด้วย ตรวจสอบผ่านเมื่อใช้คีย์ที่ฝังอยู่ภายใน แต่ไม่ผ่านเมื่อใช้คีย์ของผู้ออกใบเสร็จ |

ไฟล์ตัวอย่างลงลายเซ็นโดยตรงกับไบต์ JCS แบบมาตรฐานของเพย์โหลดด้วย Ed25519
ยังคงใช้ SHA-256 สำหรับไดเจสต์เนื้อหาและลิงก์ในห่วงโซ่ใบเสร็จ ไม่ได้ใช้เป็น
การแฮชล่วงหน้าเพิ่มเติมก่อนลงลายเซ็น

## การตรวจสอบตัวอย่าง

ใน `18-signed-receipts.ipynb`, ให้เรียกใช้ Setup และ Sections 1 ถึง 3 ก่อน
Section 3 กำหนด `verify_chain`; การเรียกใช้เฉพาะ Sections 1 และ 2 ยังไม่เพียงพอ
จากนั้นเรียกใช้บล็อกต่อไปนี้ในเซลล์ใหม่ โดยตั้งค่าไดเรกทอรีทำงานของโน้ตบุ๊ก
เป็น `18-securing-ai-agents/code_samples`. เส้นทางไปยังไฟล์ตัวอย่างด้านล่างเป็นเส้นทางสัมพัทธ์
กับไดเรกทอรีนั้น

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### ตรวจสอบตัวอย่างโดยไม่ใช้ Jupyter

จากไดเรกทอรีรากของที่เก็บ ให้ติดตั้งไลบรารีที่บทเรียนต้องใช้ แล้วเรียกใช้:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

การทดสอบเหล่านี้เรียกใช้ตัวอย่าง Python ในโน้ตบุ๊กและบล็อก README ด้านบนตามที่ปรากฏจริง
นอกจากนี้ยังตรวจสอบด้วยว่าตัวตรวจสอบปฏิเสธการแก้ไขข้อมูลและคีย์ที่ไม่ได้กำหนดไว้ล่วงหน้า
การทดสอบจะข้ามเซลล์ `%pip` ตั้งค่าในโน้ตบุ๊ก เนื่องจากมีการติดตั้งไลบรารีแยกต่างหาก
การทดสอบเหล่านี้ไม่แก้ไขโน้ตบุ๊กหรือไฟล์ตัวอย่าง

## วิธีสร้างไฟล์เหล่านี้

ไฟล์ตัวอย่างใช้เส้นทางการทำงานเดียวกับโน้ตบุ๊ก โดยใช้คีย์ลงลายเซ็นที่กำหนดไว้หนึ่งชุด
และเวลาที่กำหนดไว้ตายตัวเพื่อให้ไบต์สร้างซ้ำได้เหมือนเดิมทุกประการ วิธีสร้างใหม่:

```bash
python3 generate_fixtures.py
```

(สคริปต์อยู่ที่ `generate_fixtures.py` ในไดเรกทอรีนี้)

`../test_signed_receipts.py` ตรวจสอบทั้งหมดนี้โดยอัตโนมัติ โดยเรียกใช้
โค้ดของโน้ตบุ๊ก ตรวจสอบไฟล์ตัวอย่างทั้งสี่นี้ด้วย
`verify_receipt` และ `verify_chain`, แล้วยืนยันว่าการสร้าง
ไฟล์ตัวอย่างใหม่ให้ไบต์เหมือนเดิมทุกประการ จาก `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## สิ่งที่นักเรียนจะได้เรียนรู้จากการตรวจสอบ JSON ดิบ

การอ่านรูปแบบใบเสร็จดิบช่วยสร้างความเข้าใจที่เซลล์ในโน้ตบุ๊กอาจไม่ได้ให้ไว้เสมอไป
นักเรียนที่ไล่อ่าน JSON มักสังเกตเห็นว่า:

1. ลายเซ็นเป็นสตริง base64url ที่อ่านความหมายไม่ได้ แต่ฟิลด์อื่นทั้งหมดเป็น JSON ที่อ่านได้
   ลายเซ็นไม่ได้เข้ารหัสเนื้อหา แต่ใช้ยืนยันเนื้อหานั้น
2. คีย์ `public_key` ฝังอยู่ในใบเสร็จ ทำให้ไฟล์
   มีข้อมูลครบในตัวเอง แต่ไม่ใช่คีย์ที่ผู้ตรวจสอบใช้ตรวจสอบ เปรียบเทียบ
   `02_tampered_receipt.json` กับ `04_resigned_receipt.json`: ทั้งสองไฟล์ถูก
   แก้ไขหลังลงลายเซ็น แต่ไฟล์ที่สองลงลายเซ็นใหม่ด้วยคีย์ของผู้โจมตี
   เอง จึงตรวจสอบผ่านเมื่อใช้คีย์ที่แนบมากับไฟล์ คีย์ที่ฝังอยู่
   บอกให้ทราบว่าไฟล์มีความสอดคล้องกันภายในเท่านั้น คีย์ที่ได้มา
   จากแหล่งอื่นเท่านั้นที่จะบอกได้ว่าใครเป็นผู้ออกไฟล์
3. การแก้ไขอักขระเพียงตัวเดียวในฟิลด์ใดก็ตามที่อยู่นอก `signature`, แล้ว
   นำไฟล์นี้มาเปรียบเทียบอีกครั้งกับ `02_tampered_receipt.json`, จะทำให้
   กลไกการทำงานในระดับไบต์เห็นเป็นรูปธรรมขึ้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->