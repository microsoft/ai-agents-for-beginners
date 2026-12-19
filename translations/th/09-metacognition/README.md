[![การออกแบบระบบหลายเอเจนต์](../../../translated_images/th/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_
# เมตาคอกนิชันในเอเจนต์ AI

## บทนำ

ไฟล์ [Python notebook](./code_samples/09-python-agent-framework.ipynb) ทำงานในโปรเจกต์ Foundry โดยใช้การลงชื่อเข้าใช้ CLI ของคุณ โปรดทำตาม [ขั้นตอนการตั้งค่าสภาพแวดล้อมของหลักสูตร](../00-course-setup/README.md#verify-your-setup); ไม่จำเป็นต้องใช้คีย์ API ที่แสดงในตัวอย่างแยกต่างหากด้านล่างสำหรับโน้ตบุ๊กนี้

ยินดีต้อนรับสู่บทเรียนเรื่องเมตาคอกนิชันในเอเจนต์ AI! บทนี้จัดทำขึ้นสำหรับผู้เริ่มต้นที่สนใจว่าเอเจนต์ AI สามารถคิดเกี่ยวกับกระบวนการคิดของตนเองได้อย่างไร เมื่อจบบทเรียนนี้ คุณจะเข้าใจแนวคิดสำคัญและมีตัวอย่างเชิงปฏิบัติสำหรับนำเมตาคอกนิชันไปใช้ในการออกแบบเอเจนต์ AI

## เป้าหมายการเรียนรู้

เมื่อเรียนบทนี้จบ คุณจะสามารถ:

1. เข้าใจนัยของวงจรการให้เหตุผลในคำจำกัดความของเอเจนต์
2. ใช้เทคนิคการวางแผนและการประเมินเพื่อช่วยให้เอเจนต์แก้ไขตนเองได้
3. สร้างเอเจนต์ของคุณเองที่สามารถจัดการโค้ดเพื่อทำงานให้สำเร็จ

## รู้จักเมตาคอกนิชัน

เมตาคอกนิชันหมายถึงกระบวนการทางปัญญาระดับสูงที่เกี่ยวข้องกับการคิดเกี่ยวกับความคิดของตนเอง สำหรับเอเจนต์ AI หมายถึงความสามารถในการประเมินและปรับการกระทำของตนโดยอาศัยการตระหนักรู้ในตนเองและประสบการณ์ที่ผ่านมา เมตาคอกนิชัน หรือ “การคิดเกี่ยวกับความคิด” เป็นแนวคิดสำคัญในการพัฒนาระบบ AI แบบเอเจนต์ โดยเกี่ยวข้องกับการที่ระบบ AI รับรู้กระบวนการภายในของตนเอง และสามารถติดตาม ควบคุม และปรับพฤติกรรมให้เหมาะสมได้ เช่นเดียวกับเวลาที่เราอ่านบรรยากาศหรือพิจารณาปัญหา การตระหนักรู้ในตนเองนี้ช่วยให้ระบบ AI ตัดสินใจได้ดีขึ้น ระบุข้อผิดพลาด และพัฒนาประสิทธิภาพเมื่อเวลาผ่านไป ซึ่งเชื่อมโยงกลับไปยังการทดสอบทัวริงและข้อถกเถียงที่ว่า AI จะเข้ามาครองโลกหรือไม่

ในบริบทของระบบ AI แบบเอเจนต์ เมตาคอกนิชันช่วยจัดการความท้าทายหลายประการได้ เช่น:
- ความโปร่งใส: ทำให้มั่นใจว่าระบบ AI สามารถอธิบายเหตุผลและการตัดสินใจของตนได้
- การให้เหตุผล: เพิ่มความสามารถของระบบ AI ในการสังเคราะห์ข้อมูลและตัดสินใจอย่างมีหลักการ
- การปรับตัว: ช่วยให้ระบบ AI ปรับตัวเข้ากับสภาพแวดล้อมใหม่และเงื่อนไขที่เปลี่ยนแปลงไป
- การรับรู้: เพิ่มความแม่นยำของระบบ AI ในการจดจำและตีความข้อมูลจากสภาพแวดล้อม

### เมตาคอกนิชันคืออะไร

เมตาคอกนิชัน หรือ “การคิดเกี่ยวกับความคิด” เป็นกระบวนการทางปัญญาระดับสูงที่เกี่ยวข้องกับการตระหนักรู้ในตนเองและการกำกับดูแลกระบวนการทางปัญญาของตนเอง ในแวดวง AI เมตาคอกนิชันช่วยให้เอเจนต์ประเมินและปรับกลยุทธ์กับการกระทำของตน ส่งผลให้มีความสามารถในการแก้ปัญหาและตัดสินใจดีขึ้น การทำความเข้าใจเมตาคอกนิชันช่วยให้คุณออกแบบเอเจนต์ AI ที่ไม่เพียงฉลาดขึ้น แต่ยังปรับตัวได้ดีและมีประสิทธิภาพมากขึ้นด้วย หากเป็นเมตาคอกนิชันอย่างแท้จริง คุณจะเห็น AI ให้เหตุผลเกี่ยวกับกระบวนการให้เหตุผลของตนเองอย่างชัดเจน

ตัวอย่าง: “ฉันจัดลำดับเที่ยวบินราคาถูกไว้ก่อน เพราะ… ฉันอาจพลาดเที่ยวบินตรงไป งั้นขอตรวจสอบอีกครั้ง”
ติดตามว่าทำไมและอย่างไรจึงเลือกเส้นทางหนึ่ง
- สังเกตว่าตนเองทำผิดพลาดเพราะพึ่งพาความชอบของผู้ใช้จากครั้งก่อนมากเกินไป จึงปรับกลยุทธ์การตัดสินใจ ไม่ใช่แค่คำแนะนำสุดท้าย
- วินิจฉัยรูปแบบ เช่น “ทุกครั้งที่เห็นผู้ใช้พูดว่า ‘คนแน่นเกินไป’ ฉันไม่ควรแค่ตัดสถานที่ท่องเที่ยวบางแห่งออก แต่ควรทบทวนด้วยว่าวิธีเลือก ‘สถานที่ท่องเที่ยวยอดนิยม’ ของฉันมีข้อบกพร่อง หากฉันจัดอันดับตามความนิยมเสมอ”

### ความสำคัญของเมตาคอกนิชันในเอเจนต์ AI

เมตาคอกนิชันมีบทบาทสำคัญในการออกแบบเอเจนต์ AI ด้วยเหตุผลหลายประการ:

![ความสำคัญของเมตาคอกนิชัน](../../../translated_images/th/importance-of-metacognition.b381afe9aae352f7.webp)

- การทบทวนตนเอง: เอเจนต์สามารถประเมินประสิทธิภาพของตนและระบุส่วนที่ควรปรับปรุงได้
- ความสามารถในการปรับตัว: เอเจนต์สามารถปรับเปลี่ยนกลยุทธ์ตามประสบการณ์ที่ผ่านมาและสภาพแวดล้อมที่เปลี่ยนแปลงไป
- การแก้ไขข้อผิดพลาด: เอเจนต์สามารถตรวจจับและแก้ไขข้อผิดพลาดได้ด้วยตนเอง ทำให้ได้ผลลัพธ์ที่แม่นยำยิ่งขึ้น
- การจัดการทรัพยากร: เอเจนต์สามารถวางแผนและประเมินการกระทำเพื่อใช้ทรัพยากรต่าง ๆ เช่น เวลาและกำลังประมวลผลให้เกิดประโยชน์สูงสุด

## องค์ประกอบของเอเจนต์ AI

ก่อนจะเจาะลึกกระบวนการเมตาคอกนิชัน สิ่งสำคัญคือต้องเข้าใจองค์ประกอบพื้นฐานของเอเจนต์ AI โดยทั่วไปเอเจนต์ AI ประกอบด้วย:

- บุคลิก: ลักษณะนิสัยและคุณสมบัติของเอเจนต์ ซึ่งกำหนดวิธีโต้ตอบกับผู้ใช้
- เครื่องมือ: ความสามารถและฟังก์ชันที่เอเจนต์สามารถทำได้
- ทักษะ: ความรู้และความเชี่ยวชาญที่เอเจนต์มี

องค์ประกอบเหล่านี้ทำงานร่วมกันเพื่อสร้าง “หน่วยความเชี่ยวชาญ” ที่ทำงานเฉพาะด้านได้

**ตัวอย่าง**:
ลองพิจารณาเอเจนต์บริการท่องเที่ยว ซึ่งไม่เพียงวางแผนวันหยุดให้คุณ แต่ยังปรับเส้นทางตามข้อมูลแบบเรียลไทม์และประสบการณ์การเดินทางที่ผ่านมาของลูกค้าด้วย

### ตัวอย่าง: เมตาคอกนิชันในบริการเอเจนต์ท่องเที่ยว

ลองนึกภาพว่าคุณกำลังออกแบบบริการเอเจนต์ท่องเที่ยวที่ขับเคลื่อนด้วย AI เอเจนต์นี้ชื่อ “Travel Agent” และช่วยผู้ใช้วางแผนวันหยุด หากต้องการเพิ่มเมตาคอกนิชัน Travel Agent ต้องประเมินและปรับการกระทำของตนโดยอาศัยการตระหนักรู้ในตนเองและประสบการณ์ที่ผ่านมา เมตาคอกนิชันอาจมีบทบาทได้ดังนี้:

#### งานปัจจุบัน

งานปัจจุบันคือช่วยผู้ใช้วางแผนการเดินทางไปปารีส

#### ขั้นตอนการทำงานให้สำเร็จ

1. **รวบรวมความต้องการของผู้ใช้**: สอบถามผู้ใช้เกี่ยวกับวันเดินทาง งบประมาณ และความสนใจ (เช่น พิพิธภัณฑ์ อาหาร และการช้อปปิ้ง)รวมถึงข้อกำหนดเฉพาะต่าง ๆ
2. **ค้นหาข้อมูล**: ค้นหาตัวเลือกเที่ยวบิน ที่พัก สถานที่ท่องเที่ยว และร้านอาหารที่ตรงกับความต้องการของผู้ใช้
3. **จัดทำคำแนะนำ**: จัดทำแผนการเดินทางเฉพาะบุคคล พร้อมรายละเอียดเที่ยวบิน การจองโรงแรม และกิจกรรมที่แนะนำ
4. **ปรับตามความคิดเห็น**: ขอความคิดเห็นจากผู้ใช้เกี่ยวกับคำแนะนำ แล้วปรับแก้ตามความจำเป็น

#### ทรัพยากรที่จำเป็น

- สิทธิ์เข้าถึงฐานข้อมูลการจองเที่ยวบินและโรงแรม
- ข้อมูลเกี่ยวกับสถานที่ท่องเที่ยวและร้านอาหารในปารีส
- ข้อมูลความคิดเห็นของผู้ใช้จากการโต้ตอบครั้งก่อน

#### ประสบการณ์และการทบทวนตนเอง

Travel Agent ใช้เมตาคอกนิชันเพื่อประเมินประสิทธิภาพและเรียนรู้จากประสบการณ์ที่ผ่านมา ตัวอย่างเช่น:

1. **วิเคราะห์ความคิดเห็นของผู้ใช้**: Travel Agent ตรวจสอบความคิดเห็นของผู้ใช้เพื่อพิจารณาว่าคำแนะนำใดได้รับการตอบรับดีและคำแนะนำใดไม่ได้รับการตอบรับที่ดี จากนั้นจึงปรับข้อเสนอแนะในอนาคตให้เหมาะสม
2. **ความสามารถในการปรับตัว**: หากผู้ใช้เคยบอกว่าไม่ชอบสถานที่แออัด ในอนาคต Travel Agent จะหลีกเลี่ยงการแนะนำสถานที่ท่องเที่ยวยอดนิยมในช่วงเวลาเร่งด่วน
3. **การแก้ไขข้อผิดพลาด**: หาก Travel Agent เคยทำผิดพลาดในการจอง เช่น แนะนำโรงแรมที่มีผู้จองเต็มแล้ว ระบบจะเรียนรู้ให้ตรวจสอบห้องว่างอย่างละเอียดขึ้นก่อนให้คำแนะนำ

#### ตัวอย่างเชิงปฏิบัติสำหรับนักพัฒนา

ตัวอย่างอย่างง่ายต่อไปนี้แสดงให้เห็นว่าโค้ดของ Travel Agent อาจมีลักษณะอย่างไรเมื่อนำเมตาคอกนิชันมาใช้:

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

- **การทบทวนตนเอง**: เอเจนต์สามารถวิเคราะห์ประสิทธิภาพของตนและระบุส่วนที่ควรปรับปรุงได้
- **ความสามารถในการปรับตัว**: เอเจนต์สามารถปรับเปลี่ยนกลยุทธ์ตามความคิดเห็นและเงื่อนไขที่เปลี่ยนแปลงไป
- **การแก้ไขข้อผิดพลาด**: เอเจนต์สามารถตรวจจับและแก้ไขข้อผิดพลาดได้ด้วยตนเอง
- **การจัดการทรัพยากร**: เอเจนต์สามารถเพิ่มประสิทธิภาพการใช้ทรัพยากร เช่น เวลาและกำลังประมวลผล

เมื่อนำเมตาคอกนิชันมาใช้ Travel Agent จะให้คำแนะนำการเดินทางที่เหมาะกับแต่ละบุคคลและแม่นยำยิ่งขึ้น ซึ่งช่วยยกระดับประสบการณ์โดยรวมของผู้ใช้

---

## 2. การวางแผนในเอเจนต์

การวางแผนเป็นองค์ประกอบสำคัญของพฤติกรรมเอเจนต์ AI โดยเป็นการกำหนดขั้นตอนที่จำเป็นเพื่อบรรลุเป้าหมาย พร้อมพิจารณาสถานะปัจจุบัน ทรัพยากร และอุปสรรคที่อาจเกิดขึ้น

### องค์ประกอบของการวางแผน

- **งานปัจจุบัน**: กำหนดงานให้ชัดเจน
- **ขั้นตอนการทำงานให้สำเร็จ**: แบ่งงานออกเป็นขั้นตอนย่อยที่จัดการได้
- **ทรัพยากรที่จำเป็น**: ระบุทรัพยากรที่จำเป็น
- **ประสบการณ์**: ใช้ประสบการณ์ที่ผ่านมาเพื่อประกอบการวางแผน

**ตัวอย่าง**:
ต่อไปนี้คือขั้นตอนที่ Travel Agent ต้องทำเพื่อช่วยผู้ใช้วางแผนการเดินทางได้อย่างมีประสิทธิภาพ:

### ขั้นตอนสำหรับ Travel Agent

1. **รวบรวมความต้องการของผู้ใช้**
   - สอบถามรายละเอียดเกี่ยวกับวันเดินทาง งบประมาณ ความสนใจ และข้อกำหนดเฉพาะต่าง ๆ จากผู้ใช้
   - ตัวอย่าง: “คุณวางแผนจะเดินทางเมื่อไร” “งบประมาณของคุณอยู่ในช่วงเท่าไร” “คุณชอบทำกิจกรรมอะไรในช่วงวันหยุด”

2. **ค้นหาข้อมูล**
   - ค้นหาตัวเลือกการเดินทางที่เกี่ยวข้องตามความต้องการของผู้ใช้
   - **เที่ยวบิน**: ค้นหาเที่ยวบินที่ยังมีที่นั่งและอยู่ในงบประมาณกับวันเดินทางที่ผู้ใช้ต้องการ
   - **ที่พัก**: ค้นหาโรงแรมหรือที่พักให้เช่าที่ตรงกับความต้องการของผู้ใช้ในด้านทำเล ราคา และสิ่งอำนวยความสะดวก
   - **สถานที่ท่องเที่ยวและร้านอาหาร**: ระบุสถานที่ท่องเที่ยวยอดนิยม กิจกรรม และตัวเลือกร้านอาหารที่สอดคล้องกับความสนใจของผู้ใช้

3. **จัดทำคำแนะนำ**
   - รวบรวมข้อมูลที่ค้นหาได้เป็นแผนการเดินทางเฉพาะบุคคล
   - แจ้งรายละเอียดต่าง ๆ เช่น ตัวเลือกเที่ยวบิน การจองโรงแรม และกิจกรรมที่แนะนำ พร้อมปรับคำแนะนำให้ตรงกับความต้องการของผู้ใช้

4. **นำเสนอแผนการเดินทางแก่ผู้ใช้**
   - แชร์แผนการเดินทางที่เสนอให้ผู้ใช้ตรวจสอบ
   - ตัวอย่าง: “นี่คือแผนการเดินทางที่แนะนำสำหรับทริปปารีสของคุณ ประกอบด้วยรายละเอียดเที่ยวบิน การจองโรงแรม และรายการกิจกรรมกับร้านอาหารที่แนะนำ แจ้งให้ฉันทราบว่าคุณคิดอย่างไร!"

5. **รวบรวมความคิดเห็น**
   - ขอความคิดเห็นจากผู้ใช้เกี่ยวกับแผนการเดินทางที่เสนอ
   - ตัวอย่าง: “คุณชอบตัวเลือกเที่ยวบินไหม” “โรงแรมเหมาะกับความต้องการของคุณหรือไม่” “มีกิจกรรมใดที่คุณอยากเพิ่มหรือลบไหม”

6. **ปรับตามความคิดเห็น**
   - ปรับแก้แผนการเดินทางตามความคิดเห็นของผู้ใช้
   - ปรับเปลี่ยนคำแนะนำเกี่ยวกับเที่ยวบิน ที่พัก และกิจกรรมตามความจำเป็น เพื่อให้ตรงกับความต้องการของผู้ใช้มากขึ้น

7. **ยืนยันขั้นสุดท้าย**
   - นำเสนอแผนการเดินทางฉบับปรับปรุงให้ผู้ใช้ยืนยันขั้นสุดท้าย
   - ตัวอย่าง: “ฉันปรับแก้ตามความคิดเห็นของคุณแล้ว นี่คือแผนการเดินทางฉบับปรับปรุง ทุกอย่างดูเรียบร้อยดีไหม”

8. **จองและยืนยันการจอง**
   - เมื่อผู้ใช้อนุมัติแผนการเดินทางแล้ว ให้ดำเนินการจองเที่ยวบิน ที่พัก และกิจกรรมที่วางแผนไว้ล่วงหน้า
   - ส่งรายละเอียดการยืนยันให้ผู้ใช้

9. **ให้ความช่วยเหลือต่อเนื่อง**
   - พร้อมให้ความช่วยเหลือผู้ใช้หากมีการเปลี่ยนแปลงหรือคำขอเพิ่มเติมก่อนและระหว่างการเดินทาง
   - ตัวอย่าง: “หากต้องการความช่วยเหลือเพิ่มเติมระหว่างการเดินทาง ติดต่อฉันได้ทุกเมื่อ!"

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

## 3. ระบบ RAG สำหรับแก้ไขข้อผิดพลาด

ก่อนอื่น เรามาเริ่มทำความเข้าใจความแตกต่างระหว่างเครื่องมือ RAG กับการโหลดบริบทล่วงหน้ากัน

![RAG เทียบกับการโหลดบริบท](../../../translated_images/th/rag-vs-context.9eae588520c00921.webp)

### การสร้างข้อความเสริมด้วยการดึงข้อมูล (RAG)

RAG ผสานระบบดึงข้อมูลเข้ากับโมเดลสร้างข้อความ เมื่อมีการส่งคำถาม ระบบดึงข้อมูลจะค้นหาเอกสารหรือข้อมูลที่เกี่ยวข้องจากแหล่งข้อมูลภายนอก แล้วนำข้อมูลที่ค้นพบมาเสริมอินพุตให้โมเดลสร้างข้อความ วิธีนี้ช่วยให้โมเดลสร้างคำตอบที่แม่นยำและเกี่ยวข้องกับบริบทมากขึ้น

ในระบบ RAG เอเจนต์จะดึงข้อมูลที่เกี่ยวข้องจากฐานความรู้ แล้วนำมาใช้สร้างคำตอบหรือการกระทำที่เหมาะสม

### แนวทาง Corrective RAG

แนวทาง Corrective RAG มุ่งใช้เทคนิค RAG เพื่อแก้ไขข้อผิดพลาดและเพิ่มความแม่นยำของเอเจนต์ AI โดยประกอบด้วย:

1. **เทคนิคการพรอมป์ต์**: ใช้พรอมป์ต์เฉพาะเพื่อชี้นำเอเจนต์ให้ดึงข้อมูลที่เกี่ยวข้อง
2. **เครื่องมือ**: นำอัลกอริทึมและกลไกที่ช่วยให้เอเจนต์ประเมินความเกี่ยวข้องของข้อมูลที่ดึงมาและสร้างคำตอบที่แม่นยำมาใช้
3. **การประเมิน**: ประเมินประสิทธิภาพของเอเจนต์อย่างต่อเนื่อง และปรับเปลี่ยนเพื่อเพิ่มความแม่นยำและประสิทธิภาพ

#### ตัวอย่าง: Corrective RAG ในเอเจนต์ค้นหา

ลองพิจารณาเอเจนต์ค้นหาที่ดึงข้อมูลจากเว็บเพื่อตอบคำถามของผู้ใช้ แนวทาง Corrective RAG อาจประกอบด้วย:

1. **เทคนิคการพรอมป์ต์**: กำหนดคำค้นหาตามข้อมูลที่ผู้ใช้ป้อน
2. **เครื่องมือ**: ใช้อัลกอริทึมประมวลผลภาษาธรรมชาติและการเรียนรู้ของเครื่องเพื่อจัดอันดับและกรองผลการค้นหา
3. **การประเมิน**: วิเคราะห์ความคิดเห็นของผู้ใช้เพื่อระบุและแก้ไขข้อมูลที่ดึงมาซึ่งไม่ถูกต้อง

### Corrective RAG ใน Travel Agent

Corrective RAG (การสร้างข้อความเสริมด้วยการดึงข้อมูล) ช่วยเพิ่มความสามารถของ AI ในการดึงข้อมูลและสร้างข้อความ พร้อมแก้ไขข้อมูลที่ไม่ถูกต้อง มาดูกันว่า Travel Agent จะใช้แนวทาง Corrective RAG เพื่อให้คำแนะนำการเดินทางที่แม่นยำและเกี่ยวข้องยิ่งขึ้นได้อย่างไร

ซึ่งประกอบด้วย:

- **เทคนิคการพรอมป์ต์:** ใช้พรอมป์ต์เฉพาะเพื่อชี้นำเอเจนต์ให้ดึงข้อมูลที่เกี่ยวข้อง
- **เครื่องมือ:** นำอัลกอริทึมและกลไกที่ช่วยให้เอเจนต์ประเมินความเกี่ยวข้องของข้อมูลที่ดึงมาและสร้างคำตอบที่แม่นยำมาใช้
- **การประเมิน:** ประเมินประสิทธิภาพของเอเจนต์อย่างต่อเนื่อง และปรับเปลี่ยนเพื่อเพิ่มความแม่นยำและประสิทธิภาพ

#### ขั้นตอนการนำ Corrective RAG มาใช้ใน Travel Agent

1. **การโต้ตอบกับผู้ใช้ครั้งแรก**
   - Travel Agent รวบรวมความต้องการเบื้องต้นจากผู้ใช้ เช่น จุดหมายปลายทาง วันเดินทาง งบประมาณ และความสนใจ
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
   - Travel Agent ดึงข้อมูลเกี่ยวกับเที่ยวบิน ที่พัก สถานที่ท่องเที่ยว และร้านอาหารตามความต้องการของผู้ใช้
   - ตัวอย่าง:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **จัดทำคำแนะนำเบื้องต้น**
   - Travel Agent ใช้ข้อมูลที่ดึงมาเพื่อจัดทำแผนการเดินทางเฉพาะบุคคล
   - ตัวอย่าง:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **รวบรวมความคิดเห็นของผู้ใช้**
   - Travel Agent ขอความคิดเห็นจากผู้ใช้เกี่ยวกับคำแนะนำเบื้องต้น
   - ตัวอย่าง:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **กระบวนการ Corrective RAG**
   - **เทคนิคการพรอมป์ต์**: Travel Agent กำหนดคำค้นหาใหม่ตามความคิดเห็นของผู้ใช้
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

   - **การประเมิน**: Travel Agent ประเมินความเกี่ยวข้องและความแม่นยำของคำแนะนำอย่างต่อเนื่อง โดยวิเคราะห์ความคิดเห็นของผู้ใช้และปรับแก้ตามความจำเป็น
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

ต่อไปนี้คือตัวอย่างโค้ด Python อย่างง่ายที่นำแนวทาง Corrective RAG มาใช้กับ Travel Agent:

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

### การโหลดบริบทล่วงหน้า

การโหลดบริบทล่วงหน้าคือการโหลดบริบทหรือข้อมูลพื้นหลังที่เกี่ยวข้องเข้าสู่โมเดลก่อนประมวลผลคำค้น ซึ่งหมายความว่าโมเดลสามารถเข้าถึงข้อมูลนี้ได้ตั้งแต่เริ่มต้น จึงช่วยให้สร้างคำตอบที่มีข้อมูลประกอบมากขึ้นโดยไม่จำเป็นต้องดึงข้อมูลเพิ่มเติมระหว่างดำเนินการ

ตัวอย่างแบบย่อของการโหลดบริบทล่วงหน้าสำหรับแอปพลิเคชันตัวแทนท่องเที่ยวใน Python มีดังนี้:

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

1. **การเริ่มต้น (`__init__` เมธอด)**: คลาส `TravelAgent` จะโหลดพจนานุกรมที่มีข้อมูลเกี่ยวกับจุดหมายปลายทางยอดนิยม เช่น ปารีส โตเกียว นิวยอร์ก และซิดนีย์ไว้ล่วงหน้า พจนานุกรมนี้ประกอบด้วยรายละเอียดต่าง ๆ เช่น ประเทศ สกุลเงิน ภาษา และสถานที่ท่องเที่ยวสำคัญของแต่ละจุดหมายปลายทาง

2. **การดึงข้อมูล (`get_destination_info` เมธอด)**: เมื่อผู้ใช้ค้นหาเกี่ยวกับจุดหมายปลายทางแห่งใดแห่งหนึ่ง `get_destination_info` เมธอดจะดึงข้อมูลที่เกี่ยวข้องจากพจนานุกรมบริบทที่โหลดไว้ล่วงหน้า

การโหลดบริบทไว้ล่วงหน้าช่วยให้แอปพลิเคชันตัวแทนท่องเที่ยวตอบคำถามของผู้ใช้ได้อย่างรวดเร็ว โดยไม่ต้องดึงข้อมูลนี้จากแหล่งภายนอกแบบเรียลไทม์ ทำให้แอปพลิเคชันมีประสิทธิภาพและตอบสนองได้ดียิ่งขึ้น

### การตั้งต้นแผนด้วยเป้าหมายก่อนปรับปรุงซ้ำ

การตั้งต้นแผนด้วยเป้าหมายคือการเริ่มต้นด้วยวัตถุประสงค์หรือผลลัพธ์เป้าหมายที่ชัดเจน การกำหนดเป้าหมายนี้ไว้ล่วงหน้าช่วยให้โมเดลใช้เป้าหมายดังกล่าวเป็นแนวทางตลอดกระบวนการปรับปรุงซ้ำ ซึ่งช่วยให้มั่นใจได้ว่าแต่ละรอบจะเข้าใกล้ผลลัพธ์ที่ต้องการมากขึ้น ทำให้กระบวนการมีประสิทธิภาพและมุ่งเน้นยิ่งขึ้น

ตัวอย่างการตั้งต้นแผนการเดินทางด้วยเป้าหมายก่อนปรับปรุงซ้ำสำหรับตัวแทนท่องเที่ยวใน Python มีดังนี้:

### สถานการณ์

ตัวแทนท่องเที่ยวต้องการวางแผนวันหยุดพักผ่อนที่ปรับให้เหมาะกับลูกค้า เป้าหมายคือการสร้างกำหนดการเดินทางที่เพิ่มความพึงพอใจของลูกค้าให้สูงสุด โดยพิจารณาจากความชอบและงบประมาณของลูกค้า

### ขั้นตอน

1. กำหนดความชอบและงบประมาณของลูกค้า
2. ตั้งต้นแผนเริ่มต้นโดยอิงจากความชอบเหล่านี้
3. ปรับปรุงแผนซ้ำเพื่อเพิ่มความพึงพอใจของลูกค้าให้สูงสุด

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

1. **การเริ่มต้น (`__init__` เมธอด)**: คลาส `TravelAgent` จะเริ่มต้นด้วยรายการจุดหมายปลายทางที่เป็นไปได้ ซึ่งแต่ละรายการมีแอตทริบิวต์ เช่น ชื่อ ค่าใช้จ่าย และประเภทกิจกรรม

2. **การตั้งต้นแผน (`bootstrap_plan` เมธอด)**: เมธอดนี้สร้างแผนการเดินทางเริ่มต้นโดยอิงจากความชอบและงบประมาณของลูกค้า โดยจะวนดูรายการจุดหมายปลายทางและเพิ่มรายการลงในแผน หากตรงกับความชอบของลูกค้าและอยู่ในงบประมาณ

3. **การจับคู่ความชอบ (`match_preferences` เมธอด)**: เมธอดนี้ตรวจสอบว่าจุดหมายปลายทางตรงกับความชอบของลูกค้าหรือไม่

4. **การปรับปรุงแผนซ้ำ (`iterate_plan` เมธอด)**: เมธอดนี้ปรับปรุงแผนเริ่มต้นโดยพยายามแทนที่จุดหมายปลายทางแต่ละแห่งในแผนด้วยตัวเลือกที่ตรงกว่า โดยพิจารณาความชอบและข้อจำกัดด้านงบประมาณของลูกค้า

5. **การคำนวณค่าใช้จ่าย (`calculate_cost` เมธอด)**: เมธอดนี้คำนวณค่าใช้จ่ายรวมของแผนปัจจุบัน รวมถึงจุดหมายปลายทางใหม่ที่อาจเพิ่มเข้ามา

#### ตัวอย่างการใช้งาน

- **แผนเริ่มต้น**: ตัวแทนท่องเที่ยวสร้างแผนเริ่มต้นตามความชอบของลูกค้าที่ต้องการเที่ยวชมสถานที่ต่าง ๆ และงบประมาณ $2000.
- **แผนที่ปรับปรุงแล้ว**: ตัวแทนท่องเที่ยวปรับแผนซ้ำเพื่อให้เหมาะกับความชอบและงบประมาณของลูกค้า

การตั้งต้นแผนด้วยเป้าหมายที่ชัดเจน (เช่น เพิ่มความพึงพอใจของลูกค้าให้สูงสุด) และปรับปรุงแผนซ้ำ ตัวแทนท่องเที่ยวก็สามารถสร้างกำหนดการเดินทางที่ปรับให้เหมาะกับลูกค้าและได้รับการปรับให้ดีที่สุดได้ แนวทางนี้ช่วยให้แผนการเดินทางสอดคล้องกับความชอบและงบประมาณของลูกค้าตั้งแต่แรก และดียิ่งขึ้นในแต่ละรอบที่ปรับปรุง

### การใช้ประโยชน์จาก LLM เพื่อจัดอันดับใหม่และให้คะแนน

โมเดลภาษาขนาดใหญ่ (LLM) สามารถใช้จัดอันดับใหม่และให้คะแนนได้ โดยประเมินความเกี่ยวข้องและคุณภาพของเอกสารที่ดึงมาหรือคำตอบที่สร้างขึ้น วิธีการทำงานมีดังนี้:

**การดึงข้อมูล:** ขั้นตอนการดึงข้อมูลเบื้องต้นจะค้นหาเอกสารหรือคำตอบที่เป็นตัวเลือกตามคำค้น

**การจัดอันดับใหม่:** LLM จะประเมินตัวเลือกเหล่านี้และจัดอันดับใหม่ตามความเกี่ยวข้องและคุณภาพ ขั้นตอนนี้ช่วยให้มั่นใจได้ว่าข้อมูลที่เกี่ยวข้องและมีคุณภาพสูงที่สุดจะแสดงเป็นอันดับแรก

**การให้คะแนน:** LLM จะกำหนดคะแนนให้ตัวเลือกแต่ละรายการเพื่อสะท้อนความเกี่ยวข้องและคุณภาพ ซึ่งช่วยในการเลือกคำตอบหรือเอกสารที่ดีที่สุดให้แก่ผู้ใช้

การใช้ LLM เพื่อจัดอันดับใหม่และให้คะแนนช่วยให้ระบบนำเสนอข้อมูลที่แม่นยำและเกี่ยวข้องกับบริบทมากขึ้น พร้อมยกระดับประสบการณ์โดยรวมของผู้ใช้

ตัวอย่างวิธีที่ตัวแทนท่องเที่ยวอาจใช้โมเดลภาษาขนาดใหญ่ (LLM) เพื่อจัดอันดับใหม่และให้คะแนนจุดหมายปลายทางตามความชอบของผู้ใช้ใน Python มีดังนี้:

#### สถานการณ์ - การเดินทางตามความชอบ

ตัวแทนท่องเที่ยวต้องการแนะนำจุดหมายปลายทางที่ดีที่สุดให้แก่ลูกค้าตามความชอบของลูกค้า LLM จะช่วยจัดอันดับและให้คะแนนจุดหมายปลายทางใหม่ เพื่อให้แสดงตัวเลือกที่เกี่ยวข้องมากที่สุด

#### ขั้นตอน:

1. รวบรวมความชอบของผู้ใช้
2. ดึงรายการจุดหมายปลายทางที่เป็นไปได้
3. ใช้ LLM จัดอันดับและให้คะแนนจุดหมายปลายทางใหม่ตามความชอบของผู้ใช้

วิธีปรับตัวอย่างก่อนหน้าให้ใช้ Azure OpenAI Services มีดังนี้:

#### ข้อกำหนด

1. คุณต้องมีการสมัครใช้งาน Azure
2. สร้างทรัพยากร Azure OpenAI และรับคีย์ API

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

1. **การเริ่มต้น**: คลาส `TravelAgent` จะเริ่มต้นด้วยรายการจุดหมายปลายทางที่เป็นไปได้ ซึ่งแต่ละรายการมีแอตทริบิวต์ เช่น ชื่อและคำอธิบาย

2. **การรับคำแนะนำ (`get_recommendations` เมธอด)**: เมธอดนี้สร้างพรอมป์ต์สำหรับบริการ Azure OpenAI ตามความชอบของผู้ใช้ และส่งคำขอ HTTP POST ไปยัง Azure OpenAI API เพื่อรับรายการจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

3. **การสร้างพรอมป์ต์ (`generate_prompt` เมธอด)**: เมธอดนี้สร้างพรอมป์ต์สำหรับ Azure OpenAI โดยรวมความชอบของผู้ใช้และรายการจุดหมายปลายทางไว้ด้วย พรอมป์ต์จะแนะนำโมเดลให้จัดอันดับและให้คะแนนจุดหมายปลายทางใหม่ตามความชอบที่ระบุ

4. **การเรียก API**: ไลบรารี `requests` ใช้ส่งคำขอ HTTP POST ไปยังปลายทาง Azure OpenAI API การตอบกลับจะมีรายการจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

5. **ตัวอย่างการใช้งาน**: ตัวแทนท่องเที่ยวรวบรวมความชอบของผู้ใช้ (เช่น สนใจเที่ยวชมสถานที่และวัฒนธรรมที่หลากหลาย) จากนั้นใช้บริการ Azure OpenAI เพื่อรับคำแนะนำจุดหมายปลายทางที่จัดอันดับใหม่และให้คะแนนแล้ว

อย่าลืมแทนที่ `your_azure_openai_api_key` ด้วยคีย์ Azure OpenAI API จริงของคุณ และแทนที่ `https://your-endpoint.com/...` ด้วย URL ปลายทางจริงของการปรับใช้ Azure OpenAI ของคุณ

การใช้ LLM เพื่อจัดอันดับใหม่และให้คะแนนช่วยให้ตัวแทนท่องเที่ยวให้คำแนะนำการเดินทางที่เหมาะกับแต่ละบุคคลและเกี่ยวข้องมากขึ้นแก่ลูกค้า ซึ่งช่วยยกระดับประสบการณ์โดยรวม

### RAG: เทคนิคการพรอมป์ต์เทียบกับเครื่องมือ

การสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) สามารถเป็นได้ทั้งเทคนิคการพรอมป์ต์และเครื่องมือในการพัฒนาตัวแทน AI การเข้าใจความแตกต่างระหว่างสองรูปแบบนี้จะช่วยให้คุณใช้ RAG ในโครงการต่าง ๆ ได้อย่างมีประสิทธิภาพยิ่งขึ้น

#### RAG ในฐานะเทคนิคการพรอมป์ต์

**คืออะไร?**

- ในฐานะเทคนิคการพรอมป์ต์ RAG คือการกำหนดคำค้นหรือพรอมป์ต์เฉพาะเพื่อชี้นำการดึงข้อมูลที่เกี่ยวข้องจากคลังข้อมูลหรือฐานข้อมูลขนาดใหญ่ จากนั้นจึงนำข้อมูลนี้ไปใช้สร้างคำตอบหรือการดำเนินการ

**วิธีการทำงาน:**

1. **กำหนดพรอมป์ต์**: สร้างพรอมป์ต์หรือคำค้นที่มีโครงสร้างดี โดยอิงจากงานที่ต้องทำหรือข้อมูลป้อนเข้าจากผู้ใช้
2. **ดึงข้อมูล**: ใช้พรอมป์ต์ค้นหาข้อมูลที่เกี่ยวข้องจากฐานความรู้หรือชุดข้อมูลที่มีอยู่แล้ว
3. **สร้างคำตอบ**: ผสานข้อมูลที่ดึงมาเข้ากับโมเดล AI เชิงสร้างสรรค์ เพื่อสร้างคำตอบที่ครอบคลุมและสอดคล้องกัน

**ตัวอย่างในตัวแทนท่องเที่ยว**:

- ข้อมูลป้อนเข้าจากผู้ใช้: "ฉันอยากไปเที่ยวพิพิธภัณฑ์ในปารีส"
- พรอมป์ต์: "ค้นหาพิพิธภัณฑ์ชั้นนำในปารีส"
- ข้อมูลที่ดึงมา: รายละเอียดเกี่ยวกับพิพิธภัณฑ์ลูฟวร์ Musée d'Orsay และอื่น ๆ
- คำตอบที่สร้างขึ้น: "นี่คือพิพิธภัณฑ์ชั้นนำบางแห่งในปารีส: พิพิธภัณฑ์ลูฟวร์ Musée d'Orsay และ Centre Pompidou"

#### RAG ในฐานะเครื่องมือ

**คืออะไร?**

- ในฐานะเครื่องมือ RAG คือระบบแบบผสานรวมที่ทำให้กระบวนการดึงข้อมูลและสร้างคำตอบเป็นไปโดยอัตโนมัติ ช่วยให้นักพัฒนานำฟังก์ชัน AI ที่ซับซ้อนไปใช้ได้ง่ายขึ้น โดยไม่ต้องเขียนพรอมป์ต์ด้วยตนเองสำหรับทุกคำค้น

**วิธีการทำงาน:**

1. **การผสานรวม**: ฝัง RAG ไว้ในสถาปัตยกรรมของตัวแทน AI เพื่อให้จัดการงานดึงข้อมูลและสร้างคำตอบได้โดยอัตโนมัติ
2. **การทำงานอัตโนมัติ**: เครื่องมือจัดการกระบวนการทั้งหมด ตั้งแต่รับข้อมูลป้อนเข้าจากผู้ใช้ไปจนถึงสร้างคำตอบสุดท้าย โดยไม่ต้องใช้พรอมป์ต์ที่ระบุไว้อย่างชัดเจนในแต่ละขั้นตอน
3. **ประสิทธิภาพ**: เพิ่มประสิทธิภาพการทำงานของตัวแทนด้วยการทำให้กระบวนการดึงข้อมูลและสร้างคำตอบคล่องตัวยิ่งขึ้น ส่งผลให้ตอบได้รวดเร็วและแม่นยำขึ้น

**ตัวอย่างในตัวแทนท่องเที่ยว**:

- ข้อมูลป้อนเข้าจากผู้ใช้: "ฉันอยากไปเที่ยวพิพิธภัณฑ์ในปารีส"
- เครื่องมือ RAG: ดึงข้อมูลเกี่ยวกับพิพิธภัณฑ์โดยอัตโนมัติและสร้างคำตอบ
- คำตอบที่สร้างขึ้น: "นี่คือพิพิธภัณฑ์ชั้นนำบางแห่งในปารีส: พิพิธภัณฑ์ลูฟวร์ Musée d'Orsay และ Centre Pompidou"

### การเปรียบเทียบ

| ประเด็น                 | เทคนิคการพรอมป์ต์                                        | เครื่องมือ                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ทำด้วยตนเองเทียบกับอัตโนมัติ**| กำหนดพรอมป์ต์ด้วยตนเองสำหรับคำค้นแต่ละรายการ               | กระบวนการดึงข้อมูลและสร้างคำตอบแบบอัตโนมัติ       |
| **การควบคุม**            | ควบคุมกระบวนการดึงข้อมูลได้มากกว่า             | ทำให้กระบวนการดึงข้อมูลและสร้างคำตอบคล่องตัวและเป็นอัตโนมัติ|
| **ความยืดหยุ่น**        | ปรับแต่งพรอมป์ต์ให้ตรงกับความต้องการเฉพาะได้      | มีประสิทธิภาพมากกว่าสำหรับการนำไปใช้ในวงกว้าง       |
| **ความซับซ้อน**         | ต้องเขียนและปรับแต่งพรอมป์ต์                  | ผสานรวมเข้ากับสถาปัตยกรรมของตัวแทน AI ได้ง่ายกว่า |

### ตัวอย่างเชิงปฏิบัติ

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

การประเมินความเกี่ยวข้องเป็นส่วนสำคัญของประสิทธิภาพตัวแทน AI เพราะช่วยให้มั่นใจว่าข้อมูลที่ตัวแทนดึงมาและสร้างขึ้นนั้นเหมาะสม ถูกต้อง และเป็นประโยชน์ต่อผู้ใช้ มาดูวิธีประเมินความเกี่ยวข้องในตัวแทน AI รวมถึงตัวอย่างและเทคนิคที่นำไปใช้ได้จริง

#### แนวคิดหลักในการประเมินความเกี่ยวข้อง

1. **การรับรู้บริบท**:
   - ตัวแทนต้องเข้าใจบริบทของคำค้นจากผู้ใช้ เพื่อดึงข้อมูลที่เกี่ยวข้องและสร้างคำตอบที่ตรงประเด็น
   - ตัวอย่าง: หากผู้ใช้ถามว่า "ร้านอาหารที่ดีที่สุดในปารีส" ตัวแทนควรพิจารณาความชอบของผู้ใช้ เช่น ประเภทอาหารและงบประมาณ

2. **ความถูกต้อง**:
   - ข้อมูลที่ตัวแทนนำเสนอควรถูกต้องตามข้อเท็จจริงและเป็นปัจจุบัน
   - ตัวอย่าง: แนะนำร้านอาหารที่เปิดให้บริการอยู่ในขณะนี้และมีรีวิวดี แทนตัวเลือกที่ข้อมูลล้าสมัยหรือปิดไปแล้ว

3. **เจตนาของผู้ใช้**:
   - ตัวแทนควรอนุมานเจตนาที่อยู่เบื้องหลังคำค้นของผู้ใช้ เพื่อให้ข้อมูลที่เกี่ยวข้องมากที่สุด
   - ตัวอย่าง: หากผู้ใช้ถามหา "โรงแรมราคาประหยัด" ตัวแทนควรให้ความสำคัญกับตัวเลือกราคาไม่แพง

4. **วงจรป้อนกลับ**:
   - การรวบรวมและวิเคราะห์ความคิดเห็นของผู้ใช้อย่างต่อเนื่องช่วยให้ตัวแทนปรับปรุงกระบวนการประเมินความเกี่ยวข้องได้
   - ตัวอย่าง: นำคะแนนและความคิดเห็นของผู้ใช้เกี่ยวกับคำแนะนำก่อนหน้ามาปรับปรุงคำตอบในอนาคต

#### เทคนิคเชิงปฏิบัติสำหรับประเมินความเกี่ยวข้อง

1. **การให้คะแนนความเกี่ยวข้อง**:
   - กำหนดคะแนนความเกี่ยวข้องให้รายการที่ดึงมาแต่ละรายการ โดยพิจารณาว่าตรงกับคำค้นและความชอบของผู้ใช้มากน้อยเพียงใด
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
   - รวบรวมความคิดเห็นของผู้ใช้เกี่ยวกับคำแนะนำที่ให้ไป แล้วนำมาใช้ปรับการประเมินความเกี่ยวข้องในอนาคต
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

ต่อไปนี้เป็นตัวอย่างเชิงปฏิบัติว่า Travel Agent สามารถประเมินความเกี่ยวข้องของคำแนะนำการเดินทางได้อย่างไร:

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

### การค้นหาตามเจตนา

การค้นหาตามเจตนาคือการทำความเข้าใจและตีความจุดประสงค์หรือเป้าหมายที่อยู่เบื้องหลังคำค้นของผู้ใช้ เพื่อดึงข้อมูลที่เกี่ยวข้องและเป็นประโยชน์ที่สุด รวมถึงสร้างคำตอบที่ตรงตามความต้องการ แนวทางนี้ไม่ได้หยุดอยู่แค่การจับคู่คำสำคัญ แต่เน้นทำความเข้าใจความต้องการและบริบทที่แท้จริงของผู้ใช้

#### แนวคิดหลักในการค้นหาตามเจตนา

1. **การทำความเข้าใจเจตนาของผู้ใช้**:
   - เจตนาของผู้ใช้แบ่งได้เป็นสามประเภทหลัก ได้แก่ การแสวงหาข้อมูล การนำทาง และการทำธุรกรรม
     - **เจตนาเพื่อแสวงหาข้อมูล**: ผู้ใช้ต้องการค้นหาข้อมูลเกี่ยวกับหัวข้อหนึ่ง (เช่น "พิพิธภัณฑ์ที่ดีที่สุดในปารีสมีที่ไหนบ้าง").
     - **เจตนาเพื่อการนำทาง**: ผู้ใช้ต้องการไปยังเว็บไซต์หรือหน้าเว็บที่เฉพาะเจาะจง (เช่น "เว็บไซต์อย่างเป็นทางการของพิพิธภัณฑ์ลูฟวร์").
     - **เจตนาเพื่อทำธุรกรรม**: ผู้ใช้มีเป้าหมายที่จะทำธุรกรรม เช่น จองเที่ยวบินหรือซื้อสินค้า (เช่น "จองเที่ยวบินไปปารีส").

2. **การรับรู้บริบท**:
   - การวิเคราะห์บริบทของคำค้นจากผู้ใช้ช่วยระบุเจตนาของผู้ใช้ได้อย่างแม่นยำ ซึ่งรวมถึงการพิจารณาการโต้ตอบก่อนหน้า ความชอบของผู้ใช้ และรายละเอียดเฉพาะของคำค้นปัจจุบัน

3. **การประมวลผลภาษาธรรมชาติ (NLP)**:
   - มีการใช้เทคนิค NLP เพื่อทำความเข้าใจและตีความคำค้นภาษาธรรมชาติที่ผู้ใช้ส่งมา ซึ่งรวมถึงงานต่าง ๆ เช่น การรู้จำเอนทิตี การวิเคราะห์ความรู้สึก และการแยกวิเคราะห์คำค้น

4. **การปรับให้เหมาะกับแต่ละบุคคล**:
   - การปรับผลการค้นหาให้เหมาะกับประวัติ ความชอบ และความคิดเห็นของผู้ใช้ ช่วยเพิ่มความเกี่ยวข้องของข้อมูลที่ดึงมา

#### ตัวอย่างเชิงปฏิบัติ: การค้นหาตามเจตนาในตัวแทนท่องเที่ยว

ลองใช้ Travel Agent เป็นตัวอย่างเพื่อดูวิธีนำการค้นหาตามเจตนาไปใช้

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

4. **ค้นหาและปรับแต่งผลลัพธ์ให้เหมาะกับผู้ใช้**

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

เอเจนต์สร้างโค้ดใช้โมเดล AI เชิงกำเนิดเพื่อเขียนและเรียกใช้โค้ด เอเจนต์เหล่านี้แก้ปัญหาที่ซับซ้อน ทำงานต่าง ๆ โดยอัตโนมัติ และให้ข้อมูลเชิงลึกที่เป็นประโยชน์ได้ด้วยการสร้างและเรียกใช้โค้ดในภาษาการเขียนโปรแกรมต่าง ๆ

#### การประยุกต์ใช้งานจริง

1. **การสร้างโค้ดอัตโนมัติ**: สร้างโค้ดส่วนย่อยสำหรับงานเฉพาะ เช่น การวิเคราะห์ข้อมูล การดึงข้อมูลจากเว็บ หรือแมชชีนเลิร์นนิง
2. **SQL ในฐานะ RAG**: ใช้คำสั่ง SQL เพื่อดึงและจัดการข้อมูลจากฐานข้อมูล
3. **การแก้ปัญหา**: สร้างและเรียกใช้โค้ดเพื่อแก้ปัญหาเฉพาะ เช่น การปรับอัลกอริทึมให้เหมาะสมหรือการวิเคราะห์ข้อมูล

#### ตัวอย่าง: เอเจนต์สร้างโค้ดสำหรับวิเคราะห์ข้อมูล

ลองนึกภาพว่าคุณกำลังออกแบบเอเจนต์สร้างโค้ด ตัวอย่างการทำงานมีดังนี้:

1. **งาน**: วิเคราะห์ชุดข้อมูลเพื่อระบุแนวโน้มและรูปแบบ
2. **ขั้นตอน**:
   - โหลดชุดข้อมูลลงในเครื่องมือวิเคราะห์ข้อมูล
   - สร้างคำสั่ง SQL เพื่อกรองและรวบรวมข้อมูล
   - เรียกใช้คำสั่งและดึงผลลัพธ์
   - ใช้ผลลัพธ์เพื่อสร้างภาพข้อมูลและข้อมูลเชิงลึก
3. **ทรัพยากรที่จำเป็น**: สิทธิ์เข้าถึงชุดข้อมูล เครื่องมือวิเคราะห์ข้อมูล และความสามารถในการใช้ SQL
4. **ประสบการณ์**: ใช้ผลการวิเคราะห์ที่ผ่านมาเพื่อปรับปรุงความแม่นยำและความเกี่ยวข้องของการวิเคราะห์ในอนาคต

### ตัวอย่าง: เอเจนต์สร้างโค้ดสำหรับตัวแทนท่องเที่ยว

ในตัวอย่างนี้ เราจะออกแบบเอเจนต์สร้างโค้ดชื่อ Travel Agent เพื่อช่วยผู้ใช้วางแผนการเดินทางด้วยการสร้างและเรียกใช้โค้ด เอเจนต์นี้จัดการงานต่าง ๆ ได้ เช่น ดึงตัวเลือกการเดินทาง กรองผลลัพธ์ และรวบรวมแผนการเดินทางโดยใช้ AI เชิงกำเนิด

#### ภาพรวมของเอเจนต์สร้างโค้ด

1. **การรวบรวมความต้องการของผู้ใช้**: รวบรวมข้อมูลจากผู้ใช้ เช่น จุดหมายปลายทาง วันที่เดินทาง งบประมาณ และความสนใจ
2. **การสร้างโค้ดเพื่อดึงข้อมูล**: สร้างโค้ดส่วนย่อยเพื่อดึงข้อมูลเกี่ยวกับเที่ยวบิน โรงแรม และสถานที่ท่องเที่ยว
3. **การเรียกใช้โค้ดที่สร้างขึ้น**: เรียกใช้โค้ดที่สร้างขึ้นเพื่อดึงข้อมูลแบบเรียลไทม์
4. **การสร้างแผนการเดินทาง**: รวบรวมข้อมูลที่ดึงมาเป็นแผนการเดินทางที่ปรับให้เหมาะกับผู้ใช้
5. **การปรับตามความคิดเห็น**: รับความคิดเห็นจากผู้ใช้และสร้างโค้ดใหม่หากจำเป็น เพื่อปรับปรุงผลลัพธ์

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

4. **การสร้างแผนการเดินทาง**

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

5. **การปรับตามความคิดเห็น**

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

### ใช้ประโยชน์จากการรับรู้สภาพแวดล้อมและการให้เหตุผล

การอาศัยสคีมาของตารางสามารถช่วยปรับปรุงกระบวนการสร้างคำสั่งค้นหาได้จริง โดยใช้ประโยชน์จากการรับรู้สภาพแวดล้อมและการให้เหตุผล

ตัวอย่างวิธีดำเนินการมีดังนี้:

1. **ทำความเข้าใจสคีมา**: ระบบจะทำความเข้าใจสคีมาของตารางและใช้ข้อมูลนี้เป็นพื้นฐานในการสร้างคำสั่งค้นหา
2. **การปรับตามความคิดเห็น**: ระบบจะปรับความต้องการของผู้ใช้ตามความคิดเห็น และให้เหตุผลว่าควรปรับปรุงฟิลด์ใดในสคีมา
3. **การสร้างและเรียกใช้คำสั่งค้นหา**: ระบบจะสร้างและเรียกใช้คำสั่งค้นหาเพื่อดึงข้อมูลเที่ยวบินและโรงแรมที่อัปเดตแล้วตามความต้องการใหม่

ตัวอย่างโค้ด Python ที่ปรับปรุงแล้วและรวมแนวคิดเหล่านี้ไว้มีดังนี้:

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

#### คำอธิบาย - การจองตามความคิดเห็น

1. **การรับรู้สคีมา**: พจนานุกรม `schema` ใช้กำหนดวิธีปรับความต้องการตามความคิดเห็น โดยมีฟิลด์ต่าง ๆ เช่น `favorites` และ `avoid`พร้อมการปรับค่าที่สอดคล้องกัน
2. **การปรับความต้องการ (`adjust_based_on_feedback` เมธอด)**: เมธอดนี้ปรับความต้องการตามความคิดเห็นของผู้ใช้และสคีมา
3. **การปรับตามสภาพแวดล้อม (`adjust_based_on_environment` เมธอด)**: เมธอดนี้ปรับแต่งการปรับค่าตามสคีมาและความคิดเห็น
4. **การสร้างและเรียกใช้คำสั่งค้นหา**: ระบบจะสร้างโค้ดเพื่อดึงข้อมูลเที่ยวบินและโรงแรมที่อัปเดตแล้วตามความต้องการที่ปรับแล้ว และจำลองการเรียกใช้คำสั่งค้นหาเหล่านี้
5. **การสร้างแผนการเดินทาง**: ระบบสร้างแผนการเดินทางที่อัปเดตแล้วตามข้อมูลเที่ยวบิน โรงแรม และสถานที่ท่องเที่ยวใหม่

การทำให้ระบบรับรู้สภาพแวดล้อมและให้เหตุผลตามสคีมาช่วยให้ระบบสร้างคำสั่งค้นหาที่แม่นยำและเกี่ยวข้องมากขึ้น ซึ่งนำไปสู่คำแนะนำการเดินทางที่ดีกว่าและประสบการณ์ผู้ใช้ที่ปรับให้เหมาะกับแต่ละคนมากขึ้น

### การใช้ SQL เป็นการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) เทคนิค

SQL (ภาษาคิวรีแบบมีโครงสร้าง) เป็นเครื่องมือทรงพลังสำหรับโต้ตอบกับฐานข้อมูล เมื่อนำมาใช้เป็นส่วนหนึ่งของการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) SQL สามารถดึงข้อมูลที่เกี่ยวข้องจากฐานข้อมูลมาใช้ประกอบการจัดทำและสร้างคำตอบหรือการดำเนินการของเอเจนต์ AI ได้ มาดูกันว่า SQL สามารถใช้เป็นเทคนิค RAG ในบริบทของ Travel Agent ได้อย่างไร

#### แนวคิดหลัก

1. **การโต้ตอบกับฐานข้อมูล**:
   - ใช้ SQL เพื่อค้นหาข้อมูลในฐานข้อมูล ดึงข้อมูลที่เกี่ยวข้อง และจัดการข้อมูล
   - ตัวอย่าง: ดึงรายละเอียดเที่ยวบิน ข้อมูลโรงแรม และสถานที่ท่องเที่ยวจากฐานข้อมูลการเดินทาง

2. **การผสานรวมกับ RAG**:
   - สร้างคำสั่ง SQL ตามข้อมูลป้อนเข้าและความต้องการของผู้ใช้
   - จากนั้นนำข้อมูลที่ดึงมาใช้สร้างคำแนะนำหรือการดำเนินการที่ปรับให้เหมาะกับผู้ใช้

3. **การสร้างคำสั่งค้นหาแบบไดนามิก**:
   - เอเจนต์ AI สร้างคำสั่ง SQL แบบไดนามิกตามบริบทและความต้องการของผู้ใช้
   - ตัวอย่าง: ปรับแต่งคำสั่ง SQL เพื่อกรองผลลัพธ์ตามงบประมาณ วันที่ และความสนใจ

#### การประยุกต์ใช้งาน

- **การสร้างโค้ดอัตโนมัติ**: สร้างโค้ดส่วนย่อยสำหรับงานเฉพาะ
- **SQL ในฐานะ RAG**: ใช้คำสั่ง SQL เพื่อจัดการข้อมูล
- **การแก้ปัญหา**: สร้างและเรียกใช้โค้ดเพื่อแก้ปัญหา

**ตัวอย่าง**:
เอเจนต์วิเคราะห์ข้อมูล:

1. **งาน**: วิเคราะห์ชุดข้อมูลเพื่อค้นหาแนวโน้ม
2. **ขั้นตอน**:
   - โหลดชุดข้อมูล
   - สร้างคำสั่ง SQL เพื่อกรองข้อมูล
   - เรียกใช้คำสั่งและดึงผลลัพธ์
   - สร้างภาพข้อมูลและข้อมูลเชิงลึก
3. **ทรัพยากร**: สิทธิ์เข้าถึงชุดข้อมูลและความสามารถในการใช้ SQL
4. **ประสบการณ์**: ใช้ผลลัพธ์ที่ผ่านมาเพื่อปรับปรุงการวิเคราะห์ในอนาคต

#### ตัวอย่างการใช้งานจริง: การใช้ SQL ใน Travel Agent

1. **การรวบรวมความต้องการของผู้ใช้**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **การสร้างคำสั่ง SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **การเรียกใช้คำสั่ง SQL**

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

#### ตัวอย่างคำสั่ง SQL

1. **คำสั่งค้นหาเที่ยวบิน**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **คำสั่งค้นหาโรงแรม**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **คำสั่งค้นหาสถานที่ท่องเที่ยว**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

การใช้ SQL เป็นส่วนหนึ่งของการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG) ช่วยให้เอเจนต์ AI อย่าง Travel Agent ดึงและใช้ข้อมูลที่เกี่ยวข้องได้แบบไดนามิก เพื่อให้คำแนะนำที่แม่นยำและปรับให้เหมาะกับผู้ใช้

