[![การออกแบบระบบหลายเอเจนต์](../../../translated_images/th/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_
# เมตาคอกนิชันในเอเจนต์ AI

## บทนำ

[สมุดบันทึก Python](./code_samples/09-python-agent-framework.ipynb) ทำงานในโปรเจกต์ Foundry โดยใช้การลงชื่อเข้าใช้ผ่าน CLI ของคุณ ทำตาม[การตั้งค่าหลักสูตร](../00-course-setup/README.md#verify-your-setup); ไม่จำเป็นต้องใช้คีย์ API ที่แสดงในตัวอย่างแยกต่างหากด้านล่างสำหรับสมุดบันทึกนี้

ยินดีต้อนรับสู่บทเรียนเรื่องเมตาคอกนิชันในเอเจนต์ AI! บทนี้ออกแบบมาสำหรับผู้เริ่มต้นที่สนใจว่าเอเจนต์ AI สามารถคิดเกี่ยวกับกระบวนการคิดของตนเองได้อย่างไร เมื่อจบบทเรียนนี้ คุณจะเข้าใจแนวคิดสำคัญและมีตัวอย่างเชิงปฏิบัติที่พร้อมนำไปใช้เมตาคอกนิชันในการออกแบบเอเจนต์ AI

## เป้าหมายการเรียนรู้

หลังจากเรียนบทเรียนนี้จบ คุณจะสามารถ:

1. เข้าใจผลที่ตามมาของวงจรการให้เหตุผลในคำจำกัดความของเอเจนต์
2. ใช้เทคนิคการวางแผนและการประเมินเพื่อช่วยให้เอเจนต์แก้ไขตนเองได้
3. สร้างเอเจนต์ของคุณเองที่สามารถปรับเปลี่ยนโค้ดเพื่อทำงานให้สำเร็จ

## บทนำสู่เมตาคอกนิชัน

เมตาคอกนิชันหมายถึงกระบวนการทางปัญญาขั้นสูงที่เกี่ยวข้องกับการคิดเกี่ยวกับความคิดของตนเอง สำหรับเอเจนต์ AI หมายถึงความสามารถในการประเมินและปรับการกระทำของตนโดยอาศัยการตระหนักรู้ในตนเองและประสบการณ์ที่ผ่านมา เมตาคอกนิชัน หรือ “การคิดเกี่ยวกับการคิด” เป็นแนวคิดสำคัญในการพัฒนาระบบ AI แบบเอเจนต์ โดยเกี่ยวข้องกับการที่ระบบ AI รับรู้กระบวนการภายในของตนเอง และสามารถติดตาม ควบคุม และปรับพฤติกรรมของตนได้ตามความเหมาะสม คล้ายกับเวลาที่เราอ่านบรรยากาศหรือพิจารณาปัญหา การตระหนักรู้ในตนเองนี้ช่วยให้ระบบ AI ตัดสินใจได้ดีขึ้น ระบุข้อผิดพลาด และปรับปรุงประสิทธิภาพเมื่อเวลาผ่านไป ซึ่งเชื่อมโยงกลับไปยังการทดสอบทัวริงและการถกเถียงว่า AI จะเข้าครอบงำหรือไม่อีกครั้ง

ในบริบทของระบบ AI แบบเอเจนต์ เมตาคอกนิชันช่วยจัดการกับความท้าทายหลายประการได้ เช่น:
- ความโปร่งใส: ทำให้มั่นใจว่าระบบ AI สามารถอธิบายเหตุผลและการตัดสินใจของตนได้
- การให้เหตุผล: เสริมความสามารถของระบบ AI ในการสังเคราะห์ข้อมูลและตัดสินใจอย่างมีหลักการ
- การปรับตัว: ช่วยให้ระบบ AI ปรับตัวเข้ากับสภาพแวดล้อมใหม่และเงื่อนไขที่เปลี่ยนแปลงไป
- การรับรู้: ปรับปรุงความแม่นยำของระบบ AI ในการจดจำและตีความข้อมูลจากสภาพแวดล้อมของตน

### เมตาคอกนิชันคืออะไร?

เมตาคอกนิชัน หรือ “การคิดเกี่ยวกับการคิด” เป็นกระบวนการทางปัญญาขั้นสูงที่เกี่ยวข้องกับการตระหนักรู้และการกำกับดูแลกระบวนการทางปัญญาของตนเอง ในแวดวง AI เมตาคอกนิชันช่วยให้เอเจนต์ประเมินและปรับกลยุทธ์และการกระทำของตน ซึ่งนำไปสู่ความสามารถในการแก้ปัญหาและการตัดสินใจที่ดีขึ้น เมื่อเข้าใจเมตาคอกนิชัน คุณจะออกแบบเอเจนต์ AI ที่ไม่เพียงฉลาดขึ้น แต่ยังปรับตัวได้ดีและมีประสิทธิภาพยิ่งขึ้นด้วย หากเป็นเมตาคอกนิชันอย่างแท้จริง คุณจะเห็น AI ให้เหตุผลเกี่ยวกับกระบวนการให้เหตุผลของตนเองอย่างชัดเจน

ตัวอย่าง: “ฉันให้ความสำคัญกับเที่ยวบินราคาถูกกว่าเพราะ… ฉันอาจพลาดเที่ยวบินตรงไป งั้นขอตรวจสอบอีกครั้ง”
จดจำว่าเลือกเส้นทางใดและเพราะเหตุใด
- สังเกตว่าตนทำผิดพลาดเพราะพึ่งพาความชอบของผู้ใช้จากครั้งก่อนมากเกินไป จึงปรับกลยุทธ์การตัดสินใจ ไม่ใช่แค่คำแนะนำสุดท้าย
- วินิจฉัยรูปแบบ เช่น “เมื่อใดก็ตามที่เห็นผู้ใช้พูดว่า ‘คนแน่นเกินไป’ ฉันไม่ควรแค่ตัดสถานที่ท่องเที่ยวบางแห่งออก แต่ควรทบทวนด้วยว่าวิธีเลือก ‘สถานที่ท่องเที่ยวยอดนิยม’ ของฉันมีข้อบกพร่อง หากฉันจัดอันดับตามความนิยมเสมอ”

### ความสำคัญของเมตาคอกนิชันในเอเจนต์ AI

เมตาคอกนิชันมีบทบาทสำคัญในการออกแบบเอเจนต์ AI ด้วยเหตุผลหลายประการ:

![ความสำคัญของเมตาคอกนิชัน](../../../translated_images/th/importance-of-metacognition.b381afe9aae352f7.webp)

- การทบทวนตนเอง: เอเจนต์สามารถประเมินประสิทธิภาพของตนเองและระบุจุดที่ควรปรับปรุง
- ความสามารถในการปรับตัว: เอเจนต์สามารถปรับเปลี่ยนกลยุทธ์ตามประสบการณ์ที่ผ่านมาและสภาพแวดล้อมที่เปลี่ยนแปลงไป
- การแก้ไขข้อผิดพลาด: เอเจนต์สามารถตรวจจับและแก้ไขข้อผิดพลาดได้โดยอัตโนมัติ ซึ่งนำไปสู่ผลลัพธ์ที่แม่นยำยิ่งขึ้น
- การจัดการทรัพยากร: เอเจนต์สามารถใช้ทรัพยากร เช่น เวลาและพลังการประมวลผล ได้อย่างมีประสิทธิภาพสูงสุดด้วยการวางแผนและประเมินการกระทำของตน

## องค์ประกอบของเอเจนต์ AI

ก่อนจะลงลึกเรื่องกระบวนการเมตาคอกนิชัน สิ่งสำคัญคือต้องเข้าใจองค์ประกอบพื้นฐานของเอเจนต์ AI โดยทั่วไปเอเจนต์ AI ประกอบด้วย:

- บุคลิก: ลักษณะนิสัยและคุณสมบัติของเอเจนต์ ซึ่งกำหนดวิธีที่เอเจนต์โต้ตอบกับผู้ใช้
- เครื่องมือ: ความสามารถและฟังก์ชันที่เอเจนต์ทำได้
- ทักษะ: ความรู้และความเชี่ยวชาญที่เอเจนต์มี

องค์ประกอบเหล่านี้ทำงานร่วมกันเพื่อสร้าง “หน่วยความเชี่ยวชาญ” ที่สามารถทำงานเฉพาะอย่างได้

**ตัวอย่าง**:
ลองนึกถึงตัวแทนท่องเที่ยว ซึ่งเป็นบริการเอเจนต์ที่ไม่เพียงวางแผนวันหยุดให้คุณ แต่ยังปรับเส้นทางตามข้อมูลแบบเรียลไทม์และประสบการณ์การเดินทางของลูกค้าในอดีตอีกด้วย

### ตัวอย่าง: เมตาคอกนิชันในบริการตัวแทนท่องเที่ยว

ลองนึกภาพว่าคุณกำลังออกแบบบริการตัวแทนท่องเที่ยวที่ขับเคลื่อนด้วย AI เอเจนต์นี้ “Travel Agent” ช่วยผู้ใช้วางแผนวันหยุดพักผ่อน หากต้องการใส่เมตาคอกนิชันเข้าไป ตัวแทนท่องเที่ยวจำเป็นต้องประเมินและปรับการกระทำของตนโดยอาศัยการตระหนักรู้ในตนเองและประสบการณ์ที่ผ่านมา เมตาคอกนิชันอาจมีบทบาทดังนี้:

#### งานปัจจุบัน

งานปัจจุบันคือช่วยผู้ใช้วางแผนเดินทางไปปารีส

#### ขั้นตอนการทำงานให้สำเร็จ

1. **รวบรวมความชอบของผู้ใช้**: สอบถามผู้ใช้เกี่ยวกับวันเดินทาง งบประมาณ ความสนใจ (เช่น พิพิธภัณฑ์ อาหาร การช้อปปิ้ง) และข้อกำหนดเฉพาะต่างๆ
2. **ค้นหาข้อมูล**: ค้นหาตัวเลือกเที่ยวบิน ที่พัก สถานที่ท่องเที่ยว และร้านอาหารที่ตรงกับความชอบของผู้ใช้
3. **สร้างคำแนะนำ**: จัดทำแผนการเดินทางเฉพาะบุคคล ซึ่งมีรายละเอียดเที่ยวบิน การจองโรงแรม และกิจกรรมที่แนะนำ
4. **ปรับตามความคิดเห็น**: ขอความคิดเห็นจากผู้ใช้เกี่ยวกับคำแนะนำ แล้วปรับเปลี่ยนตามความจำเป็น

#### ทรัพยากรที่จำเป็น

- การเข้าถึงฐานข้อมูลการจองเที่ยวบินและโรงแรม
- ข้อมูลเกี่ยวกับสถานที่ท่องเที่ยวและร้านอาหารในปารีส
- ข้อมูลความคิดเห็นของผู้ใช้จากการโต้ตอบครั้งก่อน

#### ประสบการณ์และการทบทวนตนเอง

Travel Agent ใช้เมตาคอกนิชันเพื่อประเมินประสิทธิภาพของตนและเรียนรู้จากประสบการณ์ที่ผ่านมา ตัวอย่างเช่น:

1. **วิเคราะห์ความคิดเห็นของผู้ใช้**: Travel Agent ตรวจสอบความคิดเห็นของผู้ใช้เพื่อพิจารณาว่าคำแนะนำใดได้รับการตอบรับที่ดีและคำแนะนำใดไม่ได้รับการตอบรับ จากนั้นปรับคำแนะนำในอนาคตให้เหมาะสม
2. **ความสามารถในการปรับตัว**: หากผู้ใช้เคยกล่าวว่าไม่ชอบสถานที่ที่มีคนพลุกพล่าน ในอนาคต Travel Agent จะหลีกเลี่ยงการแนะนำสถานที่ท่องเที่ยวยอดนิยมในช่วงเวลาเร่งด่วน
3. **การแก้ไขข้อผิดพลาด**: หาก Travel Agent เคยทำผิดพลาดในการจอง เช่น แนะนำโรงแรมที่มีผู้จองเต็มแล้ว ก็จะเรียนรู้ให้ตรวจสอบห้องว่างอย่างละเอียดรอบคอบยิ่งขึ้นก่อนให้คำแนะนำ

#### ตัวอย่างเชิงปฏิบัติสำหรับนักพัฒนา

นี่คือตัวอย่างแบบง่ายๆ ว่าโค้ดของ Travel Agent อาจมีหน้าตาอย่างไรเมื่อใส่เมตาคอกนิชันเข้าไป:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### เหตุใดเมตาคอกนิชันจึงสำคัญ

- **การทบทวนตนเอง**: เอเจนต์สามารถวิเคราะห์ประสิทธิภาพของตนและระบุจุดที่ควรปรับปรุง
- **ความสามารถในการปรับตัว**: เอเจนต์สามารถปรับเปลี่ยนกลยุทธ์ตามความคิดเห็นและเงื่อนไขที่เปลี่ยนแปลงไป
- **การแก้ไขข้อผิดพลาด**: เอเจนต์สามารถตรวจจับและแก้ไขข้อผิดพลาดได้โดยอัตโนมัติ
- **การจัดการทรัพยากร**: เอเจนต์สามารถใช้ทรัพยากร เช่น เวลาและพลังการประมวลผล ได้อย่างมีประสิทธิภาพสูงสุด

ด้วยการนำเมตาคอกนิชันมาใช้ Travel Agent จะให้คำแนะนำการเดินทางที่เหมาะกับแต่ละบุคคลและแม่นยำยิ่งขึ้น ซึ่งช่วยยกระดับประสบการณ์โดยรวมของผู้ใช้

---

## 2. การวางแผนในเอเจนต์

การวางแผนเป็นองค์ประกอบสำคัญของพฤติกรรมเอเจนต์ AI โดยเกี่ยวข้องกับการกำหนดขั้นตอนที่จำเป็นเพื่อให้บรรลุเป้าหมาย โดยพิจารณาสถานะปัจจุบัน ทรัพยากร และอุปสรรคที่อาจเกิดขึ้น

### องค์ประกอบของการวางแผน

- **งานปัจจุบัน**: กำหนดงานให้ชัดเจน
- **ขั้นตอนการทำงานให้สำเร็จ**: แบ่งงานออกเป็นขั้นตอนย่อยที่จัดการได้
- **ทรัพยากรที่จำเป็น**: ระบุทรัพยากรที่จำเป็น
- **ประสบการณ์**: ใช้ประสบการณ์ที่ผ่านมาเป็นข้อมูลประกอบการวางแผน

**ตัวอย่าง**:
ต่อไปนี้คือขั้นตอนที่ Travel Agent ต้องทำเพื่อช่วยผู้ใช้วางแผนการเดินทางได้อย่างมีประสิทธิภาพ:

### ขั้นตอนสำหรับ Travel Agent

1. **รวบรวมความชอบของผู้ใช้**
   - ขอรายละเอียดจากผู้ใช้เกี่ยวกับวันเดินทาง งบประมาณ ความสนใจ และข้อกำหนดเฉพาะต่างๆ
   - ตัวอย่าง: “คุณวางแผนจะเดินทางเมื่อไร?” “งบประมาณของคุณอยู่ในช่วงใด?” “คุณชอบทำกิจกรรมอะไรในช่วงวันหยุด?”

2. **ค้นหาข้อมูล**
   - ค้นหาตัวเลือกการเดินทางที่เกี่ยวข้องตามความชอบของผู้ใช้
   - **เที่ยวบิน**: มองหาเที่ยวบินที่ยังมีให้บริการและอยู่ในงบประมาณของผู้ใช้ รวมถึงตรงกับวันเดินทางที่ต้องการ
   - **ที่พัก**: ค้นหาโรงแรมหรือที่พักให้เช่าที่ตรงกับความต้องการของผู้ใช้ในด้านทำเล ราคา และสิ่งอำนวยความสะดวก
   - **สถานที่ท่องเที่ยวและร้านอาหาร**: ระบุสถานที่ท่องเที่ยว กิจกรรม และตัวเลือกร้านอาหารยอดนิยมที่สอดคล้องกับความสนใจของผู้ใช้

3. **สร้างคำแนะนำ**
   - รวบรวมข้อมูลที่ค้นหาได้มาเป็นแผนการเดินทางเฉพาะบุคคล
   - ให้รายละเอียดต่างๆ เช่น ตัวเลือกเที่ยวบิน การจองโรงแรม และกิจกรรมที่แนะนำ พร้อมปรับคำแนะนำให้ตรงกับความชอบของผู้ใช้

4. **นำเสนอแผนการเดินทางให้ผู้ใช้**
   - แชร์แผนการเดินทางที่เสนอให้ผู้ใช้ตรวจสอบ
   - ตัวอย่าง: “นี่คือแผนการเดินทางที่แนะนำสำหรับทริปไปปารีสของคุณ มีรายละเอียดเที่ยวบิน การจองโรงแรม และรายการกิจกรรมกับร้านอาหารที่แนะนำ บอกให้ฉันรู้ได้เลยว่าคุณคิดอย่างไร!”

5. **รวบรวมความคิดเห็น**
   - ขอความคิดเห็นจากผู้ใช้เกี่ยวกับแผนการเดินทางที่เสนอ
   - ตัวอย่าง: “คุณชอบตัวเลือกเที่ยวบินไหม?” “โรงแรมเหมาะกับความต้องการของคุณหรือไม่?” “มีกิจกรรมใดที่คุณอยากเพิ่มหรือตัดออกไหม?”

6. **ปรับตามความคิดเห็น**
   - ปรับแผนการเดินทางตามความคิดเห็นของผู้ใช้
   - เปลี่ยนแปลงคำแนะนำเกี่ยวกับเที่ยวบิน ที่พัก และกิจกรรมตามความจำเป็น เพื่อให้ตรงกับความชอบของผู้ใช้มากขึ้น

7. **ยืนยันขั้นสุดท้าย**
   - นำเสนอแผนการเดินทางฉบับปรับปรุงให้ผู้ใช้ยืนยันขั้นสุดท้าย
   - ตัวอย่าง: “ฉันปรับแผนตามความคิดเห็นของคุณแล้ว นี่คือแผนการเดินทางฉบับปรับปรุง ทุกอย่างดูเรียบร้อยดีไหม?”

8. **จองและยืนยันการจอง**
   - เมื่อผู้ใช้อนุมัติแผนการเดินทางแล้ว ให้ดำเนินการจองเที่ยวบิน ที่พัก และกิจกรรมที่วางแผนไว้ล่วงหน้า
   - ส่งรายละเอียดการยืนยันให้ผู้ใช้

9. **ให้การสนับสนุนอย่างต่อเนื่อง**
   - พร้อมช่วยเหลือผู้ใช้หากมีการเปลี่ยนแปลงหรือคำขอเพิ่มเติมก่อนและระหว่างการเดินทาง
   - ตัวอย่าง: “หากต้องการความช่วยเหลือเพิ่มเติมระหว่างเดินทาง ติดต่อฉันได้ทุกเมื่อเลย!”

### ตัวอย่างการโต้ตอบ

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. ระบบ Corrective RAG

ก่อนอื่น มาเริ่มด้วยการทำความเข้าใจความแตกต่างระหว่างเครื่องมือ RAG กับการโหลดบริบทล่วงหน้า

![RAG เทียบกับการโหลดบริบท](../../../translated_images/th/rag-vs-context.9eae588520c00921.webp)

### การสร้างข้อความเสริมด้วยการดึงข้อมูล (RAG)

RAG ผสานระบบดึงข้อมูลเข้ากับโมเดลสร้างข้อความ เมื่อมีการส่งคำถาม ระบบดึงข้อมูลจะค้นเอกสารหรือข้อมูลที่เกี่ยวข้องจากแหล่งข้อมูลภายนอก และนำข้อมูลที่ดึงมาได้ไปเสริมข้อมูลป้อนเข้าโมเดลสร้างข้อความ ซึ่งช่วยให้โมเดลสร้างคำตอบที่แม่นยำและเกี่ยวข้องกับบริบทมากขึ้น

ในระบบ RAG เอเจนต์จะดึงข้อมูลที่เกี่ยวข้องจากฐานความรู้และนำไปใช้สร้างคำตอบหรือการกระทำที่เหมาะสม

### แนวทาง Corrective RAG

แนวทาง Corrective RAG มุ่งเน้นการใช้เทคนิค RAG เพื่อแก้ไขข้อผิดพลาดและปรับปรุงความแม่นยำของเอเจนต์ AI ซึ่งประกอบด้วย:

1. **เทคนิคการเขียนพรอมป์ต์**: ใช้พรอมป์ต์เฉพาะเพื่อชี้แนะแนวทางให้เอเจนต์ดึงข้อมูลที่เกี่ยวข้อง
2. **เครื่องมือ**: นำอัลกอริทึมและกลไกมาใช้เพื่อให้เอเจนต์ประเมินความเกี่ยวข้องของข้อมูลที่ดึงมาได้และสร้างคำตอบที่แม่นยำ
3. **การประเมินผล**: ประเมินประสิทธิภาพของเอเจนต์อย่างต่อเนื่องและปรับเปลี่ยนเพื่อเพิ่มความแม่นยำและประสิทธิภาพ

#### ตัวอย่าง: Corrective RAG ในเอเจนต์ค้นหา

ลองพิจารณาเอเจนต์ค้นหาที่ดึงข้อมูลจากเว็บเพื่อตอบคำถามของผู้ใช้ แนวทาง Corrective RAG อาจประกอบด้วย:

1. **เทคนิคการเขียนพรอมป์ต์**: สร้างคำค้นหาตามข้อมูลที่ผู้ใช้ป้อน
2. **เครื่องมือ**: ใช้อัลกอริทึมการประมวลผลภาษาธรรมชาติและการเรียนรู้ของเครื่องเพื่อจัดอันดับและกรองผลการค้นหา
3. **การประเมินผล**: วิเคราะห์ความคิดเห็นของผู้ใช้เพื่อระบุและแก้ไขข้อมูลที่ไม่ถูกต้องในข้อมูลที่ดึงมา

### Corrective RAG ใน Travel Agent

Corrective RAG (การสร้างข้อความเสริมด้วยการดึงข้อมูล) ช่วยเพิ่มความสามารถของ AI ในการดึงและสร้างข้อมูล พร้อมแก้ไขความคลาดเคลื่อนต่างๆ มาดูกันว่า Travel Agent จะใช้แนวทาง Corrective RAG เพื่อให้คำแนะนำการเดินทางที่แม่นยำและเกี่ยวข้องยิ่งขึ้นได้อย่างไร

ซึ่งประกอบด้วย:

- **เทคนิคการเขียนพรอมป์ต์:** ใช้พรอมป์ต์เฉพาะเพื่อชี้แนะแนวทางให้เอเจนต์ดึงข้อมูลที่เกี่ยวข้อง
- **เครื่องมือ:** นำอัลกอริทึมและกลไกมาใช้เพื่อให้เอเจนต์ประเมินความเกี่ยวข้องของข้อมูลที่ดึงมาได้และสร้างคำตอบที่แม่นยำ
- **การประเมินผล:** ประเมินประสิทธิภาพของเอเจนต์อย่างต่อเนื่องและปรับเปลี่ยนเพื่อเพิ่มความแม่นยำและประสิทธิภาพ

#### ขั้นตอนการนำ Corrective RAG มาใช้ใน Travel Agent

1. **การโต้ตอบเบื้องต้นกับผู้ใช้**
   - Travel Agent รวบรวมความชอบเบื้องต้นจากผู้ใช้ เช่น จุดหมายปลายทาง วันเดินทาง งบประมาณ และความสนใจ
   - ตัวอย่าง:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **การดึงข้อมูล**
   - Travel Agent ดึงข้อมูลเกี่ยวกับเที่ยวบิน ที่พัก สถานที่ท่องเที่ยว และร้านอาหารตามความชอบของผู้ใช้
   - ตัวอย่าง:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **การสร้างคำแนะนำเบื้องต้น**
   - Travel Agent ใช้ข้อมูลที่ดึงมาได้เพื่อสร้างแผนการเดินทางเฉพาะบุคคล
   - ตัวอย่าง:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **การรวบรวมความคิดเห็นจากผู้ใช้**
   - Travel Agent ขอความคิดเห็นจากผู้ใช้เกี่ยวกับคำแนะนำเบื้องต้น
   - ตัวอย่าง:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **กระบวนการ Corrective RAG**
   - **เทคนิคการเขียนพรอมป์ต์**: Travel Agent สร้างคำค้นหาใหม่ตามความคิดเห็นของผู้ใช้
     - ตัวอย่าง:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **เครื่องมือ**: Travel Agent ใช้อัลกอริทึมเพื่อจัดอันดับและกรองผลการค้นหาใหม่ โดยเน้นความเกี่ยวข้องตามความคิดเห็นของผู้ใช้
     - ตัวอย่าง:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **การประเมินผล**: Travel Agent ประเมินความเกี่ยวข้องและความแม่นยำของคำแนะนำอย่างต่อเนื่อง โดยวิเคราะห์ความคิดเห็นของผู้ใช้และปรับเปลี่ยนตามความจำเป็น
     - ตัวอย่าง:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### ตัวอย่างเชิงปฏิบัติ

นี่คือตัวอย่างโค้ด Python แบบง่ายๆ ที่นำแนวทาง Corrective RAG มาใช้ใน Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### โหลดบริบทล่วงหน้า

การโหลดบริบทล่วงหน้าคือการโหลดบริบทหรือข้อมูลพื้นหลังที่เกี่ยวข้องเข้าสู่โมเดลก่อนประมวลผลคำค้น ซึ่งหมายความว่าโมเดลสามารถเข้าถึงข้อมูลนี้ได้ตั้งแต่เริ่มต้น ซึ่งอาจช่วยให้โมเดลสร้างคำตอบที่มีข้อมูลประกอบมากขึ้นโดยไม่จำเป็นต้องดึงข้อมูลเพิ่มเติมระหว่างกระบวนการ

ตัวอย่างแบบง่ายต่อไปนี้แสดงให้เห็นว่าการโหลดบริบทล่วงหน้าอาจมีหน้าตาอย่างไรสำหรับแอปพลิเคชันตัวแทนท่องเที่ยวใน Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### คำอธิบาย

1. **การเริ่มต้น (`__init__` เมธอด)**: คลาส `TravelAgent` โหลดพจนานุกรมที่มีข้อมูลเกี่ยวกับจุดหมายปลายทางยอดนิยม เช่น ปารีส โตเกียว นิวยอร์ก และซิดนีย์ ไว้ล่วงหน้า พจนานุกรมนี้มีรายละเอียดต่าง ๆ เช่น ประเทศ สกุลเงิน ภาษา และสถานที่ท่องเที่ยวสำคัญของแต่ละจุดหมายปลายทาง

2. **การดึงข้อมูล (`get_destination_info` เมธอด)**: เมื่อผู้ใช้ค้นหาเกี่ยวกับจุดหมายปลายทางที่เฉพาะเจาะจง เมธอด `get_destination_info` จะดึงข้อมูลที่เกี่ยวข้องจากพจนานุกรมบริบทที่โหลดไว้ล่วงหน้า

การโหลดบริบทไว้ล่วงหน้าช่วยให้แอปพลิเคชันตัวแทนท่องเที่ยวตอบคำถามของผู้ใช้ได้อย่างรวดเร็ว โดยไม่ต้องดึงข้อมูลนี้จากแหล่งภายนอกแบบเรียลไทม์ จึงทำให้แอปพลิเคชันมีประสิทธิภาพและตอบสนองได้ดียิ่งขึ้น

### ตั้งต้นแผนด้วยเป้าหมายก่อนปรับปรุงซ้ำ

การตั้งต้นแผนด้วยเป้าหมายคือการเริ่มต้นโดยมีวัตถุประสงค์หรือผลลัพธ์เป้าหมายที่ชัดเจนอยู่ในใจ การกำหนดเป้าหมายนี้ไว้ตั้งแต่แรกช่วยให้โมเดลใช้เป้าหมายดังกล่าวเป็นหลักนำทางตลอดกระบวนการปรับปรุงซ้ำ วิธีนี้ช่วยให้มั่นใจได้ว่าแต่ละรอบจะเข้าใกล้ผลลัพธ์ที่ต้องการมากขึ้น ทำให้กระบวนการมีประสิทธิภาพและมุ่งเน้นยิ่งขึ้น

ต่อไปนี้คือตัวอย่างวิธีตั้งต้นแผนการเดินทางโดยมีเป้าหมายก่อนปรับปรุงซ้ำ สำหรับตัวแทนท่องเที่ยวใน Python:

### สถานการณ์

ตัวแทนท่องเที่ยวต้องการวางแผนวันหยุดที่ปรับให้เหมาะกับลูกค้า เป้าหมายคือสร้างกำหนดการเดินทางที่เพิ่มความพึงพอใจของลูกค้าให้มากที่สุด โดยอิงตามความชอบและงบประมาณของลูกค้า

### ขั้นตอน

1. กำหนดความชอบและงบประมาณของลูกค้า
2. ตั้งต้นแผนแรกโดยอิงตามความชอบเหล่านี้
3. ปรับปรุงแผนซ้ำเพื่อเพิ่มความพึงพอใจของลูกค้าให้มากที่สุด

#### โค้ด Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### คำอธิบายโค้ด

1. **การเริ่มต้น (`__init__` เมธอด)**: คลาส `TravelAgent` เริ่มต้นด้วยรายการจุดหมายปลายทางที่เป็นไปได้ ซึ่งแต่ละรายการมีแอตทริบิวต์ เช่น ชื่อ ค่าใช้จ่าย และประเภทกิจกรรม

2. **การตั้งต้นแผน (`bootstrap_plan` เมธอด)**: เมธอดนี้สร้างแผนการเดินทางเริ่มต้นโดยอิงตามความชอบและงบประมาณของลูกค้า โดยวนดูรายการจุดหมายปลายทางและเพิ่มลงในแผน หากตรงกับความชอบของลูกค้าและอยู่ในงบประมาณ

3. **การตรวจสอบความตรงกับความชอบ (`match_preferences` เมธอด)**: เมธอดนี้ตรวจสอบว่าจุดหมายปลายทางตรงกับความชอบของลูกค้าหรือไม่

4. **การปรับปรุงแผนซ้ำ (`iterate_plan` เมธอด)**: เมธอดนี้ปรับปรุงแผนเริ่มต้นโดยพยายามแทนที่จุดหมายปลายทางแต่ละแห่งในแผนด้วยตัวเลือกที่ตรงกว่า โดยพิจารณาความชอบและข้อจำกัดด้านงบประมาณของลูกค้า

5. **การคำนวณค่าใช้จ่าย (`calculate_cost` เมธอด)**: เมธอดนี้คำนวณค่าใช้จ่ายรวมของแผนปัจจุบัน รวมถึงจุดหมายปลายทางใหม่ที่อาจเพิ่มเข้ามา

#### ตัวอย่างการใช้งาน

- **แผนเริ่มต้น**: ตัวแทนท่องเที่ยวสร้างแผนเริ่มต้นโดยอิงตามความชอบในการเที่ยวชมสถานที่ของลูกค้าและงบประมาณ 2000 ดอลลาร์
- **แผนที่ปรับปรุงแล้ว**: ตัวแทนท่องเที่ยวปรับปรุงแผนซ้ำ เพื่อให้สอดคล้องกับความชอบและงบประมาณของลูกค้าให้มากที่สุด

การตั้งต้นแผนด้วยเป้าหมายที่ชัดเจน (เช่น เพิ่มความพึงพอใจของลูกค้าให้มากที่สุด) แล้วปรับปรุงแผนซ้ำ จะช่วยให้ตัวแทนท่องเที่ยวสร้างกำหนดการเดินทางที่ปรับให้เหมาะกับลูกค้าและได้รับการปรับให้เหมาะสม วิธีนี้ช่วยให้มั่นใจได้ว่าแผนการเดินทางสอดคล้องกับความชอบและงบประมาณของลูกค้าตั้งแต่ต้น และดีขึ้นในแต่ละรอบของการปรับปรุง

### ใช้ประโยชน์จาก LLM ในการจัดอันดับใหม่และให้คะแนน

โมเดลภาษาขนาดใหญ่ (LLM) สามารถใช้จัดอันดับใหม่และให้คะแนนได้โดยประเมินความเกี่ยวข้องและคุณภาพของเอกสารที่ดึงมา หรือคำตอบที่สร้างขึ้น วิธีการทำงานมีดังนี้:

**การดึงข้อมูล:** ขั้นตอนการดึงข้อมูลเริ่มต้นจะค้นหาเอกสารหรือคำตอบที่เป็นไปได้จำนวนหนึ่งตามคำค้น

**การจัดอันดับใหม่:** LLM จะประเมินตัวเลือกเหล่านี้และจัดอันดับใหม่ตามความเกี่ยวข้องและคุณภาพ ขั้นตอนนี้ช่วยให้มั่นใจได้ว่าข้อมูลที่เกี่ยวข้องและมีคุณภาพสูงที่สุดจะแสดงก่อน

**การให้คะแนน:** LLM จะกำหนดคะแนนให้กับตัวเลือกแต่ละรายการ ซึ่งสะท้อนถึงความเกี่ยวข้องและคุณภาพของรายการนั้น วิธีนี้ช่วยในการเลือกคำตอบหรือเอกสารที่ดีที่สุดสำหรับผู้ใช้

การใช้ LLM เพื่อจัดอันดับใหม่และให้คะแนนช่วยให้ระบบสามารถนำเสนอข้อมูลที่แม่นยำและเกี่ยวข้องกับบริบทมากขึ้น ซึ่งช่วยยกระดับประสบการณ์โดยรวมของผู้ใช้

ต่อไปนี้คือตัวอย่างวิธีที่ตัวแทนท่องเที่ยวอาจใช้โมเดลภาษาขนาดใหญ่ (LLM) เพื่อจัดอันดับใหม่และให้คะแนนจุดหมายปลายทางตามความชอบของผู้ใช้ใน Python:

#### สถานการณ์ - การเดินทางตามความชอบ

ตัวแทนท่องเที่ยวต้องการแนะนำจุดหมายปลายทางที่ดีที่สุดให้กับลูกค้าโดยอิงตามความชอบของลูกค้า LLM จะช่วยจัดอันดับใหม่และให้คะแนนจุดหมายปลายทาง เพื่อให้แน่ใจว่าตัวเลือกที่เกี่ยวข้องที่สุดจะแสดงขึ้นมา

#### ขั้นตอน:

1. รวบรวมความชอบของผู้ใช้
2. ดึงรายการจุดหมายปลายทางที่เป็นไปได้
3. ใช้ LLM จัดอันดับใหม่และให้คะแนนจุดหมายปลายทางตามความชอบของผู้ใช้

ต่อไปนี้คือวิธีปรับตัวอย่างก่อนหน้าให้ใช้ Azure OpenAI Services:

#### ข้อกำหนด

1. คุณต้องมีการสมัครใช้งาน Azure
2. สร้างทรัพยากร Azure OpenAI และรับคีย์ API ของคุณ

#### ตัวอย่างโค้ด Python

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### คำอธิบายโค้ด - Preference Booker

1. **การเริ่มต้น**: คลาส `TravelAgent` เริ่มต้นด้วยรายการจุดหมายปลายทางที่เป็นไปได้ ซึ่งแต่ละรายการมีแอตทริบิวต์ เช่น ชื่อและคำอธิบาย

2. **การรับคำแนะนำ (`get_recommendations` เมธอด)**: เมธอดนี้สร้างพรอมป์ต์สำหรับบริการ Azure OpenAI โดยอิงตามความชอบของผู้ใช้ และส่งคำขอ HTTP POST ไปยัง Azure OpenAI API เพื่อรับจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

3. **การสร้างพรอมป์ต์ (`generate_prompt` เมธอด)**: เมธอดนี้สร้างพรอมป์ต์สำหรับ Azure OpenAI โดยระบุความชอบของผู้ใช้และรายการจุดหมายปลายทาง พรอมป์ต์จะชี้นำโมเดลให้จัดอันดับใหม่และให้คะแนนจุดหมายปลายทางตามความชอบที่ระบุ

4. **การเรียก API**: ไลบรารี `requests` ใช้ส่งคำขอ HTTP POST ไปยังปลายทาง Azure OpenAI API การตอบกลับจะมีจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

5. **ตัวอย่างการใช้งาน**: ตัวแทนท่องเที่ยวรวบรวมความชอบของผู้ใช้ (เช่น ความสนใจในการเที่ยวชมสถานที่และวัฒนธรรมที่หลากหลาย) และใช้บริการ Azure OpenAI เพื่อรับคำแนะนำเกี่ยวกับจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

อย่าลืมแทนที่ `your_azure_openai_api_key` ด้วยคีย์ Azure OpenAI API จริงของคุณ และแทนที่ `https://your-endpoint.com/...` ด้วย URL ปลายทางจริงของการติดตั้งใช้งาน Azure OpenAI ของคุณ

การใช้ LLM เพื่อจัดอันดับใหม่และให้คะแนนช่วยให้ตัวแทนท่องเที่ยวสามารถให้คำแนะนำการเดินทางที่ตรงกับความต้องการและเกี่ยวข้องกับลูกค้ามากขึ้น ซึ่งช่วยยกระดับประสบการณ์โดยรวมของลูกค้า

### RAG: เทคนิคการพรอมป์ต์เทียบกับเครื่องมือ

Retrieval-Augmented Generation (RAG) สามารถเป็นได้ทั้งเทคนิคการพรอมป์ต์และเครื่องมือในการพัฒนาตัวแทน AI การทำความเข้าใจความแตกต่างระหว่างสองสิ่งนี้จะช่วยให้คุณใช้ RAG ในโครงการต่าง ๆ ได้อย่างมีประสิทธิภาพยิ่งขึ้น

#### RAG ในฐานะเทคนิคการพรอมป์ต์

**คืออะไร?**

- ในฐานะเทคนิคการพรอมป์ต์ RAG คือการสร้างคำค้นหรือพรอมป์ต์ที่เฉพาะเจาะจง เพื่อชี้นำการดึงข้อมูลที่เกี่ยวข้องจากคลังข้อมูลขนาดใหญ่หรือฐานข้อมูล จากนั้นข้อมูลนี้จะถูกนำไปใช้สร้างคำตอบหรือดำเนินการ

**วิธีการทำงาน:**

1. **สร้างพรอมป์ต์**: สร้างพรอมป์ต์หรือคำค้นที่มีโครงสร้างดี โดยอิงตามงานที่ต้องทำหรือข้อมูลที่ผู้ใช้ป้อน
2. **ดึงข้อมูล**: ใช้พรอมป์ต์ค้นหาข้อมูลที่เกี่ยวข้องจากฐานความรู้หรือชุดข้อมูลที่มีอยู่แล้ว
3. **สร้างคำตอบ**: ผสานข้อมูลที่ดึงมาเข้ากับโมเดล AI เชิงกำเนิด เพื่อสร้างคำตอบที่ครอบคลุมและสอดคล้องกัน

**ตัวอย่างในตัวแทนท่องเที่ยว**:

- ข้อมูลจากผู้ใช้: "ฉันอยากไปเที่ยวพิพิธภัณฑ์ในปารีส"
- พรอมป์ต์: "ค้นหาพิพิธภัณฑ์ชั้นนำในปารีส"
- ข้อมูลที่ดึงมา: รายละเอียดเกี่ยวกับพิพิธภัณฑ์ลูฟวร์ Musée d'Orsay เป็นต้น
- คำตอบที่สร้างขึ้น: "ต่อไปนี้คือพิพิธภัณฑ์ชั้นนำบางแห่งในปารีส: พิพิธภัณฑ์ลูฟวร์ Musée d'Orsay และ Centre Pompidou"

#### RAG ในฐานะเครื่องมือ

**คืออะไร?**

- ในฐานะเครื่องมือ RAG คือระบบแบบผสานรวมที่ทำให้กระบวนการดึงข้อมูลและสร้างเนื้อหาเป็นไปโดยอัตโนมัติ ช่วยให้นักพัฒนานำฟังก์ชัน AI ที่ซับซ้อนไปใช้งานได้ง่ายขึ้น โดยไม่ต้องสร้างพรอมป์ต์สำหรับแต่ละคำค้นด้วยตนเอง

**วิธีการทำงาน:**

1. **การผสานรวม**: ผสาน RAG เข้ากับสถาปัตยกรรมของตัวแทน AI เพื่อให้จัดการงานดึงข้อมูลและสร้างเนื้อหาได้โดยอัตโนมัติ
2. **ระบบอัตโนมัติ**: เครื่องมือจัดการกระบวนการทั้งหมด ตั้งแต่รับข้อมูลจากผู้ใช้ไปจนถึงสร้างคำตอบสุดท้าย โดยไม่ต้องใช้พรอมป์ต์ที่ระบุไว้อย่างชัดเจนสำหรับแต่ละขั้นตอน
3. **ประสิทธิภาพ**: เพิ่มประสิทธิภาพการทำงานของตัวแทนด้วยการทำให้กระบวนการดึงข้อมูลและสร้างเนื้อหาคล่องตัวยิ่งขึ้น จึงสามารถตอบได้รวดเร็วและแม่นยำยิ่งขึ้น

**ตัวอย่างในตัวแทนท่องเที่ยว**:

- ข้อมูลจากผู้ใช้: "ฉันอยากไปเที่ยวพิพิธภัณฑ์ในปารีส"
- เครื่องมือ RAG: ดึงข้อมูลเกี่ยวกับพิพิธภัณฑ์และสร้างคำตอบโดยอัตโนมัติ
- คำตอบที่สร้างขึ้น: "ต่อไปนี้คือพิพิธภัณฑ์ชั้นนำบางแห่งในปารีส: พิพิธภัณฑ์ลูฟวร์ Musée d'Orsay และ Centre Pompidou"

### การเปรียบเทียบ

| ลักษณะ                 | เทคนิคการพรอมป์ต์                                        | เครื่องมือ                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ทำด้วยตนเองหรืออัตโนมัติ**| สร้างพรอมป์ต์ด้วยตนเองสำหรับแต่ละคำค้น               | กระบวนการดึงข้อมูลและสร้างเนื้อหาแบบอัตโนมัติ       |
| **การควบคุม**            | ควบคุมกระบวนการดึงข้อมูลได้มากกว่า             | ทำให้การดึงข้อมูลและการสร้างเนื้อหาคล่องตัวและเป็นอัตโนมัติ|
| **ความยืดหยุ่น**        | ปรับแต่งพรอมป์ต์ให้ตรงกับความต้องการเฉพาะได้      | มีประสิทธิภาพมากกว่าสำหรับการใช้งานในวงกว้าง       |
| **ความซับซ้อน**         | ต้องสร้างและปรับแต่งพรอมป์ต์                  | ผสานรวมเข้ากับสถาปัตยกรรมของตัวแทน AI ได้ง่ายกว่า |

### ตัวอย่างการใช้งานจริง

**ตัวอย่างเทคนิคการพรอมป์ต์:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**ตัวอย่างเครื่องมือ:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### การประเมินความเกี่ยวข้อง

การประเมินความเกี่ยวข้องเป็นส่วนสำคัญของประสิทธิภาพตัวแทน AI ช่วยให้มั่นใจได้ว่าข้อมูลที่ตัวแทนดึงมาและสร้างขึ้นนั้นเหมาะสม แม่นยำ และเป็นประโยชน์ต่อผู้ใช้ มาดูวิธีประเมินความเกี่ยวข้องในตัวแทน AI รวมถึงตัวอย่างและเทคนิคที่นำไปใช้ได้จริง

#### แนวคิดสำคัญในการประเมินความเกี่ยวข้อง

1. **การรับรู้บริบท**:
   - ตัวแทนต้องเข้าใจบริบทของคำค้นจากผู้ใช้ เพื่อดึงและสร้างข้อมูลที่เกี่ยวข้อง
   - ตัวอย่าง: หากผู้ใช้ถามว่า "ร้านอาหารที่ดีที่สุดในปารีส" ตัวแทนควรคำนึงถึงความชอบของผู้ใช้ เช่น ประเภทอาหารและงบประมาณ

2. **ความแม่นยำ**:
   - ข้อมูลที่ตัวแทนให้ควรถูกต้องตามข้อเท็จจริงและเป็นปัจจุบัน
   - ตัวอย่าง: แนะนำร้านอาหารที่เปิดให้บริการอยู่ในปัจจุบันและมีรีวิวดี แทนตัวเลือกที่ล้าสมัยหรือปิดไปแล้ว

3. **เจตนาของผู้ใช้**:
   - ตัวแทนควรอนุมานเจตนาของผู้ใช้ที่อยู่เบื้องหลังคำค้น เพื่อให้ข้อมูลที่เกี่ยวข้องที่สุด
   - ตัวอย่าง: หากผู้ใช้ถามหา "โรงแรมราคาประหยัด" ตัวแทนควรให้ความสำคัญกับตัวเลือกราคาย่อมเยา

4. **วงจรป้อนกลับ**:
   - การรวบรวมและวิเคราะห์ความคิดเห็นของผู้ใช้อย่างต่อเนื่องช่วยให้ตัวแทนปรับปรุงกระบวนการประเมินความเกี่ยวข้องได้
   - ตัวอย่าง: นำคะแนนและความคิดเห็นของผู้ใช้ที่มีต่อคำแนะนำก่อนหน้ามาใช้ เพื่อปรับปรุงคำตอบในอนาคต

#### เทคนิคที่นำไปใช้ได้จริงในการประเมินความเกี่ยวข้อง

1. **การให้คะแนนความเกี่ยวข้อง**:
   - กำหนดคะแนนความเกี่ยวข้องให้กับรายการที่ดึงมาแต่ละรายการ โดยพิจารณาว่าตรงกับคำค้นและความชอบของผู้ใช้มากน้อยเพียงใด
   - ตัวอย่าง:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **การกรองและจัดอันดับ**:
   - กรองรายการที่ไม่เกี่ยวข้องออก แล้วจัดอันดับรายการที่เหลือตามคะแนนความเกี่ยวข้อง
   - ตัวอย่าง:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **การประมวลผลภาษาธรรมชาติ (NLP)**:
   - ใช้เทคนิค NLP เพื่อทำความเข้าใจคำค้นของผู้ใช้และดึงข้อมูลที่เกี่ยวข้อง
   - ตัวอย่าง:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **การผสานความคิดเห็นของผู้ใช้**:
   - รวบรวมความคิดเห็นของผู้ใช้เกี่ยวกับคำแนะนำที่ให้ไป และนำไปปรับการประเมินความเกี่ยวข้องในอนาคต
   - ตัวอย่าง:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### ตัวอย่าง: การประเมินความเกี่ยวข้องในตัวแทนท่องเที่ยว

ต่อไปนี้คือตัวอย่างที่นำไปใช้ได้จริงซึ่งแสดงให้เห็นว่า Travel Agent สามารถประเมินความเกี่ยวข้องของคำแนะนำการเดินทางได้อย่างไร:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### ค้นหาตามเจตนา

การค้นหาตามเจตนาคือการทำความเข้าใจและตีความจุดประสงค์หรือเป้าหมายเบื้องหลังคำค้นของผู้ใช้ เพื่อนำไปดึงและสร้างข้อมูลที่เกี่ยวข้องและเป็นประโยชน์ที่สุด แนวทางนี้ไม่เพียงจับคู่คำสำคัญเท่านั้น แต่ยังมุ่งทำความเข้าใจความต้องการที่แท้จริงและบริบทของผู้ใช้ด้วย

#### แนวคิดสำคัญในการค้นหาตามเจตนา

1. **การทำความเข้าใจเจตนาของผู้ใช้**:
   - เจตนาของผู้ใช้แบ่งได้เป็นสามประเภทหลัก ได้แก่ การหาข้อมูล การนำทาง และการทำธุรกรรม
     - **เจตนาเพื่อหาข้อมูล**: ผู้ใช้ต้องการค้นหาข้อมูลเกี่ยวกับหัวข้อหนึ่ง (เช่น "พิพิธภัณฑ์ที่ดีที่สุดในปารีสมีที่ไหนบ้าง?")
     - **เจตนาเพื่อนำทาง**: ผู้ใช้ต้องการไปยังเว็บไซต์หรือหน้าเว็บที่เฉพาะเจาะจง (เช่น "เว็บไซต์ทางการของพิพิธภัณฑ์ลูฟวร์")
     - **เจตนาเพื่อทำธุรกรรม**: ผู้ใช้ต้องการทำธุรกรรม เช่น จองเที่ยวบินหรือซื้อสินค้า (เช่น "จองเที่ยวบินไปปารีส")

2. **การรับรู้บริบท**:
   - การวิเคราะห์บริบทของคำค้นจากผู้ใช้ช่วยระบุเจตนาของผู้ใช้ได้อย่างแม่นยำ ซึ่งรวมถึงการพิจารณาปฏิสัมพันธ์ก่อนหน้า ความชอบของผู้ใช้ และรายละเอียดเฉพาะของคำค้นปัจจุบัน

3. **การประมวลผลภาษาธรรมชาติ (NLP)**:
   - ใช้เทคนิค NLP เพื่อทำความเข้าใจและตีความคำค้นที่ผู้ใช้เขียนด้วยภาษาธรรมชาติ ซึ่งรวมถึงงานต่าง ๆ เช่น การรู้จำเอนทิตี การวิเคราะห์ความรู้สึก และการแยกวิเคราะห์คำค้น

4. **การปรับให้เหมาะกับผู้ใช้**:
   - การปรับผลการค้นหาให้เหมาะกับประวัติ ความชอบ และความคิดเห็นของผู้ใช้ ช่วยเพิ่มความเกี่ยวข้องของข้อมูลที่ดึงมา

#### ตัวอย่างการใช้งานจริง: การค้นหาตามเจตนาใน Travel Agent

ลองใช้ Travel Agent เป็นตัวอย่างเพื่อดูว่าสามารถนำการค้นหาตามเจตนาไปใช้งานได้อย่างไร

1. **การรวบรวมความต้องการของผู้ใช้**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **การทำความเข้าใจเจตนาของผู้ใช้**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **การรับรู้บริบท**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **การค้นหาและปรับแต่งผลลัพธ์ให้เหมาะกับผู้ใช้**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **ตัวอย่างการใช้งาน**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. การสร้างโค้ดในฐานะเครื่องมือ

เอเจนต์สร้างโค้ดใช้โมเดล AI เพื่อเขียนและเรียกใช้โค้ด แก้ปัญหาที่ซับซ้อนและทำงานต่าง ๆ โดยอัตโนมัติ

### เอเจนต์สร้างโค้ด

เอเจนต์สร้างโค้ดใช้โมเดล AI เชิงสร้างสรรค์เพื่อเขียนและเรียกใช้โค้ด เอเจนต์เหล่านี้สามารถแก้ปัญหาที่ซับซ้อน ทำงานต่าง ๆ โดยอัตโนมัติ และให้ข้อมูลเชิงลึกที่มีคุณค่า ด้วยการสร้างและเรียกใช้โค้ดในภาษาการเขียนโปรแกรมต่าง ๆ

#### การประยุกต์ใช้งานจริง

1. **การสร้างโค้ดโดยอัตโนมัติ**: สร้างโค้ดตัวอย่างสำหรับงานที่เฉพาะเจาะจง เช่น การวิเคราะห์ข้อมูล การดึงข้อมูลจากเว็บ หรือการเรียนรู้ของเครื่อง
2. **SQL ในฐานะ RAG**: ใช้คิวรี SQL เพื่อดึงข้อมูลจากฐานข้อมูลและจัดการข้อมูล
3. **การแก้ปัญหา**: สร้างและเรียกใช้โค้ดเพื่อแก้ปัญหาเฉพาะ เช่น การเพิ่มประสิทธิภาพอัลกอริทึมหรือการวิเคราะห์ข้อมูล

#### ตัวอย่าง: เอเจนต์สร้างโค้ดสำหรับการวิเคราะห์ข้อมูล

ลองจินตนาการว่าคุณกำลังออกแบบเอเจนต์สร้างโค้ด ตัวอย่างการทำงานอาจเป็นดังนี้:

1. **งาน**: วิเคราะห์ชุดข้อมูลเพื่อระบุแนวโน้มและรูปแบบ
2. **ขั้นตอน**:
   - โหลดชุดข้อมูลเข้าสู่เครื่องมือวิเคราะห์ข้อมูล
   - สร้างคิวรี SQL เพื่อกรองและรวบรวมข้อมูล
   - เรียกใช้คิวรีและดึงผลลัพธ์
   - ใช้ผลลัพธ์สร้างภาพข้อมูลและข้อมูลเชิงลึก
3. **ทรัพยากรที่จำเป็น**: การเข้าถึงชุดข้อมูล เครื่องมือวิเคราะห์ข้อมูล และความสามารถในการใช้ SQL
4. **ประสบการณ์**: ใช้ผลการวิเคราะห์ที่ผ่านมาเพื่อปรับปรุงความถูกต้องและความเกี่ยวข้องของการวิเคราะห์ในอนาคต

### ตัวอย่าง: เอเจนต์สร้างโค้ดสำหรับตัวแทนวางแผนการเดินทาง

ในตัวอย่างนี้ เราจะออกแบบเอเจนต์สร้างโค้ดชื่อ ตัวแทนวางแผนการเดินทาง เพื่อช่วยผู้ใช้วางแผนการเดินทางด้วยการสร้างและเรียกใช้โค้ด เอเจนต์นี้สามารถจัดการงานต่าง ๆ เช่น ดึงข้อมูลตัวเลือกการเดินทาง กรองผลลัพธ์ และรวบรวมกำหนดการเดินทาง โดยใช้ AI เชิงสร้างสรรค์

#### ภาพรวมของเอเจนต์สร้างโค้ด

1. **การรวบรวมความต้องการของผู้ใช้**: รวบรวมข้อมูลจากผู้ใช้ เช่น จุดหมายปลายทาง วันที่เดินทาง งบประมาณ และความสนใจ
2. **การสร้างโค้ดเพื่อดึงข้อมูล**: สร้างโค้ดตัวอย่างเพื่อดึงข้อมูลเกี่ยวกับเที่ยวบิน โรงแรม และสถานที่ท่องเที่ยว
3. **การเรียกใช้โค้ดที่สร้างขึ้น**: เรียกใช้โค้ดที่สร้างขึ้นเพื่อดึงข้อมูลแบบเรียลไทม์
4. **การสร้างกำหนดการเดินทาง**: รวบรวมข้อมูลที่ดึงมาให้เป็นแผนการเดินทางที่ปรับให้เหมาะกับผู้ใช้แต่ละคน
5. **การปรับตามข้อเสนอแนะ**: รับข้อเสนอแนะจากผู้ใช้และสร้างโค้ดใหม่หากจำเป็น เพื่อปรับปรุงผลลัพธ์

#### การนำไปใช้งานทีละขั้นตอน

1. **การรวบรวมความต้องการของผู้ใช้**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **การสร้างโค้ดเพื่อดึงข้อมูล**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **การเรียกใช้โค้ดที่สร้างขึ้น**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **การสร้างกำหนดการเดินทาง**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **การปรับตามข้อเสนอแนะ**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### การใช้ประโยชน์จากการรับรู้สภาพแวดล้อมและการให้เหตุผล

การอ้างอิงสคีมาของตารางสามารถช่วยปรับปรุงกระบวนการสร้างคิวรีได้อย่างแท้จริง โดยใช้ประโยชน์จากการรับรู้สภาพแวดล้อมและการให้เหตุผล

ตัวอย่างวิธีการทำมีดังนี้:

1. **การทำความเข้าใจสคีมา**: ระบบจะทำความเข้าใจสคีมาของตารางและใช้ข้อมูลนี้เป็นพื้นฐานในการสร้างคิวรี
2. **การปรับตามข้อเสนอแนะ**: ระบบจะปรับความต้องการของผู้ใช้ตามข้อเสนอแนะ และพิจารณาว่าควรอัปเดตฟิลด์ใดในสคีมา
3. **การสร้างและเรียกใช้คิวรี**: ระบบจะสร้างและเรียกใช้คิวรีเพื่อดึงข้อมูลเที่ยวบินและโรงแรมที่อัปเดตแล้วตามความต้องการใหม่

ต่อไปนี้คือตัวอย่างโค้ด Python ที่ปรับปรุงแล้ว ซึ่งรวมแนวคิดเหล่านี้ไว้ด้วย:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### คำอธิบาย - การจองตามข้อเสนอแนะ

1. **การรับรู้สคีมา**: พจนานุกรม `schema` กำหนดวิธีปรับความต้องการตามข้อเสนอแนะ โดยมีฟิลด์ต่าง ๆ เช่น `favorites` และ `avoid` พร้อมการปรับค่าที่เกี่ยวข้อง
2. **การปรับความต้องการ (`adjust_based_on_feedback` method)**: เมธอดนี้ปรับความต้องการตามข้อเสนอแนะของผู้ใช้และสคีมา
3. **การปรับตามสภาพแวดล้อม (`adjust_based_on_environment` method)**: เมธอดนี้ปรับแต่งการปรับค่าตามสคีมาและข้อเสนอแนะ
4. **การสร้างและเรียกใช้คิวรี**: ระบบสร้างโค้ดเพื่อดึงข้อมูลเที่ยวบินและโรงแรมที่อัปเดตแล้วตามความต้องการที่ปรับแล้ว และจำลองการเรียกใช้คิวรีเหล่านี้
5. **การสร้างกำหนดการเดินทาง**: ระบบสร้างกำหนดการเดินทางที่อัปเดตแล้วตามข้อมูลเที่ยวบิน โรงแรม และสถานที่ท่องเที่ยวใหม่

การทำให้ระบบรับรู้สภาพแวดล้อมและให้เหตุผลตามสคีมาช่วยให้ระบบสร้างคิวรีที่ถูกต้องและเกี่ยวข้องมากขึ้น นำไปสู่คำแนะนำการเดินทางที่ดีกว่าและประสบการณ์ผู้ใช้ที่ปรับให้เหมาะกับแต่ละคนมากขึ้น

### การใช้ SQL เป็นเทคนิคการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG)

SQL (Structured Query Language) เป็นเครื่องมืออันทรงพลังสำหรับการโต้ตอบกับฐานข้อมูล เมื่อใช้เป็นส่วนหนึ่งของแนวทางการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) SQL สามารถดึงข้อมูลที่เกี่ยวข้องจากฐานข้อมูลมาใช้ประกอบการสร้างคำตอบหรือการดำเนินการของเอเจนต์ AI มาดูกันว่า SQL สามารถใช้เป็นเทคนิค RAG ในบริบทของตัวแทนวางแผนการเดินทางได้อย่างไร

#### แนวคิดหลัก

1. **การโต้ตอบกับฐานข้อมูล**:
   - ใช้ SQL เพื่อคิวรีฐานข้อมูล ดึงข้อมูลที่เกี่ยวข้อง และจัดการข้อมูล
   - ตัวอย่าง: ดึงรายละเอียดเที่ยวบิน ข้อมูลโรงแรม และสถานที่ท่องเที่ยวจากฐานข้อมูลการเดินทาง

2. **การผสานรวมกับ RAG**:
   - สร้างคิวรี SQL ตามข้อมูลป้อนเข้าและความต้องการของผู้ใช้
   - จากนั้นใช้ข้อมูลที่ดึงมาเพื่อสร้างคำแนะนำหรือการดำเนินการที่ปรับให้เหมาะกับผู้ใช้แต่ละคน

3. **การสร้างคิวรีแบบไดนามิก**:
   - เอเจนต์ AI สร้างคิวรี SQL แบบไดนามิกตามบริบทและความต้องการของผู้ใช้
   - ตัวอย่าง: ปรับแต่งคิวรี SQL เพื่อกรองผลลัพธ์ตามงบประมาณ วันที่ และความสนใจ

#### การประยุกต์ใช้งาน

- **การสร้างโค้ดโดยอัตโนมัติ**: สร้างโค้ดตัวอย่างสำหรับงานที่เฉพาะเจาะจง
- **SQL ในฐานะ RAG**: ใช้คิวรี SQL เพื่อจัดการข้อมูล
- **การแก้ปัญหา**: สร้างและเรียกใช้โค้ดเพื่อแก้ปัญหา

**ตัวอย่าง**:
เอเจนต์วิเคราะห์ข้อมูล:

1. **งาน**: วิเคราะห์ชุดข้อมูลเพื่อค้นหาแนวโน้ม
2. **ขั้นตอน**:
   - โหลดชุดข้อมูล
   - สร้างคิวรี SQL เพื่อกรองข้อมูล
   - เรียกใช้คิวรีและดึงผลลัพธ์
   - สร้างภาพข้อมูลและข้อมูลเชิงลึก
3. **ทรัพยากร**: การเข้าถึงชุดข้อมูล ความสามารถในการใช้ SQL
4. **ประสบการณ์**: ใช้ผลลัพธ์ที่ผ่านมาเพื่อปรับปรุงการวิเคราะห์ในอนาคต

#### ตัวอย่างการใช้งานจริง: การใช้ SQL ในตัวแทนวางแผนการเดินทาง

1. **การรวบรวมความต้องการของผู้ใช้**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **การสร้างคิวรี SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **การเรียกใช้คิวรี SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **การสร้างคำแนะนำ**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### ตัวอย่างคิวรี SQL

1. **คิวรีเที่ยวบิน**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **คิวรีโรงแรม**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **คิวรีสถานที่ท่องเที่ยว**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

การใช้ SQL เป็นส่วนหนึ่งของเทคนิคการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) ช่วยให้เอเจนต์ AI อย่างตัวแทนวางแผนการเดินทางสามารถดึงและใช้ข้อมูลที่เกี่ยวข้องได้แบบไดนามิก เพื่อให้คำแนะนำที่ถูกต้องและปรับให้เหมาะกับผู้ใช้แต่ละคน

### ตัวอย่างของอภิปัญญา

เพื่อสาธิตการนำอภิปัญญาไปใช้ เรามาสร้างเอเจนต์อย่างง่ายที่ *ไตร่ตรองกระบวนการตัดสินใจของตนเอง* ขณะแก้ปัญหากัน สำหรับตัวอย่างนี้ เราจะสร้างระบบที่เอเจนต์พยายามเลือกโรงแรมให้เหมาะสมที่สุด จากนั้นประเมินเหตุผลของตนเองและปรับกลยุทธ์เมื่อเกิดข้อผิดพลาดหรือเลือกได้ไม่เหมาะสมที่สุด

เราจะจำลองสิ่งนี้ด้วยตัวอย่างพื้นฐานที่เอเจนต์เลือกโรงแรมโดยพิจารณาจากราคาและคุณภาพร่วมกัน แต่เอเจนต์จะ "ไตร่ตรอง" การตัดสินใจของตนและปรับเปลี่ยนตามความเหมาะสม

#### ตัวอย่างนี้แสดงให้เห็นอภิปัญญาอย่างไร:

1. **การตัดสินใจเริ่มต้น**: เอเจนต์จะเลือกโรงแรมที่ราคาถูกที่สุด โดยไม่เข้าใจผลกระทบด้านคุณภาพ
2. **การไตร่ตรองและประเมินผล**: หลังจากเลือกครั้งแรก เอเจนต์จะตรวจสอบว่าโรงแรมเป็นตัวเลือกที่ "แย่" หรือไม่ โดยใช้ข้อเสนอแนะจากผู้ใช้ หากพบว่าคุณภาพของโรงแรมต่ำเกินไป เอเจนต์จะไตร่ตรองเหตุผลของตนเอง
3. **การปรับกลยุทธ์**: เอเจนต์ปรับกลยุทธ์ตามการไตร่ตรอง โดยเปลี่ยนจาก "ราคาถูกที่สุด" เป็น "คุณภาพสูงสุด" จึงช่วยปรับปรุงกระบวนการตัดสินใจในการทำซ้ำครั้งต่อ ๆ ไป

ตัวอย่างมีดังนี้:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### ความสามารถด้านอภิปัญญาของเอเจนต์

ประเด็นสำคัญคือความสามารถของเอเจนต์ในการ:
- ประเมินตัวเลือกและกระบวนการตัดสินใจที่ผ่านมา
- ปรับกลยุทธ์ตามการไตร่ตรองนั้น กล่าวคือ แสดงการใช้อภิปัญญา

นี่คืออภิปัญญารูปแบบหนึ่งอย่างง่าย ซึ่งระบบสามารถปรับกระบวนการให้เหตุผลตามข้อเสนอแนะภายในได้

### บทสรุป

อภิปัญญาเป็นเครื่องมือทรงพลังที่ช่วยเพิ่มขีดความสามารถของเอเจนต์ AI ได้อย่างมาก การผสานกระบวนการด้านอภิปัญญาช่วยให้คุณออกแบบเอเจนต์ที่ฉลาด ปรับตัวได้ และมีประสิทธิภาพยิ่งขึ้น ใช้แหล่งข้อมูลเพิ่มเติมเพื่อสำรวจโลกอันน่าทึ่งของอภิปัญญาในเอเจนต์ AI ให้ลึกซึ้งยิ่งขึ้น

### ยังมีคำถามเกี่ยวกับรูปแบบการออกแบบอภิปัญญาอีกไหม?

เข้าร่วม [Discord ของ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่น ๆ เข้าร่วมช่วงเวลาปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับเอเจนต์ AI ของคุณ

## บทเรียนก่อนหน้า

[รูปแบบการออกแบบหลายเอเจนต์](../08-multi-agent/README.md)

## บทเรียนถัดไป

[เอเจนต์ AI ในระบบจริง](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->