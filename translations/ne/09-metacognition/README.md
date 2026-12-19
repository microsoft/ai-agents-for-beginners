[![बहु-एजेन्ट डिजाइन](../../../translated_images/ne/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(यो पाठको भिडियो हेर्न माथिको छविमा क्लिक गर्नुहोस्)_
# एआई एजेन्टहरूमा मेटाकग्निसन

## परिचय

यो [Python notebook](./code_samples/09-python-agent-framework.ipynb) तपाईंको CLI साइन-इन प्रयोग गरेर Foundry परियोजनामा चल्छ। [पाठ्यक्रम सेटअप](../00-course-setup/README.md#verify-your-setup)हेर्नुहोस्; तल छुट्टै उदाहरणमा देखाइएको API कुञ्जी नोटबुकका लागि आवश्यक छैन।

एआई एजेन्टहरूमा मेटाकग्निसनसम्बन्धी पाठमा स्वागत छ! यो अध्याय एआई एजेन्टहरूले आफ्नै सोच्ने प्रक्रियाबारे कसरी सोच्न सक्छन् भन्ने जिज्ञासा भएका शुरुआतीहरूका लागि तयार गरिएको हो। यो पाठको अन्त्यसम्ममा तपाईंले मुख्य अवधारणाहरू बुझ्नुहुनेछ र एआई एजेन्ट डिजाइनमा मेटाकग्निसन लागू गर्न व्यावहारिक उदाहरणहरू पाउनुहुनेछ।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईं सक्षम हुनुहुनेछ:

1. एजेन्ट परिभाषामा तर्क चक्रका प्रभावहरू बुझ्न।
2. आफैँलाई सच्याउने एजेन्टहरूलाई सहयोग गर्न योजना र मूल्याङ्कनका प्रविधिहरू प्रयोग गर्न।
3. काम पूरा गर्न कोड चलाउन सक्ने आफ्नै एजेन्टहरू सिर्जना गर्न।

## मेटाकग्निसनको परिचय

मेटाकग्निसन भन्नाले आफ्नै सोचबारे सोच्ने उच्च-स्तरीय संज्ञानात्मक प्रक्रियाहरूलाई जनाउँछ। एआई एजेन्टहरूका हकमा यसको अर्थ आत्म-जागरूकता र विगतका अनुभवका आधारमा आफ्ना कार्यहरूको मूल्याङ्कन र समायोजन गर्न सक्नु हो। मेटाकग्निसन, अर्थात् “सोचबारे सोच्नु”, एजेन्टिक एआई प्रणालीहरूको विकासमा एउटा महत्त्वपूर्ण अवधारणा हो। यसमा एआई प्रणालीहरू आफ्नै आन्तरिक प्रक्रियाबारे सचेत हुने र सोहीअनुसार आफ्नो व्यवहार निगरानी, नियमन तथा अनुकूलन गर्न सक्ने कुरा पर्छ। हामीले पनि परिस्थिति बुझ्दा वा कुनै समस्यालाई हेर्दा यस्तै गर्छौँ। यो आत्म-जागरूकताले एआई प्रणालीहरूलाई अझ राम्रा निर्णय लिन, त्रुटिहरू पहिचान गर्न र समयसँगै आफ्नो कार्यसम्पादन सुधार्न मद्दत गर्न सक्छ—यसले फेरि ट्युरिङ परीक्षण र एआईले कब्जा जमाउने हो कि होइन भन्ने बहससँग जोड्छ।

एजेन्टिक एआई प्रणालीहरूको सन्दर्भमा, मेटाकग्निसनले यस्ता विभिन्न चुनौतीहरू समाधान गर्न मद्दत गर्न सक्छ:
- पारदर्शिता: एआई प्रणालीहरूले आफ्नो तर्क र निर्णयहरू व्याख्या गर्न सक्ने कुरा सुनिश्चित गर्ने।
- तर्क: जानकारी संश्लेषण गर्ने र उचित निर्णय लिने एआई प्रणालीहरूको क्षमता बढाउने।
- अनुकूलन: एआई प्रणालीहरूलाई नयाँ वातावरण र बदलिँदो परिस्थितिअनुसार समायोजन हुन दिने।
- प्रत्यक्षण: आफ्नो वातावरणबाट प्राप्त डेटालाई पहिचान र व्याख्या गर्ने एआई प्रणालीहरूको शुद्धता सुधार्ने।

### मेटाकग्निसन भनेको के हो?

मेटाकग्निसन, अर्थात् “सोचबारे सोच्नु”, आत्म-जागरूकता र आफ्ना संज्ञानात्मक प्रक्रियाहरूको आत्म-नियमन समेट्ने उच्च-स्तरीय संज्ञानात्मक प्रक्रिया हो। एआईको क्षेत्रमा मेटाकग्निसनले एजेन्टहरूलाई आफ्ना रणनीति र कार्यहरूको मूल्याङ्कन तथा अनुकूलन गर्न सक्षम बनाउँछ, जसले समस्या समाधान र निर्णय गर्ने क्षमता सुधार्छ। मेटाकग्निसन बुझेर तपाईं अझ बुद्धिमान मात्र नभई बढी अनुकूलनशील र प्रभावकारी एआई एजेन्टहरू डिजाइन गर्न सक्नुहुन्छ। वास्तविक मेटाकग्निसनमा एआईले आफ्नै तर्क प्रक्रियाबारे स्पष्ट रूपमा तर्क गरिरहेको देखिन्छ।

उदाहरण: “मैले सस्ता उडानलाई प्राथमिकता दिएँ, किनकि… कतै सीधा उडान छुटिरहेको त छैन, फेरि जाँच गर्छु।”
उसले कुनै खास मार्ग किन वा कसरी रोज्यो भन्ने कुराको अभिलेख राख्ने।
- अघिल्लो पटक प्रयोगकर्ताको प्राथमिकतामा अत्यधिक भर परेकाले गल्ती भएको कुरा टिपोट गर्ने र अन्तिम सिफारिस मात्र होइन, निर्णय गर्ने रणनीति नै बदल्ने।
- “प्रयोगकर्ताले ‘अत्यधिक भीडभाड’ भनेको देख्दा, केही आकर्षणहरू हटाउने मात्र होइन, ‘प्रमुख आकर्षण’ छान्ने मेरो तरिका नै त्रुटिपूर्ण छ कि भनेर पनि सोच्नुपर्छ, किनकि म सधैँ लोकप्रियताका आधारमा क्रम निर्धारण गर्छु।” जस्ता ढाँचाहरू पहिचान गर्ने।

### एआई एजेन्टहरूमा मेटाकग्निसनको महत्त्व

धेरै कारणले एआई एजेन्ट डिजाइनमा मेटाकग्निसनले महत्त्वपूर्ण भूमिका खेल्छ:

![मेटाकग्निसनको महत्त्व](../../../translated_images/ne/importance-of-metacognition.b381afe9aae352f7.webp)

- आत्म-चिन्तन: एजेन्टहरूले आफ्नै कार्यसम्पादन मूल्याङ्कन गरी सुधार गर्नुपर्ने क्षेत्रहरू पहिचान गर्न सक्छन्।
- अनुकूलनशीलता: एजेन्टहरूले विगतका अनुभव र बदलिँदो वातावरणका आधारमा आफ्ना रणनीतिहरू परिमार्जन गर्न सक्छन्।
- त्रुटि सुधार: एजेन्टहरूले स्वायत्त रूपमा त्रुटिहरू पत्ता लगाएर सच्याउन सक्छन्, जसले अझ सही नतिजा दिन्छ।
- स्रोत व्यवस्थापन: एजेन्टहरूले आफ्ना कार्यहरूको योजना र मूल्याङ्कन गरेर समय र कम्प्युटिङ शक्ति जस्ता स्रोतहरूको उपयोग अनुकूल बनाउन सक्छन्।

## एआई एजेन्टका घटकहरू

मेटाकग्निटिभ प्रक्रियाहरूमा प्रवेश गर्नुअघि, एआई एजेन्टका आधारभूत घटकहरू बुझ्नु आवश्यक छ। एआई एजेन्टमा सामान्यतया यी कुराहरू हुन्छन्:

- व्यक्तित्व: एजेन्टको व्यक्तित्व र विशेषताहरू, जसले उसले प्रयोगकर्तासँग कसरी अन्तरक्रिया गर्छ भन्ने निर्धारण गर्छ।
- उपकरणहरू: एजेन्टले गर्न सक्ने क्षमता र कार्यहरू।
- सीपहरू: एजेन्टसँग भएको ज्ञान र विशेषज्ञता।

यी घटकहरूले मिलेर विशेष कामहरू गर्न सक्ने “विशेषज्ञता एकाइ” बनाउँछन्।

**उदाहरण**:
यस्तो ट्राभल एजेन्ट सेवाको कल्पना गर्नुहोस्, जसले तपाईंको बिदाको योजना बनाउनुका साथै वास्तविक-समयको डेटा र ग्राहकहरूको अघिल्ला यात्राका अनुभवका आधारमा आफ्नो मार्ग पनि समायोजन गर्छ।

### उदाहरण: ट्राभल एजेन्ट सेवामा मेटाकग्निसन

तपाईं एआई-सञ्चालित ट्राभल एजेन्ट सेवा डिजाइन गर्दै हुनुहुन्छ भनी कल्पना गर्नुहोस्। “Travel Agent” नामको यो एजेन्टले प्रयोगकर्ताहरूलाई बिदाको योजना बनाउन सघाउँछ। मेटाकग्निसन समावेश गर्न, Travel Agent ले आत्म-जागरूकता र विगतका अनुभवका आधारमा आफ्ना कार्यहरूको मूल्याङ्कन र समायोजन गर्नुपर्छ। मेटाकग्निसनले यसमा कसरी भूमिका खेल्न सक्छ भन्ने यहाँ देखाइएको छ:

#### हालको काम

हालको काम भनेको प्रयोगकर्तालाई पेरिस यात्राको योजना बनाउन मद्दत गर्नु हो।

#### काम पूरा गर्ने चरणहरू

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन गर्ने**: प्रयोगकर्तालाई यात्राका मिति, बजेट र रुचिबारे सोध्ने (जस्तै, सङ्ग्रहालय, परिकार, किनमेल)र कुनै विशेष आवश्यकताबारे सोध्ने।
2. **जानकारी प्राप्त गर्ने**: प्रयोगकर्ताका प्राथमिकतासँग मेल खाने उडान विकल्प, बस्ने ठाउँ, आकर्षण र रेस्टुरेन्टहरू खोज्ने।
3. **सिफारिसहरू तयार गर्ने**: उडान विवरण, होटल बुकिङ र सुझाइएका गतिविधिसहित व्यक्तिगत यात्रा-कार्यक्रम दिने।
4. **प्रतिक्रियाका आधारमा समायोजन गर्ने**: सिफारिसबारे प्रयोगकर्ताको प्रतिक्रिया माग्ने र आवश्यक समायोजन गर्ने।

#### आवश्यक स्रोतहरू

- उडान र होटल बुकिङ डेटाबेसमा पहुँच।
- पेरिसका आकर्षण र रेस्टुरेन्टसम्बन्धी जानकारी।
- अघिल्ला अन्तरक्रियाबाट प्राप्त प्रयोगकर्ता प्रतिक्रियाको डेटा।

#### अनुभव र आत्म-चिन्तन

Travel Agent ले आफ्नो कार्यसम्पादन मूल्याङ्कन गर्न र विगतका अनुभवबाट सिक्न मेटाकग्निसन प्रयोग गर्छ। उदाहरणका लागि:

1. **प्रयोगकर्ताको प्रतिक्रिया विश्लेषण गर्ने**: Travel Agent ले कुन सिफारिसहरू मन पराइए र कुन मन पराइएनन् भनेर निर्धारण गर्न प्रयोगकर्ताको प्रतिक्रिया समीक्षा गर्छ। त्यसअनुसार भविष्यका सुझावहरू समायोजन गर्छ।
2. **अनुकूलनशीलता**: यदि प्रयोगकर्ताले पहिले भीडभाड हुने ठाउँ मन नपर्ने बताएका छन् भने, Travel Agent ले भविष्यमा व्यस्त समयमा लोकप्रिय पर्यटकीय स्थल सिफारिस गर्नबाट जोगिन्छ।
3. **त्रुटि सुधार**: यदि Travel Agent ले पहिलेको बुकिङमा पूर्ण रूपमा भरिएको होटल सुझाउनेजस्तो गल्ती गरेको थियो भने, सिफारिस गर्नुअघि उपलब्धता अझ कडाइका साथ जाँच्न सिक्छ।

#### व्यावहारिक विकासकर्ता उदाहरण

मेटाकग्निसन समावेश गर्दा Travel Agent को कोड कस्तो देखिन सक्छ भन्ने एउटा सरल उदाहरण यहाँ छ:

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

#### मेटाकग्निसन किन महत्त्वपूर्ण छ

- **आत्म-चिन्तन**: एजेन्टहरूले आफ्नो कार्यसम्पादन विश्लेषण गरी सुधार गर्नुपर्ने क्षेत्रहरू पहिचान गर्न सक्छन्।
- **अनुकूलनशीलता**: एजेन्टहरूले प्रतिक्रिया र बदलिँदो परिस्थितिका आधारमा रणनीतिहरू परिमार्जन गर्न सक्छन्।
- **त्रुटि सुधार**: एजेन्टहरूले स्वायत्त रूपमा गल्तीहरू पत्ता लगाएर सच्याउन सक्छन्।
- **स्रोत व्यवस्थापन**: एजेन्टहरूले समय र कम्प्युटिङ शक्तिजस्ता स्रोतहरूको उपयोग अनुकूल बनाउन सक्छन्।

मेटाकग्निसन समावेश गरेर Travel Agent ले अझ व्यक्तिगत र सही यात्रा सिफारिसहरू दिन सक्छ, जसले समग्र प्रयोगकर्ता अनुभव सुधार्छ।

---

## २. एजेन्टहरूमा योजना बनाउने

योजना बनाउनु एआई एजेन्टको व्यवहारको महत्त्वपूर्ण पक्ष हो। यसमा हालको अवस्था, स्रोत र सम्भावित अवरोधहरू विचार गर्दै लक्ष्य हासिल गर्न आवश्यक चरणहरूको रूपरेखा तयार गरिन्छ।

### योजना बनाउने तत्वहरू

- **हालको काम**: कामलाई स्पष्ट रूपमा परिभाषित गर्ने।
- **काम पूरा गर्ने चरणहरू**: कामलाई व्यवस्थापन गर्न सकिने चरणहरूमा विभाजन गर्ने।
- **आवश्यक स्रोतहरू**: आवश्यक स्रोतहरू पहिचान गर्ने।
- **अनुभव**: योजना बनाउन विगतका अनुभव उपयोग गर्ने।

**उदाहरण**:
प्रयोगकर्तालाई प्रभावकारी रूपमा यात्राको योजना बनाउन सघाउन Travel Agent ले चाल्नुपर्ने चरणहरू यहाँ छन्:

### Travel Agent का चरणहरू

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन गर्ने**
   - प्रयोगकर्तालाई यात्राका मिति, बजेट, रुचि र कुनै विशेष आवश्यकताबारे सोध्ने।
   - उदाहरण: “तपाईं कहिले यात्रा गर्ने योजना बनाउँदै हुनुहुन्छ?” “तपाईंको बजेटको दायरा कति हो?” “बिदामा तपाईंलाई कस्ता गतिविधि मन पर्छन्?”

2. **जानकारी प्राप्त गर्ने**
   - प्रयोगकर्ताका प्राथमिकताका आधारमा उपयुक्त यात्रा विकल्पहरू खोज्ने।
   - **उडानहरू**: प्रयोगकर्ताको बजेट र मनपर्ने यात्रा मितिभित्र उपलब्ध उडानहरू खोज्ने।
   - **बस्ने ठाउँहरू**: स्थान, मूल्य र सुविधासम्बन्धी प्रयोगकर्ताका प्राथमिकतासँग मेल खाने होटल वा भाडाका आवास खोज्ने।
   - **आकर्षण र रेस्टुरेन्टहरू**: प्रयोगकर्ताका रुचिसँग मेल खाने लोकप्रिय आकर्षण, गतिविधि र खानपिनका विकल्पहरू पहिचान गर्ने।

3. **सिफारिसहरू तयार गर्ने**
   - प्राप्त जानकारीलाई व्यक्तिगत यात्रा-कार्यक्रममा समेट्ने।
   - उडान विकल्प, होटल बुकिङ र सुझाइएका गतिविधिजस्ता विवरण दिने र सिफारिसहरू प्रयोगकर्ताका प्राथमिकताअनुसार बनाउने।

4. **प्रयोगकर्तालाई यात्रा-कार्यक्रम प्रस्तुत गर्ने**
   - प्रस्तावित यात्रा-कार्यक्रम समीक्षा गर्न प्रयोगकर्तासँग साझा गर्ने।
   - उदाहरण: “पेरिस यात्राका लागि सुझाइएको यात्रा-कार्यक्रम यहाँ छ। यसमा उडानका विवरण, होटल बुकिङ र सिफारिस गरिएका गतिविधि तथा रेस्टुरेन्टहरूको सूची छ। तपाईंको विचार बताउनुहोस्!"

5. **प्रतिक्रिया सङ्कलन गर्ने**
   - प्रस्तावित यात्रा-कार्यक्रमबारे प्रयोगकर्ताको प्रतिक्रिया माग्ने।
   - उदाहरण: “उडानका विकल्पहरू मन परे?” “होटल तपाईंको आवश्यकताअनुसार छ?” “थप्न वा हटाउन चाहनुभएको कुनै गतिविधि छ?”

6. **प्रतिक्रियाका आधारमा समायोजन गर्ने**
   - प्रयोगकर्ताको प्रतिक्रियाका आधारमा यात्रा-कार्यक्रम परिमार्जन गर्ने।
   - प्रयोगकर्ताका प्राथमिकतासँग अझ राम्रोसँग मेल गराउन उडान, आवास र गतिविधिसम्बन्धी सिफारिसमा आवश्यक परिवर्तन गर्ने।

7. **अन्तिम पुष्टि**
   - अन्तिम पुष्टिका लागि अद्यावधिक गरिएको यात्रा-कार्यक्रम प्रयोगकर्तालाई प्रस्तुत गर्ने।
   - उदाहरण: “तपाईंको प्रतिक्रियाका आधारमा मैले समायोजन गरेको छु। अद्यावधिक गरिएको यात्रा-कार्यक्रम यहाँ छ। के सबै कुरा ठीक देखिन्छ?”

8. **आरक्षण बुक र पुष्टि गर्ने**
   - प्रयोगकर्ताले यात्रा-कार्यक्रम स्वीकृत गरेपछि उडान, आवास र पहिले नै योजना गरिएका गतिविधिहरू बुक गर्ने।
   - पुष्टिका विवरणहरू प्रयोगकर्तालाई पठाउने।

9. **निरन्तर सहयोग उपलब्ध गराउने**
   - यात्राअघि र यात्राका क्रममा कुनै परिवर्तन वा थप अनुरोधमा प्रयोगकर्तालाई सहयोग गर्न उपलब्ध रहने।
   - उदाहरण: “यात्राका क्रममा थप सहयोग चाहियो भने, जुनसुकै बेला मलाई सम्पर्क गर्नुहोस्!"

### अन्तरक्रियाको उदाहरण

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

## ३. सुधारात्मक RAG प्रणाली

पहिले RAG Tool र Pre-emptive Context Load बीचको भिन्नता बुझेर सुरु गरौँ

![RAG बनाम सन्दर्भ लोड गर्ने प्रक्रिया](../../../translated_images/ne/rag-vs-context.9eae588520c00921.webp)

### पुनःप्राप्ति-संवर्धित उत्पादन (RAG)

RAG ले पुनःप्राप्ति प्रणालीलाई उत्पादन मोडेलसँग जोड्छ। प्रश्न सोधिँदा पुनःप्राप्ति प्रणालीले बाह्य स्रोतबाट सान्दर्भिक कागजात वा डेटा ल्याउँछ र उत्पादन मोडेलको इनपुटलाई समृद्ध बनाउन ती प्राप्त जानकारी प्रयोग गरिन्छ। यसले मोडेललाई अझ सही र सन्दर्भअनुकूल जवाफहरू तयार गर्न मद्दत गर्छ।

RAG प्रणालीमा एजेन्टले мэдлэгийн आधारबाट सान्दर्भिक जानकारी प्राप्त गरी उपयुक्त जवाफ वा कार्यहरू तयार गर्न प्रयोग गर्छ।

### सुधारात्मक RAG विधि

सुधारात्मक RAG विधिले त्रुटिहरू सच्याउन र एआई एजेन्टहरूको शुद्धता सुधार्न RAG प्रविधिहरू प्रयोग गर्छ। यसमा यी कुरा समावेश छन्:

1. **प्रम्प्टिङ प्रविधि**: सान्दर्भिक जानकारी प्राप्त गर्न एजेन्टलाई मार्गदर्शन गर्ने विशिष्ट प्रम्प्टहरू प्रयोग गर्ने।
2. **उपकरण**: प्राप्त जानकारीको सान्दर्भिकता मूल्याङ्कन गर्न र सही जवाफहरू तयार गर्न एजेन्टलाई सक्षम बनाउने एल्गोरिदम तथा संयन्त्रहरू लागू गर्ने।
3. **मूल्याङ्कन**: एजेन्टको कार्यसम्पादन निरन्तर मूल्याङ्कन गरी यसको शुद्धता र प्रभावकारिता सुधार्न समायोजन गर्ने।

#### उदाहरण: खोज एजेन्टमा सुधारात्मक RAG

प्रयोगकर्ताका प्रश्नको जवाफ दिन वेबबाट जानकारी प्राप्त गर्ने खोज एजेन्टलाई विचार गर्नुहोस्। सुधारात्मक RAG विधिमा यी कुरा समावेश हुन सक्छन्:

1. **प्रम्प्टिङ प्रविधि**: प्रयोगकर्ताको इनपुटका आधारमा खोज प्रश्नहरू तयार गर्ने।
2. **उपकरण**: खोज नतिजाहरूलाई क्रमबद्ध र छान्न प्राकृतिक भाषा प्रशोधन तथा मेसिन लर्निङ एल्गोरिदमहरू प्रयोग गर्ने।
3. **मूल्याङ्कन**: प्राप्त जानकारीमा भएका अशुद्धता पहिचान र सुधार गर्न प्रयोगकर्ताको प्रतिक्रिया विश्लेषण गर्ने।

### Travel Agent मा सुधारात्मक RAG

सुधारात्मक RAG (पुनःप्राप्ति-संवर्धित उत्पादनले) अशुद्धताहरू सच्याउँदै जानकारी प्राप्त गर्ने र उत्पादन गर्ने एआईको क्षमता बढाउँछ। अझ सही र सान्दर्भिक यात्रा सिफारिसहरू दिन Travel Agent ले सुधारात्मक RAG विधि कसरी प्रयोग गर्न सक्छ, हेरौँ।

यसमा यी कुरा समावेश छन्:

- **प्रम्प्टिङ प्रविधि:** सान्दर्भिक जानकारी प्राप्त गर्न एजेन्टलाई मार्गदर्शन गर्ने विशिष्ट प्रम्प्टहरू प्रयोग गर्ने।
- **उपकरण:** प्राप्त जानकारीको सान्दर्भिकता मूल्याङ्कन गर्न र सही जवाफहरू तयार गर्न एजेन्टलाई सक्षम बनाउने एल्गोरिदम तथा संयन्त्रहरू लागू गर्ने।
- **मूल्याङ्कन:** एजेन्टको कार्यसम्पादन निरन्तर मूल्याङ्कन गरी यसको शुद्धता र प्रभावकारिता सुधार्न समायोजन गर्ने।

#### Travel Agent मा सुधारात्मक RAG लागू गर्ने चरणहरू

1. **प्रयोगकर्तासँगको प्रारम्भिक अन्तरक्रिया**
   - Travel Agent ले प्रयोगकर्ताबाट गन्तव्य, यात्राका मिति, बजेट र रुचिजस्ता प्रारम्भिक प्राथमिकताहरू सङ्कलन गर्छ।
   - उदाहरण:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **जानकारी प्राप्त गर्ने**
   - Travel Agent ले प्रयोगकर्ताका प्राथमिकताका आधारमा उडान, बस्ने ठाउँ, आकर्षण र रेस्टुरेन्टसम्बन्धी जानकारी प्राप्त गर्छ।
   - उदाहरण:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **प्रारम्भिक सिफारिसहरू तयार गर्ने**
   - Travel Agent ले प्राप्त जानकारी प्रयोग गरेर व्यक्तिगत यात्रा-कार्यक्रम तयार गर्छ।
   - उदाहरण:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **प्रयोगकर्ताको प्रतिक्रिया सङ्कलन गर्ने**
   - Travel Agent ले प्रारम्भिक सिफारिसबारे प्रयोगकर्ताको प्रतिक्रिया माग्छ।
   - उदाहरण:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **सुधारात्मक RAG प्रक्रिया**
   - **प्रम्प्टिङ प्रविधि**: Travel Agent ले प्रयोगकर्ताको प्रतिक्रियाका आधारमा नयाँ खोज प्रश्नहरू तयार गर्छ।
     - उदाहरण:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **उपकरण**: Travel Agent ले नयाँ खोज नतिजाहरू क्रमबद्ध र छान्न एल्गोरिदमहरू प्रयोग गर्छ र प्रयोगकर्ताको प्रतिक्रियाका आधारमा तिनको सान्दर्भिकतालाई प्राथमिकता दिन्छ।
     - उदाहरण:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **मूल्याङ्कन**: Travel Agent ले प्रयोगकर्ताको प्रतिक्रिया विश्लेषण गरी आवश्यक समायोजन गर्दै आफ्ना सिफारिसहरूको सान्दर्भिकता र शुद्धता निरन्तर मूल्याङ्कन गर्छ।
     - उदाहरण:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### व्यावहारिक उदाहरण

Travel Agent मा सुधारात्मक RAG विधि समावेश गर्ने Python कोडको सरल उदाहरण यहाँ छ:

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

### पूर्वसक्रिय सन्दर्भ लोड

पूर्वसक्रिय सन्दर्भ लोडमा क्वेरी प्रशोधन गर्नुअघि मोडेलमा सान्दर्भिक सन्दर्भ वा पृष्ठभूमि जानकारी लोड गरिन्छ। यसले सुरुदेखि नै मोडेललाई उक्त जानकारी उपलब्ध गराउँछ, जसले प्रक्रियाका क्रममा थप डेटा प्राप्त गर्नुपर्ने आवश्यकता बिना नै अझ जानकारीमूलक जवाफहरू सिर्जना गर्न मद्दत गर्छ।

Python मा ट्राभल एजेन्ट अनुप्रयोगका लागि पूर्वसक्रिय सन्दर्भ लोड कस्तो देखिन सक्छ भन्ने एउटा सरल उदाहरण यहाँ छ:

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

#### व्याख्या

1. **प्रारम्भीकरण (`__init__` विधि)**: यो `TravelAgent` क्लासले पेरिस, टोकियो, न्युयोर्क र सिड्नी जस्ता लोकप्रिय गन्तव्यहरूको जानकारी समावेश भएको शब्दकोश पूर्वलोड गर्छ। यस शब्दकोशमा प्रत्येक गन्तव्यका देश, मुद्रा, भाषा र प्रमुख आकर्षणजस्ता विवरण समावेश छन्।

2. **जानकारी प्राप्त गर्ने (`get_destination_info` विधि)**: प्रयोगकर्ताले कुनै खास गन्तव्यबारे सोध्दा, `get_destination_info` विधिले पूर्वलोड गरिएको सन्दर्भ शब्दकोशबाट सान्दर्भिक जानकारी ल्याउँछ।

सन्दर्भ पूर्वलोड गरेर, ट्राभल एजेन्ट अनुप्रयोगले वास्तविक समयमा बाह्य स्रोतबाट जानकारी प्राप्त नगरीकनै प्रयोगकर्ताका प्रश्नहरूको छिटो जवाफ दिन सक्छ। यसले अनुप्रयोगलाई अझ प्रभावकारी र प्रतिक्रियाशील बनाउँछ।

### दोहोर्‍याउनुअघि लक्ष्यसहित योजना सुरु गर्ने

लक्ष्यसहित योजना सुरु गर्नु भनेको स्पष्ट उद्देश्य वा अपेक्षित नतिजा मनमा राखेर अघि बढ्नु हो। लक्ष्य पहिल्यै परिभाषित गर्दा, मोडेलले पुनरावृत्तिमूलक प्रक्रियाभर त्यसलाई मार्गदर्शक सिद्धान्तका रूपमा प्रयोग गर्न सक्छ। यसले प्रत्येक पुनरावृत्तिलाई अपेक्षित नतिजातर्फ अघि बढाउन मद्दत गर्छ र प्रक्रिया अझ प्रभावकारी तथा केन्द्रित हुन्छ।

Python मा ट्राभल एजेन्टका लागि दोहोर्‍याउनुअघि लक्ष्यसहित यात्रा योजना कसरी सुरु गर्न सकिन्छ भन्ने उदाहरण यहाँ छ:

### परिदृश्य

एक ट्राभल एजेन्टले ग्राहकका लागि अनुकूलित बिदा योजना बनाउन चाहन्छ। ग्राहकका रुचि र बजेटका आधारमा उसको सन्तुष्टि अधिकतम बनाउने यात्रा कार्यक्रम तयार गर्नु लक्ष्य हो।

### चरणहरू

1. ग्राहकका रुचि र बजेट परिभाषित गर्नुहोस्।
2. यी रुचिका आधारमा प्रारम्भिक योजना सुरु गर्नुहोस्।
3. ग्राहकको सन्तुष्टि अनुकूलित गर्न योजना परिष्कृत गर्दै पुनरावृत्ति गर्नुहोस्।

#### Python कोड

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

#### कोडको व्याख्या

1. **प्रारम्भीकरण (`__init__` विधि)**: यो `TravelAgent` क्लासलाई सम्भावित गन्तव्यहरूको सूचीसहित प्रारम्भ गरिन्छ, जसमा नाम, लागत र गतिविधिको प्रकारजस्ता विशेषताहरू हुन्छन्।

2. **योजना सुरु गर्ने (`bootstrap_plan` विधि)**: यो विधिले ग्राहकका रुचि र बजेटका आधारमा प्रारम्भिक यात्रा योजना बनाउँछ। यसले गन्तव्यहरूको सूचीमा क्रमशः जाँच गर्दै ग्राहकका रुचिसँग मेल खाने र बजेटभित्र पर्ने गन्तव्यहरू योजनामा थप्छ।

3. **रुचिसँग मेल जाँच्ने (`match_preferences` विधि)**: यो विधिले कुनै गन्तव्य ग्राहकका रुचिसँग मेल खान्छ कि खाँदैन भनी जाँच गर्छ।

4. **योजनामा पुनरावृत्ति गर्ने (`iterate_plan` विधि)**: यो विधिले ग्राहकका रुचि र बजेटका सीमालाई ध्यानमा राख्दै योजनामा भएका प्रत्येक गन्तव्यलाई अझ उपयुक्त गन्तव्यले प्रतिस्थापन गर्ने प्रयास गरेर प्रारम्भिक योजना परिष्कृत गर्छ।

5. **लागत गणना गर्ने (`calculate_cost` विधि)**: यो विधिले सम्भावित नयाँ गन्तव्यसहित हालको योजनाको कुल लागत गणना गर्छ।

#### प्रयोगको उदाहरण

- **प्रारम्भिक योजना**: ट्राभल एजेन्टले दृश्यावलोकन गर्ने ग्राहकको रुचि र $2000.
- **परिष्कृत योजना**: ट्राभल एजेन्टले ग्राहकका रुचि र बजेटअनुसार योजना अनुकूलित गर्दै त्यसमा पुनरावृत्ति गर्छ।

स्पष्ट लक्ष्यसहित योजना सुरु गरेर (जस्तै, ग्राहकको सन्तुष्टि अधिकतम बनाउने) र योजना परिष्कृत गर्न पुनरावृत्ति गरेर, ट्राभल एजेन्टले ग्राहकका लागि अनुकूलित र उत्कृष्ट यात्रा कार्यक्रम तयार गर्न सक्छ। यस तरिकाले यात्रा योजना सुरुदेखि नै ग्राहकका रुचि र बजेटसँग मेल खान्छ र प्रत्येक पुनरावृत्तिसँगै अझ राम्रो बन्छ।

### पुनःक्रम निर्धारण र स्कोरिङका लागि LLM को उपयोग

ठूला भाषा मोडेलहरू (LLM हरू) प्राप्त गरिएका कागजात वा सिर्जित जवाफहरूको सान्दर्भिकता र गुणस्तर मूल्याङ्कन गरेर पुनःक्रम निर्धारण र स्कोरिङका लागि प्रयोग गर्न सकिन्छ। यसले कसरी काम गर्छ भन्ने कुरा यहाँ छ:

**प्राप्ति:** प्राप्तिको प्रारम्भिक चरणले क्वेरीका आधारमा सम्भावित कागजात वा जवाफहरूको समूह ल्याउँछ।

**पुनःक्रम निर्धारण:** LLM ले यी विकल्पहरूको मूल्याङ्कन गर्छ र तिनको सान्दर्भिकता तथा गुणस्तरका आधारमा पुनःक्रम निर्धारण गर्छ। यस चरणले सबैभन्दा सान्दर्भिक र उच्च गुणस्तरको जानकारी पहिले प्रस्तुत हुने सुनिश्चित गर्छ।

**स्कोरिङ:** LLM ले प्रत्येक विकल्पलाई त्यसको सान्दर्भिकता र गुणस्तर देखाउने स्कोर दिन्छ। यसले प्रयोगकर्ताका लागि सबैभन्दा राम्रो जवाफ वा कागजात छनोट गर्न मद्दत गर्छ।

पुनःक्रम निर्धारण र स्कोरिङका लागि LLM प्रयोग गरेर, प्रणालीले अझ सटीक र सन्दर्भअनुकूल जानकारी दिन सक्छ, जसले समग्र प्रयोगकर्ता अनुभव सुधार्छ।

Python मा प्रयोगकर्ताका रुचिका आधारमा यात्रा गन्तव्यहरूको पुनःक्रम निर्धारण र स्कोरिङका लागि ट्राभल एजेन्टले ठूलो भाषा मोडेल (LLM) कसरी प्रयोग गर्न सक्छ भन्ने उदाहरण यहाँ छ:

#### परिदृश्य - रुचिका आधारमा यात्रा

एक ट्राभल एजेन्टले ग्राहकका रुचिका आधारमा सबैभन्दा राम्रा यात्रा गन्तव्यहरू सिफारिस गर्न चाहन्छ। सबैभन्दा सान्दर्भिक विकल्पहरू प्रस्तुत गर्न LLM ले गन्तव्यहरूको पुनःक्रम निर्धारण र स्कोरिङ गर्न मद्दत गर्नेछ।

#### चरणहरू:

1. प्रयोगकर्ताका रुचिहरू सङ्कलन गर्नुहोस्।
2. सम्भावित यात्रा गन्तव्यहरूको सूची प्राप्त गर्नुहोस्।
3. प्रयोगकर्ताका रुचिका आधारमा गन्तव्यहरूको पुनःक्रम निर्धारण र स्कोरिङ गर्न LLM प्रयोग गर्नुहोस्।

Azure OpenAI Services प्रयोग गर्न अघिल्लो उदाहरणलाई यसरी अद्यावधिक गर्न सकिन्छ:

#### आवश्यकताहरू

1. तपाईंसँग Azure सदस्यता हुनुपर्छ।
2. Azure OpenAI स्रोत सिर्जना गरेर आफ्नो API कुञ्जी प्राप्त गर्नुहोस्।

#### Python कोडको उदाहरण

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

#### कोडको व्याख्या - Preference Booker

1. **प्रारम्भीकरण**: यो `TravelAgent` क्लासलाई सम्भावित यात्रा गन्तव्यहरूको सूचीसहित प्रारम्भ गरिन्छ, जसमा नाम र विवरणजस्ता विशेषताहरू हुन्छन्।

2. **सिफारिसहरू प्राप्त गर्ने (`get_recommendations` विधि)**: यो विधिले प्रयोगकर्ताका रुचिका आधारमा Azure OpenAI सेवाका लागि प्रम्प्ट तयार गर्छ र पुनःक्रम निर्धारण गरिएका तथा स्कोर गरिएका गन्तव्यहरू प्राप्त गर्न Azure OpenAI API मा HTTP POST अनुरोध पठाउँछ।

3. **प्रम्प्ट सिर्जना गर्ने (`generate_prompt` विधि)**: यो विधिले Azure OpenAI का लागि प्रम्प्ट तयार गर्छ, जसमा प्रयोगकर्ताका रुचि र गन्तव्यहरूको सूची समावेश हुन्छ। उक्त प्रम्प्टले दिइएका रुचिका आधारमा गन्तव्यहरूको पुनःक्रम निर्धारण र स्कोरिङ गर्न मोडेललाई मार्गदर्शन गर्छ।

4. **API कल**: यो `requests` लाइब्रेरी Azure OpenAI API एन्डपोइन्टमा HTTP POST अनुरोध पठाउन प्रयोग गरिन्छ। प्रतिक्रियामा पुनःक्रम निर्धारण गरिएका र स्कोर गरिएका गन्तव्यहरू हुन्छन्।

5. **प्रयोगको उदाहरण**: ट्राभल एजेन्टले प्रयोगकर्ताका रुचिहरू सङ्कलन गर्छ (जस्तै, दृश्यावलोकन र विविध संस्कृतिमा रुचि) र यात्रा गन्तव्यहरूका लागि पुनःक्रम निर्धारण गरिएका तथा स्कोर गरिएका सिफारिसहरू प्राप्त गर्न Azure OpenAI सेवा प्रयोग गर्छ।

यसलाई प्रतिस्थापन गर्न नबिर्सनुहोस् `your_azure_openai_api_key` आफ्नो वास्तविक Azure OpenAI API कुञ्जीले र `https://your-endpoint.com/...` आफ्नो Azure OpenAI डिप्लोयमेन्टको वास्तविक एन्डपोइन्ट URL ले।

पुनःक्रम निर्धारण र स्कोरिङका लागि LLM प्रयोग गरेर, ट्राभल एजेन्टले ग्राहकहरूलाई अझ व्यक्तिगत र सान्दर्भिक यात्रा सिफारिसहरू दिन सक्छ र उनीहरूको समग्र अनुभव सुधार्न सक्छ।

### RAG: प्रम्प्टिङ प्रविधि बनाम उपकरण

पुनःप्राप्ति-संवर्धित सिर्जना (RAG) AI एजेन्ट विकासमा प्रम्प्टिङ प्रविधि र उपकरण दुवै हुन सक्छ। यी दुईबीचको भिन्नता बुझ्दा आफ्ना परियोजनाहरूमा RAG लाई अझ प्रभावकारी रूपमा उपयोग गर्न सकिन्छ।

#### प्रम्प्टिङ प्रविधिका रूपमा RAG

**यो के हो?**

- प्रम्प्टिङ प्रविधिका रूपमा, RAG मा ठूलो कर्पस वा डेटाबेसबाट सान्दर्भिक जानकारी प्राप्त गर्न मार्गदर्शन गर्ने विशिष्ट क्वेरी वा प्रम्प्ट तयार गरिन्छ। त्यसपछि यो जानकारी जवाफ वा कार्यहरू सिर्जना गर्न प्रयोग गरिन्छ।

**यसले कसरी काम गर्छ:**

1. **प्रम्प्टहरू तयार गर्नुहोस्**: अगाडिको काम वा प्रयोगकर्ताको इनपुटका आधारमा राम्ररी संरचित प्रम्प्ट वा क्वेरी बनाउनुहोस्।
2. **जानकारी प्राप्त गर्नुहोस्**: पहिलेदेखि रहेको ज्ञान आधार वा डेटासेटबाट सान्दर्भिक डेटा खोज्न प्रम्प्टहरू प्रयोग गर्नुहोस्।
3. **जवाफ सिर्जना गर्नुहोस्**: प्राप्त जानकारीलाई जनरेटिभ AI मोडेलहरूसँग संयोजन गरेर व्यापक र सुसङ्गत जवाफ तयार गर्नुहोस्।

**ट्राभल एजेन्टको उदाहरण**:

- प्रयोगकर्ताको इनपुट: "म पेरिसका सङ्ग्रहालयहरू जान चाहन्छु।"
- प्रम्प्ट: "पेरिसका उत्कृष्ट सङ्ग्रहालयहरू खोज्नुहोस्।"
- प्राप्त जानकारी: Louvre Museum, Musée d'Orsay आदिबारे विवरण।
- सिर्जित जवाफ: "पेरिसका केही उत्कृष्ट सङ्ग्रहालयहरू यहाँ छन्: Louvre Museum, Musée d'Orsay र Centre Pompidou।"

#### उपकरणका रूपमा RAG

**यो के हो?**

- उपकरणका रूपमा, RAG एउटा एकीकृत प्रणाली हो जसले प्राप्ति र सिर्जना प्रक्रियालाई स्वचालित बनाउँछ। यसले विकासकर्ताहरूलाई प्रत्येक क्वेरीका लागि म्यानुअल रूपमा प्रम्प्ट तयार नगरी जटिल AI कार्यक्षमता लागू गर्न सजिलो बनाउँछ।

**यसले कसरी काम गर्छ:**

1. **एकीकरण**: AI एजेन्टको संरचनाभित्र RAG समावेश गर्नुहोस्, जसले गर्दा यसले प्राप्ति र सिर्जनासम्बन्धी कामहरू स्वचालित रूपमा सम्हाल्न सक्छ।
2. **स्वचालन**: यस उपकरणले प्रयोगकर्ताको इनपुट प्राप्त गर्नेदेखि अन्तिम जवाफ सिर्जना गर्नेसम्मको सम्पूर्ण प्रक्रिया सम्हाल्छ र प्रत्येक चरणका लागि छुट्टै प्रम्प्ट आवश्यक पर्दैन।
3. **प्रभावकारिता**: प्राप्ति र सिर्जना प्रक्रियालाई सुव्यवस्थित बनाएर एजेन्टको कार्यसम्पादन बढाउँछ र अझ छिटो तथा सटीक जवाफ दिन सक्षम बनाउँछ।

**ट्राभल एजेन्टको उदाहरण**:

- प्रयोगकर्ताको इनपुट: "म पेरिसका सङ्ग्रहालयहरू जान चाहन्छु।"
- RAG उपकरण: सङ्ग्रहालयहरूबारे जानकारी स्वचालित रूपमा प्राप्त गरेर जवाफ सिर्जना गर्छ।
- सिर्जित जवाफ: "पेरिसका केही उत्कृष्ट सङ्ग्रहालयहरू यहाँ छन्: Louvre Museum, Musée d'Orsay र Centre Pompidou।"

### तुलना

| पक्ष                 | प्रम्प्टिङ प्रविधि                                        | उपकरण                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **म्यानुअल बनाम स्वचालित**| प्रत्येक क्वेरीका लागि म्यानुअल रूपमा प्रम्प्ट तयार गर्ने।               | प्राप्ति र सिर्जनाका लागि स्वचालित प्रक्रिया।       |
| **नियन्त्रण**            | प्राप्ति प्रक्रियामा बढी नियन्त्रण दिन्छ।             | प्राप्ति र सिर्जना प्रक्रियालाई सुव्यवस्थित र स्वचालित बनाउँछ।|
| **लचिलोपन**        | विशेष आवश्यकताअनुसार अनुकूलित प्रम्प्ट बनाउन अनुमति दिन्छ।      | ठूलो स्तरमा कार्यान्वयन गर्दा बढी प्रभावकारी।       |
| **जटिलता**         | प्रम्प्टहरू तयार गर्न र परिमार्जन गर्नुपर्ने हुन्छ।                  | AI एजेन्टको संरचनाभित्र एकीकृत गर्न सजिलो। |

### व्यावहारिक उदाहरणहरू

**प्रम्प्टिङ प्रविधिको उदाहरण:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**उपकरणको उदाहरण:**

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

### सान्दर्भिकताको मूल्याङ्कन

AI एजेन्टको कार्यसम्पादनमा सान्दर्भिकताको मूल्याङ्कन महत्त्वपूर्ण पक्ष हो। यसले एजेन्टले प्राप्त र सिर्जना गरेको जानकारी प्रयोगकर्ताका लागि उपयुक्त, सटीक र उपयोगी छ भन्ने सुनिश्चित गर्छ। व्यावहारिक उदाहरण र प्रविधिसहित AI एजेन्टहरूमा सान्दर्भिकता कसरी मूल्याङ्कन गर्ने भन्ने हेरौँ।

#### सान्दर्भिकताको मूल्याङ्कनका मुख्य अवधारणाहरू

1. **सन्दर्भको बोध**:
   - सान्दर्भिक जानकारी प्राप्त र सिर्जना गर्न एजेन्टले प्रयोगकर्ताको क्वेरीको सन्दर्भ बुझ्नुपर्छ।
   - उदाहरण: प्रयोगकर्ताले "पेरिसका उत्कृष्ट रेस्टुरेन्टहरू" सोधेमा, एजेन्टले खानाको प्रकार र बजेटजस्ता प्रयोगकर्ताका रुचिहरू विचार गर्नुपर्छ।

2. **शुद्धता**:
   - एजेन्टले दिएको जानकारी तथ्यात्मक रूपमा सही र अद्यावधिक हुनुपर्छ।
   - उदाहरण: पुराना वा बन्द विकल्पको सट्टा हाल खुला रहेका र राम्रो समीक्षा भएका रेस्टुरेन्ट सिफारिस गर्ने।

3. **प्रयोगकर्ताको आशय**:
   - सबैभन्दा सान्दर्भिक जानकारी दिन एजेन्टले क्वेरी पछाडिको प्रयोगकर्ताको आशय अनुमान गर्नुपर्छ।
   - उदाहरण: प्रयोगकर्ताले "कम बजेटका होटलहरू" सोधेमा, एजेन्टले किफायती विकल्पहरूलाई प्राथमिकता दिनुपर्छ।

4. **प्रतिक्रिया चक्र**:
   - प्रयोगकर्ताका प्रतिक्रियाहरू निरन्तर सङ्कलन र विश्लेषण गर्दा एजेन्टले आफ्नो सान्दर्भिकता मूल्याङ्कन प्रक्रिया परिष्कृत गर्न सक्छ।
   - उदाहरण: भविष्यका जवाफहरू सुधार्न अघिल्ला सिफारिसहरूमा प्रयोगकर्ताका मूल्याङ्कन र प्रतिक्रियाहरू समावेश गर्ने।

#### सान्दर्भिकताको मूल्याङ्कन गर्ने व्यावहारिक प्रविधिहरू

1. **सान्दर्भिकता स्कोरिङ**:
   - प्रत्येक प्राप्त वस्तु प्रयोगकर्ताको क्वेरी र रुचिसँग कति मेल खान्छ भन्ने आधारमा त्यसलाई सान्दर्भिकता स्कोर दिनुहोस्।
   - उदाहरण:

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

2. **छनोट र क्रम निर्धारण**:
   - सान्दर्भिक नभएका वस्तु हटाएर बाँकी वस्तुहरूलाई तिनका सान्दर्भिकता स्कोरका आधारमा क्रमबद्ध गर्नुहोस्।
   - उदाहरण:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **प्राकृतिक भाषा प्रशोधन (NLP)**:
   - प्रयोगकर्ताको क्वेरी बुझ्न र सान्दर्भिक जानकारी प्राप्त गर्न NLP प्रविधिहरू प्रयोग गर्नुहोस्।
   - उदाहरण:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **प्रयोगकर्ताको प्रतिक्रिया एकीकरण**:
   - दिइएका सिफारिसहरूबारे प्रयोगकर्ताका प्रतिक्रिया सङ्कलन गरेर भविष्यका सान्दर्भिकता मूल्याङ्कन समायोजन गर्न प्रयोग गर्नुहोस्।
   - उदाहरण:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### उदाहरण: ट्राभल एजेन्टमा सान्दर्भिकताको मूल्याङ्कन

ट्राभल एजेन्टले यात्रा सिफारिसहरूको सान्दर्भिकता कसरी मूल्याङ्कन गर्न सक्छ भन्ने व्यावहारिक उदाहरण यहाँ छ:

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

### आशयअनुसार खोजी

आशयअनुसार खोजी गर्दा प्रयोगकर्ताको क्वेरी पछाडिको मूल उद्देश्य वा लक्ष्य बुझेर व्याख्या गरिन्छ, ताकि सबैभन्दा सान्दर्भिक र उपयोगी जानकारी प्राप्त तथा सिर्जना गर्न सकियोस्। यो तरिका केवल कीवर्ड मिलाउनेभन्दा अघि बढ्छ र प्रयोगकर्ताको वास्तविक आवश्यकता तथा सन्दर्भ बुझ्नमा केन्द्रित हुन्छ।

#### आशयअनुसार खोजीका मुख्य अवधारणाहरू

1. **प्रयोगकर्ताको आशय बुझ्ने**:
   - प्रयोगकर्ताको आशयलाई तीन मुख्य प्रकारमा वर्गीकरण गर्न सकिन्छ: जानकारीमूलक, दिशानिर्देशात्मक र कारोबारसम्बन्धी।
     - **जानकारीमूलक आशय**: प्रयोगकर्ताले कुनै विषयबारे जानकारी खोज्छ (जस्तै, "पेरिसका उत्कृष्ट सङ्ग्रहालयहरू कुन-कुन हुन्?").
     - **दिशानिर्देशात्मक आशय**: प्रयोगकर्ता कुनै निश्चित वेबसाइट वा पृष्ठमा जान चाहन्छ (जस्तै, "Louvre Museum को आधिकारिक वेबसाइट").
     - **कारोबारसम्बन्धी आशय**: प्रयोगकर्ताले उडान बुक गर्ने वा खरिद गर्ने जस्ता कारोबार गर्न खोज्छ (जस्तै, "पेरिस जाने उडान बुक गर्नुहोस्").

2. **सन्दर्भको बोध**:
   - प्रयोगकर्ताको क्वेरीको सन्दर्भ विश्लेषण गर्दा उसको आशय सही रूपमा पहिचान गर्न मद्दत हुन्छ। यसमा अघिल्ला अन्तरक्रिया, प्रयोगकर्ताका रुचि र हालको क्वेरीका विशिष्ट विवरणहरू विचार गर्नु समावेश हुन्छ।

3. **प्राकृतिक भाषा प्रशोधन (NLP)**:
   - प्रयोगकर्ताले दिएका प्राकृतिक भाषाका क्वेरीहरू बुझ्न र व्याख्या गर्न NLP प्रविधिहरू प्रयोग गरिन्छ। यसमा वस्तु पहिचान, भावनात्मक विश्लेषण र क्वेरी पार्सिङजस्ता कार्यहरू समावेश छन्।

4. **व्यक्तिगत अनुकूलन**:
   - प्रयोगकर्ताको इतिहास, रुचि र प्रतिक्रियाका आधारमा खोजी नतिजाहरू व्यक्तिगत रूपमा अनुकूलित गर्दा प्राप्त जानकारीको सान्दर्भिकता बढ्छ।

#### व्यावहारिक उदाहरण: ट्राभल एजेन्टमा आशयअनुसार खोजी

आशयअनुसार खोजी कसरी लागू गर्न सकिन्छ भनेर हेर्न ट्राभल एजेन्टलाई उदाहरणका रूपमा लिऔँ।

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **प्रयोगकर्ताको उद्देश्य बुझ्ने**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **सन्दर्भबारे सचेतना**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **परिणामहरू खोज्ने र व्यक्तिगत बनाउने**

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

5. **उदाहरण प्रयोग**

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

## ४. उपकरणका रूपमा कोड सिर्जना

कोड सिर्जना गर्ने एजेन्टहरूले जटिल समस्याहरू समाधान गर्न र कार्यहरू स्वचालित बनाउन AI मोडेलहरू प्रयोग गरी कोड लेख्छन् र कार्यान्वयन गर्छन्।

### कोड सिर्जना गर्ने एजेन्टहरू

कोड सिर्जना गर्ने एजेन्टहरूले कोड लेख्न र कार्यान्वयन गर्न जेनेरेटिभ AI मोडेलहरू प्रयोग गर्छन्। यी एजेन्टहरूले विभिन्न प्रोग्रामिङ भाषाहरूमा कोड सिर्जना र चलाएर जटिल समस्याहरू समाधान गर्न, कार्यहरू स्वचालित बनाउन र उपयोगी अन्तर्दृष्टि प्रदान गर्न सक्छन्।

#### व्यावहारिक प्रयोगहरू

1. **स्वचालित कोड सिर्जना**: डेटा विश्लेषण, वेब स्क्र्यापिङ वा मेसिन लर्निङजस्ता विशिष्ट कार्यहरूका लागि कोडका अंशहरू सिर्जना गर्नुहोस्।
2. **RAG का रूपमा SQL**: डाटाबेसबाट डेटा प्राप्त गर्न र त्यसलाई परिमार्जन गर्न SQL क्वेरीहरू प्रयोग गर्नुहोस्।
3. **समस्या समाधान**: एल्गोरिदमहरू अनुकूलन गर्ने वा डेटा विश्लेषण गर्नेजस्ता विशिष्ट समस्याहरू समाधान गर्न कोड सिर्जना र कार्यान्वयन गर्नुहोस्।

#### उदाहरण: डेटा विश्लेषणका लागि कोड सिर्जना गर्ने एजेन्ट

तपाईंले कोड सिर्जना गर्ने एजेन्ट डिजाइन गर्दै हुनुहुन्छ भनी कल्पना गर्नुहोस्। यसले यसरी काम गर्न सक्छ:

1. **कार्य**: प्रवृत्ति र ढाँचाहरू पहिचान गर्न डेटासेटको विश्लेषण गर्नुहोस्।
2. **चरणहरू**:
   - डेटासेटलाई डेटा विश्लेषण उपकरणमा लोड गर्नुहोस्।
   - डेटा फिल्टर गर्न र समष्टि निकाल्न SQL क्वेरीहरू सिर्जना गर्नुहोस्।
   - क्वेरीहरू कार्यान्वयन गरी नतिजाहरू प्राप्त गर्नुहोस्।
   - दृश्यात्मक प्रस्तुतिहरू र अन्तर्दृष्टिहरू सिर्जना गर्न नतिजाहरू प्रयोग गर्नुहोस्।
3. **आवश्यक स्रोतहरू**: डेटासेट, डेटा विश्लेषण उपकरणहरू र SQL क्षमताहरूमा पहुँच।
4. **अनुभव**: भविष्यका विश्लेषणहरूको शुद्धता र सान्दर्भिकता सुधार गर्न अघिल्ला विश्लेषणका नतिजाहरू प्रयोग गर्नुहोस्।

### उदाहरण: ट्राभल एजेन्टका लागि कोड सिर्जना गर्ने एजेन्ट

यस उदाहरणमा, हामी कोड सिर्जना र कार्यान्वयन गरेर प्रयोगकर्ताहरूलाई यात्राको योजना बनाउन सहयोग गर्ने ट्राभल एजेन्ट नामको कोड सिर्जना गर्ने एजेन्ट डिजाइन गर्नेछौँ। यो एजेन्टले यात्रा विकल्पहरू प्राप्त गर्ने, नतिजाहरू फिल्टर गर्ने र जेनेरेटिभ AI प्रयोग गरी यात्रा कार्यक्रम तयार गर्नेजस्ता कामहरू गर्न सक्छ।

#### कोड सिर्जना गर्ने एजेन्टको परिचय

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन**: गन्तव्य, यात्रा मिति, बजेट र रुचिजस्ता प्रयोगकर्ताका विवरणहरू सङ्कलन गर्छ।
2. **डेटा प्राप्त गर्न कोड सिर्जना**: उडान, होटल र आकर्षणहरूबारे डेटा प्राप्त गर्न कोडका अंशहरू सिर्जना गर्छ।
3. **सिर्जना गरिएको कोड कार्यान्वयन**: वास्तविक समयको जानकारी प्राप्त गर्न सिर्जना गरिएको कोड चलाउँछ।
4. **यात्रा कार्यक्रम सिर्जना**: प्राप्त गरिएको डेटालाई व्यक्तिगत यात्रा योजनामा समेट्छ।
5. **प्रतिक्रियाअनुसार समायोजन**: प्रयोगकर्ताको प्रतिक्रिया प्राप्त गर्छ र नतिजाहरू परिष्कृत गर्न आवश्यक परे कोड पुनः सिर्जना गर्छ।

#### चरणबद्ध कार्यान्वयन

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **डेटा प्राप्त गर्न कोड सिर्जना**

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

3. **सिर्जना गरिएको कोड कार्यान्वयन**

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

4. **यात्रा कार्यक्रम सिर्जना**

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

5. **प्रतिक्रियाअनुसार समायोजन**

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

### वातावरणबारे सचेतना र तर्कशक्तिको उपयोग

तालिकाको स्किमाका आधारमा वातावरणबारे सचेतना र तर्कशक्तिको उपयोग गर्दा क्वेरी सिर्जना प्रक्रिया साँच्चै सुधार्न सकिन्छ।

यसरी गर्न सकिने एउटा उदाहरण यहाँ छ:

1. **स्किमा बुझ्ने**: प्रणालीले तालिकाको स्किमा बुझ्नेछ र क्वेरी सिर्जना गर्दा त्यसलाई आधारका रूपमा प्रयोग गर्नेछ।
2. **प्रतिक्रियाअनुसार समायोजन**: प्रणालीले प्रतिक्रियाका आधारमा प्रयोगकर्ताका प्राथमिकताहरू समायोजन गर्नेछ र स्किमाका कुन फिल्डहरू अद्यावधिक गर्नुपर्नेछ भनेर तर्क गर्नेछ।
3. **क्वेरीहरू सिर्जना र कार्यान्वयन**: प्रणालीले नयाँ प्राथमिकताका आधारमा अद्यावधिक गरिएको उडान र होटल डेटा प्राप्त गर्न क्वेरीहरू सिर्जना र कार्यान्वयन गर्नेछ।

यी अवधारणाहरू समेटिएको अद्यावधिक Python कोडको उदाहरण यहाँ छ:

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

#### व्याख्या - प्रतिक्रियाका आधारमा बुकिङ

1. **स्किमाबारे सचेतना**: यो `schema` डिक्सनरीले प्रतिक्रियाका आधारमा प्राथमिकताहरू कसरी समायोजन गर्ने भनेर परिभाषित गर्छ। यसमा `favorites` र `avoid`जस्ता फिल्डहरू, तिनका सम्बन्धित समायोजनसहित समावेश छन्।
2. **प्राथमिकताहरू समायोजन (`adjust_based_on_feedback` विधि)**: यो विधिले प्रयोगकर्ताको प्रतिक्रियाका आधारमा प्राथमिकताहरू समायोजन गर्छ।
3. **वातावरणमा आधारित समायोजन (`adjust_based_on_environment` विधि)**: यो विधिले स्किमा र प्रतिक्रियाका आधारमा समायोजनहरू अनुकूलित गर्छ।
4. **क्वेरीहरू सिर्जना र कार्यान्वयन**: प्रणालीले समायोजित प्राथमिकताका आधारमा अद्यावधिक गरिएको उडान र होटल डेटा प्राप्त गर्न कोड सिर्जना गर्छ र यी क्वेरीहरूको कार्यान्वयनको नक्कल गर्छ।
5. **यात्रा कार्यक्रम सिर्जना**: प्रणालीले नयाँ उडान, होटल र आकर्षणसम्बन्धी डेटाका आधारमा अद्यावधिक गरिएको यात्रा कार्यक्रम सिर्जना गर्छ।

प्रणालीलाई वातावरणबारे सचेत बनाएर स्किमाका आधारमा तर्क गर्न लगाउँदा यसले अझ शुद्ध र सान्दर्भिक क्वेरीहरू सिर्जना गर्न सक्छ, जसले गर्दा यात्रा सिफारिसहरू अझ राम्रा र प्रयोगकर्ताको अनुभव अझ व्यक्तिगत हुन्छ।

### पुनःप्राप्ति-संवर्धित सिर्जनाका रूपमा SQL प्रयोग (RAG) प्रविधि

SQL (संरचित क्वेरी भाषा) डाटाबेससँग अन्तर्क्रिया गर्नका लागि शक्तिशाली उपकरण हो। पुनःप्राप्ति-संवर्धित सिर्जना (RAG) को विधिको भागका रूपमा प्रयोग गर्दा, SQL ले AI एजेन्टहरूमा प्रतिक्रियाहरू वा कार्यहरू जानकारीसहित सिर्जना गर्न डाटाबेसबाट सान्दर्भिक डेटा प्राप्त गर्न सक्छ। ट्राभल एजेन्टको सन्दर्भमा SQL लाई RAG प्रविधिका रूपमा कसरी प्रयोग गर्न सकिन्छ, हेरौँ।

#### मुख्य अवधारणाहरू

1. **डाटाबेससँग अन्तर्क्रिया**:
   - डाटाबेसमा क्वेरी गर्न, सान्दर्भिक जानकारी प्राप्त गर्न र डेटा परिमार्जन गर्न SQL प्रयोग गरिन्छ।
   - उदाहरण: यात्रा डाटाबेसबाट उडानका विवरण, होटलसम्बन्धी जानकारी र आकर्षणहरू प्राप्त गर्ने।

2. **RAG सँग एकीकरण**:
   - प्रयोगकर्ताको इनपुट र प्राथमिकताका आधारमा SQL क्वेरीहरू सिर्जना गरिन्छ।
   - त्यसपछि प्राप्त गरिएको डेटा व्यक्तिगत सिफारिस वा कार्यहरू सिर्जना गर्न प्रयोग गरिन्छ।

3. **गतिशील क्वेरी सिर्जना**:
   - AI एजेन्टले सन्दर्भ र प्रयोगकर्ताका आवश्यकताका आधारमा गतिशील SQL क्वेरीहरू सिर्जना गर्छ।
   - उदाहरण: बजेट, मिति र रुचिका आधारमा नतिजाहरू फिल्टर गर्न SQL क्वेरीहरू अनुकूलित गर्ने।

#### प्रयोगहरू

- **स्वचालित कोड सिर्जना**: विशिष्ट कार्यहरूका लागि कोडका अंशहरू सिर्जना गर्नुहोस्।
- **RAG का रूपमा SQL**: डेटा परिमार्जन गर्न SQL क्वेरीहरू प्रयोग गर्नुहोस्।
- **समस्या समाधान**: समस्याहरू समाधान गर्न कोड सिर्जना र कार्यान्वयन गर्नुहोस्।

**उदाहरण**:
डेटा विश्लेषण गर्ने एजेन्ट:

1. **कार्य**: प्रवृत्तिहरू पत्ता लगाउन डेटासेटको विश्लेषण गर्नुहोस्।
2. **चरणहरू**:
   - डेटासेट लोड गर्नुहोस्।
   - डेटा फिल्टर गर्न SQL क्वेरीहरू सिर्जना गर्नुहोस्।
   - क्वेरीहरू कार्यान्वयन गरी नतिजाहरू प्राप्त गर्नुहोस्।
   - दृश्यात्मक प्रस्तुतिहरू र अन्तर्दृष्टिहरू सिर्जना गर्नुहोस्।
3. **स्रोतहरू**: डेटासेटमा पहुँच, SQL क्षमताहरू।
4. **अनुभव**: भविष्यका विश्लेषणहरू सुधार्न विगतका नतिजाहरू प्रयोग गर्नुहोस्।

#### व्यावहारिक उदाहरण: ट्राभल एजेन्टमा SQL प्रयोग

1. **प्रयोगकर्ताका प्राथमिकताहरू सङ्कलन**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL क्वेरीहरू सिर्जना**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL क्वेरीहरू कार्यान्वयन**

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

4. **सिफारिसहरू सिर्जना**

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

#### SQL क्वेरीका उदाहरणहरू

1. **उडान क्वेरी**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **होटल क्वेरी**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **आकर्षण क्वेरी**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

पुनःप्राप्ति-संवर्धित सिर्जनाको (RAG) प्रविधिको भागका रूपमा SQL प्रयोग गरेर, ट्राभल एजेन्टजस्ता AI एजेन्टहरूले शुद्ध र व्यक्तिगत सिफारिसहरू दिन सान्दर्भिक डेटा गतिशील रूपमा प्राप्त र प्रयोग गर्न सक्छन्।

### मेटाकग्निसनको उदाहरण

त्यसैले मेटाकग्निसनको कार्यान्वयन देखाउन, एउटा सरल एजेन्ट बनाऔँ जसले *आफ्नो निर्णय प्रक्रियाबारे चिन्तन गर्छ* समस्या समाधान गर्ने क्रममा। यस उदाहरणका लागि, हामी यस्तो प्रणाली बनाउनेछौँ जहाँ एजेन्टले होटलको छनोट अनुकूलित गर्ने प्रयास गर्छ, तर त्यसपछि आफ्नै तर्कको मूल्याङ्कन गरी गल्ती वा उपयुक्तभन्दा कम छनोट गर्दा आफ्नो रणनीति समायोजन गर्छ।

हामी यसलाई एउटा सामान्य उदाहरणमार्फत नक्कल गर्नेछौँ, जहाँ एजेन्टले मूल्य र गुणस्तरको संयोजनका आधारमा होटलहरू छनोट गर्छ, तर आफ्ना निर्णयबारे "चिन्तन" गरी तदनुसार समायोजन गर्छ।

#### यसले मेटाकग्निसनलाई कसरी देखाउँछ:

1. **प्रारम्भिक निर्णय**: गुणस्तरमा पर्ने प्रभाव नबुझी एजेन्टले सबैभन्दा सस्तो होटल छनोट गर्नेछ।
2. **चिन्तन र मूल्याङ्कन**: प्रारम्भिक छनोटपछि, प्रयोगकर्ताको प्रतिक्रियाबाट एजेन्टले होटल "खराब" छनोट हो कि होइन भनेर जाँच गर्नेछ। होटलको गुणस्तर निकै कम भएको पाएमा, यसले आफ्नो तर्कबारे चिन्तन गर्छ।
3. **रणनीति समायोजन**: एजेन्टले आफ्नो चिन्तनका आधारमा रणनीति समायोजन गर्छ र "सबैभन्दा सस्तो" बाट "highest_quality" मा परिवर्तन गर्छ, जसले गर्दा भविष्यका चरणहरूमा यसको निर्णय प्रक्रिया सुधारिन्छ।

यहाँ एउटा उदाहरण छ:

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

#### एजेन्टहरूको मेटाकग्निसन क्षमता

यहाँ मुख्य कुरा एजेन्टको यो क्षमता हो:
- आफ्ना अघिल्ला छनोट र निर्णय प्रक्रियाको मूल्याङ्कन गर्ने।
- त्यो चिन्तनका आधारमा आफ्नो रणनीति समायोजन गर्ने, अर्थात् मेटाकग्निसनलाई व्यवहारमा उतार्ने।

यो मेटाकग्निसनको सरल रूप हो, जहाँ प्रणालीले आन्तरिक प्रतिक्रियाका आधारमा आफ्नो तर्क प्रक्रिया समायोजन गर्न सक्छ।

### निष्कर्ष

मेटाकग्निसन एउटा शक्तिशाली उपकरण हो, जसले AI एजेन्टहरूको क्षमता उल्लेखनीय रूपमा बढाउन सक्छ। मेटाकग्निटिभ प्रक्रियाहरू समावेश गरेर, तपाईं अझ बुद्धिमान्, अनुकूलनशील र प्रभावकारी एजेन्टहरू डिजाइन गर्न सक्नुहुन्छ। AI एजेन्टहरूमा मेटाकग्निसनको आकर्षक संसारलाई अझ बुझ्न थप स्रोतहरू प्रयोग गर्नुहोस्।

### मेटाकग्निसन डिजाइन ढाँचाबारे थप प्रश्न छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य विद्यार्थीहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको उत्तर पाउन।

## अघिल्लो पाठ

[बहु-एजेन्ट डिजाइन ढाँचा](../08-multi-agent/README.md)

## अर्को पाठ

[उत्पादनमा AI एजेन्टहरू](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->