### ตัวอย่างของอภิปัญญา

เพื่อสาธิตการนำอภิปัญญาไปใช้ เรามาสร้างเอเจนต์อย่างง่ายที่ *ทบทวนกระบวนการตัดสินใจของตนเอง* ขณะกำลังแก้ปัญหา สำหรับตัวอย่างนี้ เราจะสร้างระบบที่เอเจนต์พยายามเลือกโรงแรมให้เหมาะสมที่สุด จากนั้นประเมินการให้เหตุผลของตนเองและปรับกลยุทธ์เมื่อทำผิดพลาดหรือเลือกได้ไม่เหมาะสมที่สุด

เราจะจำลองแนวคิดนี้ด้วยตัวอย่างพื้นฐานที่เอเจนต์เลือกโรงแรมโดยพิจารณาจากราคาและคุณภาพร่วมกัน แต่จะ “ทบทวน” การตัดสินใจของตนและปรับเปลี่ยนตามนั้น

#### ตัวอย่างนี้แสดงให้เห็นอภิปัญญาอย่างไร:

1. **การตัดสินใจเบื้องต้น**: เอเจนต์จะเลือกโรงแรมที่ราคาถูกที่สุด โดยไม่เข้าใจผลกระทบด้านคุณภาพ
2. **การทบทวนและประเมินผล**: หลังจากเลือกเบื้องต้นแล้ว เอเจนต์จะตรวจสอบว่าโรงแรมเป็นตัวเลือกที่ “แย่” หรือไม่ โดยใช้ความคิดเห็นของผู้ใช้ หากพบว่าคุณภาพของโรงแรมต่ำเกินไป ก็จะทบทวนการให้เหตุผลของตน
3. **การปรับกลยุทธ์**: เอเจนต์ปรับกลยุทธ์ตามการทบทวนของตน โดยเปลี่ยนจาก “ถูกที่สุด” เป็น “highest_qualityhighest_quality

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
- ประเมินตัวเลือกและกระบวนการตัดสินใจก่อนหน้าของตน
- ปรับกลยุทธ์ตามการทบทวนนั้น ซึ่งก็คือการใช้อภิปัญญาในทางปฏิบัติ

นี่เป็นรูปแบบอภิปัญญาอย่างง่ายที่ระบบสามารถปรับกระบวนการให้เหตุผลของตนตามความคิดเห็นจากภายในได้

### บทสรุป

อภิปัญญาเป็นเครื่องมือทรงพลังที่ช่วยเพิ่มขีดความสามารถของเอเจนต์ AI ได้อย่างมาก การผสานกระบวนการอภิปัญญาช่วยให้คุณออกแบบเอเจนต์ที่ฉลาด ปรับตัวได้ และมีประสิทธิภาพยิ่งขึ้น ใช้แหล่งข้อมูลเพิ่มเติมเพื่อศึกษาโลกอันน่าสนใจของอภิปัญญาในเอเจนต์ AI ต่อไป

### มีคำถามเพิ่มเติมเกี่ยวกับรูปแบบการออกแบบอภิปัญญาหรือไม่?

เข้าร่วม [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่น ๆ เข้าร่วมช่วงเวลาพบผู้สอน และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents ของคุณ

## บทเรียนก่อนหน้า

[รูปแบบการออกแบบหลายเอเจนต์](../08-multi-agent/README.md)

## บทเรียนถัดไป

[AI Agents ในสภาพแวดล้อมการใช้งานจริง](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->