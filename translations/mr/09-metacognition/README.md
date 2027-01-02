[![बहु-एजंट डिझाइन](../../../translated_images/mr/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(हा धडा पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_
# AI एजंटमधील मेटाकॉग्निशन

## परिचय

हा [Python notebook](./code_samples/09-python-agent-framework.ipynb) तुमच्या CLI साइन-इनचा वापर करून Foundry प्रोजेक्टमध्ये चालतो. खालील [कोर्स सेटअप](../00-course-setup/README.md#verify-your-setup)चे अनुसरण करा; खालील स्वतंत्र उदाहरणात दाखवलेली API key notebook साठी आवश्यक नाही.

AI एजंटमधील मेटाकॉग्निशनवरील धड्यात आपले स्वागत आहे! AI एजंट स्वतःच्या विचारप्रक्रियेबद्दल कसा विचार करू शकतात, याबद्दल उत्सुक असलेल्या नवशिक्यांसाठी हा अध्याय तयार केला आहे. हा धडा पूर्ण झाल्यावर तुम्हाला मुख्य संकल्पना समजतील आणि AI एजंटच्या रचनेत मेटाकॉग्निशन लागू करण्यासाठी व्यावहारिक उदाहरणे वापरता येतील.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

1. एजंटच्या व्याख्यांमधील तर्कचक्रांचे परिणाम समजून घेणे.
2. स्वतःच्या चुका दुरुस्त करणाऱ्या एजंटना मदत करण्यासाठी नियोजन आणि मूल्यमापन तंत्रे वापरणे.
3. कार्ये पूर्ण करण्यासाठी कोडमध्ये बदल करू शकणारे स्वतःचे एजंट तयार करणे.

## मेटाकॉग्निशनचा परिचय

मेटाकॉग्निशन म्हणजे स्वतःच्या विचारप्रक्रियेबद्दल विचार करण्याशी संबंधित उच्च-स्तरीय संज्ञानात्मक प्रक्रिया. AI एजंटसाठी याचा अर्थ स्व-जाणीव आणि पूर्वानुभवांच्या आधारे स्वतःच्या कृतींचे मूल्यमापन करणे आणि त्या समायोजित करणे. मेटाकॉग्निशन, किंवा “विचारांबद्दल विचार करणे”, ही एजंटिक AI प्रणालींच्या विकासातील महत्त्वाची संकल्पना आहे. यात AI प्रणालींना त्यांच्या स्वतःच्या अंतर्गत प्रक्रियांची जाणीव असते आणि त्यानुसार त्यांच्या वर्तनाचे निरीक्षण, नियमन व अनुकूलन करता येते. एखाद्या परिस्थितीचा अंदाज घेताना किंवा समस्येकडे पाहताना आपण जसे करतो, तसेच. ही स्व-जाणीव AI प्रणालींना अधिक चांगले निर्णय घेण्यास, चुका ओळखण्यास आणि कालांतराने कार्यक्षमता सुधारण्यास मदत करू शकते—यातून पुन्हा Turing test आणि AI ताबा घेईल का या चर्चेचा संदर्भ येतो.

एजंटिक AI प्रणालींच्या संदर्भात, मेटाकॉग्निशनमुळे पुढील काही आव्हानांना तोंड देण्यास मदत होऊ शकते:
- पारदर्शकता: AI प्रणालींना त्यांचा तर्क आणि निर्णय स्पष्ट करता येतील याची खात्री करणे.
- तर्कशक्ती: माहितीचे एकत्रीकरण करून योग्य निर्णय घेण्याची AI प्रणालींची क्षमता वाढवणे.
- अनुकूलन: AI प्रणालींना नवीन वातावरण आणि बदलत्या परिस्थितींनुसार स्वतःला जुळवून घेता येणे.
- आकलन: पर्यावरणातील डेटाची ओळख व अर्थ लावण्यात AI प्रणालींची अचूकता सुधारणे.

### मेटाकॉग्निशन म्हणजे काय?

मेटाकॉग्निशन, किंवा “विचारांबद्दल विचार करणे”, ही उच्च-स्तरीय संज्ञानात्मक प्रक्रिया आहे. यात स्वतःच्या संज्ञानात्मक प्रक्रियांबद्दल स्व-जाणीव आणि त्यांचे स्व-नियमन समाविष्ट असते. AI क्षेत्रात, मेटाकॉग्निशनमुळे एजंटना त्यांच्या रणनीती आणि कृतींचे मूल्यमापन व अनुकूलन करता येते, ज्यामुळे समस्या सोडवण्याची आणि निर्णय घेण्याची क्षमता सुधारते. मेटाकॉग्निशन समजून घेतल्याने तुम्ही असे AI एजंट तयार करू शकता, जे अधिक बुद्धिमान असण्यासोबतच अधिक अनुकूलक्षम आणि कार्यक्षमही असतील. खऱ्या मेटाकॉग्निशनमध्ये, AI स्वतःच्या तर्कप्रक्रियेबद्दल स्पष्टपणे तर्क करताना दिसेल.

उदाहरण: “मी स्वस्त उड्डाणांना प्राधान्य दिले कारण… कदाचित थेट उड्डाणांचा विचार माझ्याकडून राहिला असेल, त्यामुळे पुन्हा तपासूया.”
एखादा विशिष्ट मार्ग का किंवा कसा निवडला, याची नोंद ठेवणे.
- मागच्या वेळी वापरकर्त्याच्या पसंतींवर अतिविश्वास ठेवल्यामुळे चुका झाल्या, हे लक्षात घेऊन केवळ अंतिम शिफारस नव्हे तर निर्णय घेण्याची रणनीतीही बदलणे.
- “वापरकर्त्याने ‘खूप गर्दी’ असा उल्लेख केला की, मी केवळ काही आकर्षणे वगळू नयेत; ‘प्रमुख आकर्षणे’ निवडण्याची माझी पद्धतच सदैव लोकप्रियतेवर आधारित असेल तर ती सदोष आहे, याचाही विचार करायला हवा,” अशा नमुन्यांचे निदान करणे.

### AI एजंटमध्ये मेटाकॉग्निशनचे महत्त्व

अनेक कारणांमुळे AI एजंटच्या रचनेत मेटाकॉग्निशन महत्त्वाची भूमिका बजावते:

![मेटाकॉग्निशनचे महत्त्व](../../../translated_images/mr/importance-of-metacognition.b381afe9aae352f7.webp)

- स्वतःचे चिंतन: एजंट स्वतःच्या कामगिरीचे मूल्यमापन करून सुधारणा आवश्यक असलेली क्षेत्रे ओळखू शकतात.
- अनुकूलनक्षमता: एजंट पूर्वानुभव आणि बदलत्या वातावरणानुसार आपली रणनीती बदलू शकतात.
- चूक सुधारणा: एजंट स्वायत्तपणे चुका शोधून दुरुस्त करू शकतात, ज्यामुळे परिणाम अधिक अचूक होतात.
- संसाधन व्यवस्थापन: कृतींचे नियोजन आणि मूल्यमापन करून एजंट वेळ व संगणकीय क्षमता यांसारख्या संसाधनांचा वापर अधिक कार्यक्षम करू शकतात.

## AI एजंटचे घटक

मेटाकॉग्निटिव्ह प्रक्रियांकडे वळण्यापूर्वी, AI एजंटचे मूलभूत घटक समजून घेणे आवश्यक आहे. AI एजंटमध्ये सामान्यतः पुढील घटक असतात:

- व्यक्तिमत्त्व: एजंटचे व्यक्तिमत्त्व आणि वैशिष्ट्ये, जी वापरकर्त्यांशी तो कसा संवाद साधतो हे ठरवतात.
- साधने: एजंट करू शकत असलेली कार्ये आणि क्षमता.
- कौशल्ये: एजंटकडे असलेले ज्ञान आणि तज्ज्ञता.

हे घटक एकत्रितपणे विशिष्ट कार्ये करू शकणारे “तज्ज्ञता एकक” तयार करतात.

**उदाहरण**:
अशा ट्रॅव्हल एजंटचा विचार करा, जो केवळ तुमच्या सुट्टीचे नियोजन करत नाही, तर रिअल-टाइम डेटा आणि ग्राहकांच्या मागील प्रवास-अनुभवांच्या आधारे आपला मार्गही समायोजित करतो.

### उदाहरण: ट्रॅव्हल एजंट सेवेमधील मेटाकॉग्निशन

तुम्ही AI-आधारित ट्रॅव्हल एजंट सेवा तयार करत आहात, अशी कल्पना करा. “Travel Agent” हा एजंट वापरकर्त्यांना त्यांच्या सुट्ट्यांचे नियोजन करण्यात मदत करतो. मेटाकॉग्निशनचा समावेश करण्यासाठी, Travel Agent ने स्व-जाणीव आणि पूर्वानुभवांच्या आधारे आपल्या कृतींचे मूल्यमापन व समायोजन करणे आवश्यक आहे. मेटाकॉग्निशनची भूमिका पुढीलप्रमाणे असू शकते:

#### सध्याचे कार्य

वापरकर्त्याला पॅरिसच्या सहलीचे नियोजन करण्यात मदत करणे हे सध्याचे कार्य आहे.

#### कार्य पूर्ण करण्यासाठीची पावले

1. **वापरकर्त्याच्या पसंती जाणून घेणे**: वापरकर्त्याला प्रवासाच्या तारखा, बजेट आणि आवडींबद्दल विचारा (उदा. संग्रहालये, खाद्यपदार्थ, खरेदी)तसेच काही विशिष्ट गरजा आहेत का ते विचारा.
2. **माहिती मिळवणे**: वापरकर्त्याच्या पसंतींशी जुळणारे उड्डाणांचे पर्याय, निवासस्थाने, आकर्षणे आणि रेस्टॉरंट्स शोधा.
3. **शिफारसी तयार करणे**: उड्डाणांचे तपशील, हॉटेल आरक्षणे आणि सुचवलेल्या उपक्रमांसह वैयक्तिकृत प्रवास कार्यक्रम द्या.
4. **अभिप्रायानुसार बदल करणे**: शिफारसींबद्दल वापरकर्त्याचा अभिप्राय विचारा आणि आवश्यक ते बदल करा.

#### आवश्यक संसाधने

- उड्डाणे आणि हॉटेल बुकिंग डेटाबेसचा प्रवेश.
- पॅरिसमधील आकर्षणे आणि रेस्टॉरंट्सची माहिती.
- मागील संवादांमधील वापरकर्त्याचा अभिप्राय डेटा.

#### अनुभव आणि स्व-चिंतन

Travel Agent आपल्या कामगिरीचे मूल्यमापन करण्यासाठी आणि मागील अनुभवांतून शिकण्यासाठी मेटाकॉग्निशन वापरतो. उदाहरणार्थ:

1. **वापरकर्त्याच्या अभिप्रायाचे विश्लेषण**: कोणत्या शिफारसींना चांगला प्रतिसाद मिळाला आणि कोणत्या नाही, हे ठरवण्यासाठी Travel Agent वापरकर्त्याच्या अभिप्रायाचे पुनरावलोकन करतो. त्यानुसार तो भविष्यातील सूचना समायोजित करतो.
2. **अनुकूलनक्षमता**: वापरकर्त्याने यापूर्वी गर्दीच्या ठिकाणांविषयी नापसंती व्यक्त केली असल्यास, Travel Agent भविष्यात गर्दीच्या वेळेत लोकप्रिय पर्यटनस्थळांची शिफारस करणे टाळेल.
3. **चूक सुधारणा**: मागील बुकिंगमध्ये Travel Agent कडून पूर्ण भरलेल्या हॉटेलची शिफारस करण्यासारखी चूक झाली असल्यास, शिफारस करण्यापूर्वी उपलब्धता अधिक काटेकोरपणे तपासायला तो शिकतो.

#### विकसकांसाठी व्यावहारिक उदाहरण

मेटाकॉग्निशनचा समावेश केल्यावर Travel Agent चा कोड कसा दिसू शकतो, याचे हे सोपे उदाहरण आहे:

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

#### मेटाकॉग्निशन महत्त्वाचे का आहे

- **स्वतःचे चिंतन**: एजंट आपल्या कामगिरीचे विश्लेषण करून सुधारणा आवश्यक असलेली क्षेत्रे ओळखू शकतात.
- **अनुकूलनक्षमता**: अभिप्राय आणि बदलत्या परिस्थितीनुसार एजंट आपली रणनीती बदलू शकतात.
- **चूक सुधारणा**: एजंट स्वायत्तपणे चुका शोधून दुरुस्त करू शकतात.
- **संसाधन व्यवस्थापन**: एजंट वेळ आणि संगणकीय क्षमता यांसारख्या संसाधनांचा वापर अधिक कार्यक्षम करू शकतात.

मेटाकॉग्निशनचा समावेश करून, Travel Agent अधिक वैयक्तिकृत आणि अचूक प्रवास शिफारसी देऊ शकतो, ज्यामुळे वापरकर्त्याचा एकूण अनुभव सुधारतो.

---

## २. एजंटमधील नियोजन

नियोजन हा AI एजंटच्या वर्तनाचा महत्त्वाचा घटक आहे. यात ध्येय साध्य करण्यासाठी आवश्यक पावले ठरवताना सध्याची स्थिती, संसाधने आणि संभाव्य अडथळे विचारात घेतले जातात.

### नियोजनाचे घटक

- **सध्याचे कार्य**: कार्य स्पष्टपणे निश्चित करा.
- **कार्य पूर्ण करण्यासाठीची पावले**: कार्याचे व्यवस्थापनीय टप्प्यांमध्ये विभाजन करा.
- **आवश्यक संसाधने**: आवश्यक संसाधने ओळखा.
- **अनुभव**: नियोजनासाठी पूर्वानुभवांचा उपयोग करा.

**उदाहरण**:
वापरकर्त्याला त्यांच्या सहलीचे प्रभावी नियोजन करण्यात मदत करण्यासाठी Travel Agent ने उचलावयाची पावले पुढीलप्रमाणे आहेत:

### Travel Agent साठीची पावले

1. **वापरकर्त्याच्या पसंती जाणून घेणे**
   - वापरकर्त्याला प्रवासाच्या तारखा, बजेट, आवडी आणि काही विशिष्ट गरजा आहेत का, याबद्दल विचारा.
   - उदाहरणे: “तुम्ही प्रवासाला कधी जाण्याचे ठरवत आहात?” “तुमचे बजेट किती आहे?” “सुट्टीत तुम्हाला कोणते उपक्रम आवडतात?”

2. **माहिती मिळवणे**
   - वापरकर्त्याच्या पसंतींनुसार योग्य प्रवासाचे पर्याय शोधा.
   - **उड्डाणे**: वापरकर्त्याच्या बजेटमध्ये आणि पसंतीच्या प्रवासाच्या तारखांना उपलब्ध असलेली उड्डाणे शोधा.
   - **निवासस्थाने**: स्थान, किंमत आणि सुविधांबाबतच्या वापरकर्त्याच्या पसंतींशी जुळणारी हॉटेल्स किंवा भाड्याची निवासस्थाने शोधा.
   - **आकर्षणे आणि रेस्टॉरंट्स**: वापरकर्त्याच्या आवडींशी जुळणारी लोकप्रिय आकर्षणे, उपक्रम आणि भोजनाचे पर्याय ओळखा.

3. **शिफारसी तयार करणे**
   - मिळवलेल्या माहितीचे वैयक्तिकृत प्रवास कार्यक्रमात संकलन करा.
   - उड्डाणांचे पर्याय, हॉटेल आरक्षणे आणि सुचवलेले उपक्रम यांचे तपशील द्या; शिफारसी वापरकर्त्याच्या पसंतीनुसार असल्याची खात्री करा.

4. **वापरकर्त्याला प्रवास कार्यक्रम सादर करणे**
   - प्रस्तावित प्रवास कार्यक्रम वापरकर्त्याला पुनरावलोकनासाठी द्या.
   - उदाहरण: “पॅरिसच्या तुमच्या सहलीसाठी हा सुचवलेला प्रवास कार्यक्रम आहे. यात उड्डाणांचे तपशील, हॉटेल बुकिंग आणि शिफारस केलेल्या उपक्रमांची व रेस्टॉरंट्सची यादी आहे. तुमचे मत मला सांगा!"

5. **अभिप्राय घेणे**
   - प्रस्तावित प्रवास कार्यक्रमाबद्दल वापरकर्त्याचा अभिप्राय विचारा.
   - उदाहरणे: “उड्डाणांचे पर्याय तुम्हाला आवडले का?” “हे हॉटेल तुमच्या गरजांसाठी योग्य आहे का?” “तुम्हाला काही उपक्रम जोडायचे किंवा काढायचे आहेत का?”

6. **अभिप्रायानुसार बदल करणे**
   - वापरकर्त्याच्या अभिप्रायानुसार प्रवास कार्यक्रमात बदल करा.
   - वापरकर्त्याच्या पसंतींशी अधिक चांगले जुळण्यासाठी उड्डाणे, निवास आणि उपक्रमांच्या शिफारसींमध्ये आवश्यक बदल करा.

7. **अंतिम पुष्टी**
   - अद्ययावत प्रवास कार्यक्रम वापरकर्त्याला अंतिम पुष्टीसाठी सादर करा.
   - उदाहरण: “तुमच्या अभिप्रायानुसार मी बदल केले आहेत. हा अद्ययावत प्रवास कार्यक्रम आहे. तुम्हाला सर्व काही योग्य वाटते का?”

8. **आरक्षणे बुक करून निश्चित करणे**
   - वापरकर्त्याने प्रवास कार्यक्रमाला मान्यता दिल्यावर, उड्डाणे, निवासस्थाने आणि आधीच नियोजित उपक्रमांचे बुकिंग करा.
   - पुष्टीचे तपशील वापरकर्त्याला पाठवा.

9. **सतत मदत पुरवणे**
   - प्रवासापूर्वी आणि प्रवासादरम्यान कोणतेही बदल किंवा अतिरिक्त विनंत्यांसाठी वापरकर्त्याला मदत करण्यास उपलब्ध रहा.
   - उदाहरण: “प्रवासादरम्यान तुम्हाला आणखी काही मदत हवी असल्यास, कधीही माझ्याशी संपर्क साधा!"

### संवादाचे उदाहरण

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

## ३. सुधारक RAG प्रणाली

सुरुवातीला RAG Tool आणि Pre-emptive Context Load यांतील फरक समजून घेऊया

![RAG विरुद्ध संदर्भ लोड करणे](../../../translated_images/mr/rag-vs-context.9eae588520c00921.webp)

### पुनर्प्राप्ती-संवर्धित निर्मिती (RAG)

RAG मध्ये पुनर्प्राप्ती प्रणाली आणि जनरेटिव्ह मॉडेल यांचे एकत्रीकरण केले जाते. प्रश्न विचारल्यावर, पुनर्प्राप्ती प्रणाली बाह्य स्रोतामधून संबंधित दस्तऐवज किंवा डेटा मिळवते आणि मिळालेली ही माहिती जनरेटिव्ह मॉडेलच्या इनपुटमध्ये जोडली जाते. यामुळे मॉडेलला अधिक अचूक आणि संदर्भानुरूप उत्तरे तयार करता येतात.

RAG प्रणालीमध्ये, एजंट ज्ञानसंग्रहातून संबंधित माहिती मिळवतो आणि योग्य उत्तरे किंवा कृती तयार करण्यासाठी तिचा वापर करतो.

### सुधारक RAG दृष्टिकोन

सुधारक RAG दृष्टिकोनात चुका दुरुस्त करण्यासाठी आणि AI एजंटची अचूकता सुधारण्यासाठी RAG तंत्रांचा वापर केला जातो. यात पुढील गोष्टींचा समावेश होतो:

1. **प्रॉम्प्टिंग तंत्र**: संबंधित माहिती मिळवण्यासाठी एजंटला मार्गदर्शन करणारे विशिष्ट प्रॉम्प्ट वापरणे.
2. **साधन**: मिळवलेल्या माहितीची प्रासंगिकता तपासून अचूक उत्तरे तयार करण्यास एजंटला सक्षम करणारे अल्गोरिदम आणि यंत्रणा लागू करणे.
3. **मूल्यमापन**: एजंटच्या कामगिरीचे सतत मूल्यमापन करून त्याची अचूकता आणि कार्यक्षमता वाढवण्यासाठी बदल करणे.

#### उदाहरण: शोध एजंटमधील सुधारक RAG

वापरकर्त्यांच्या प्रश्नांची उत्तरे देण्यासाठी वेबवरून माहिती मिळवणाऱ्या शोध एजंटचा विचार करा. सुधारक RAG दृष्टिकोनात पुढील गोष्टींचा समावेश असू शकतो:

1. **प्रॉम्प्टिंग तंत्र**: वापरकर्त्याच्या इनपुटनुसार शोध प्रश्न तयार करणे.
2. **साधन**: शोध परिणामांना क्रम देण्यासाठी आणि त्यांची छाननी करण्यासाठी नैसर्गिक भाषा प्रक्रिया व मशीन लर्निंग अल्गोरिदम वापरणे.
3. **मूल्यमापन**: मिळवलेल्या माहितीतील चुकीचे तपशील ओळखण्यासाठी आणि दुरुस्त करण्यासाठी वापरकर्त्याच्या अभिप्रायाचे विश्लेषण करणे.

### Travel Agent मधील सुधारक RAG

सुधारक RAG (पुनर्प्राप्ती-संवर्धित निर्मिती) मुळे AI ची माहिती मिळवण्याची व तयार करण्याची क्षमता वाढते आणि त्याचवेळी चुकीचे तपशीलही दुरुस्त केले जातात. अधिक अचूक आणि संबंधित प्रवास शिफारसी देण्यासाठी Travel Agent सुधारक RAG दृष्टिकोन कसा वापरू शकतो, ते पाहूया.

यात पुढील गोष्टींचा समावेश होतो:

- **प्रॉम्प्टिंग तंत्र:** संबंधित माहिती मिळवण्यासाठी एजंटला मार्गदर्शन करणारे विशिष्ट प्रॉम्प्ट वापरणे.
- **साधन:** मिळवलेल्या माहितीची प्रासंगिकता तपासून अचूक उत्तरे तयार करण्यास एजंटला सक्षम करणारे अल्गोरिदम आणि यंत्रणा लागू करणे.
- **मूल्यमापन:** एजंटच्या कामगिरीचे सतत मूल्यमापन करून त्याची अचूकता आणि कार्यक्षमता वाढवण्यासाठी बदल करणे.

#### Travel Agent मध्ये सुधारक RAG लागू करण्याची पावले

1. **वापरकर्त्याशी प्रारंभिक संवाद**
   - Travel Agent वापरकर्त्याकडून गंतव्यस्थान, प्रवासाच्या तारखा, बजेट आणि आवडी यांसारख्या प्राथमिक पसंती जाणून घेतो.
   - उदाहरण:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **माहिती मिळवणे**
   - Travel Agent वापरकर्त्याच्या पसंतींनुसार उड्डाणे, निवासस्थाने, आकर्षणे आणि रेस्टॉरंट्सची माहिती मिळवतो.
   - उदाहरण:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **प्रारंभिक शिफारसी तयार करणे**
   - Travel Agent मिळवलेल्या माहितीचा वापर करून वैयक्तिकृत प्रवास कार्यक्रम तयार करतो.
   - उदाहरण:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **वापरकर्त्याचा अभिप्राय गोळा करणे**
   - Travel Agent वापरकर्त्याला प्रारंभिक शिफारसींबद्दल अभिप्राय विचारतो.
   - उदाहरण:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **सुधारक RAG प्रक्रिया**
   - **प्रॉम्प्टिंग तंत्र**: वापरकर्त्याच्या अभिप्रायानुसार Travel Agent नवीन शोध प्रश्न तयार करतो.
     - उदाहरण:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **साधन**: Travel Agent नवीन शोध परिणामांना क्रम देण्यासाठी आणि त्यांची छाननी करण्यासाठी अल्गोरिदम वापरतो; त्यात वापरकर्त्याच्या अभिप्रायानुसार प्रासंगिकतेला प्राधान्य दिले जाते.
     - उदाहरण:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **मूल्यमापन**: वापरकर्त्याच्या अभिप्रायाचे विश्लेषण करून आणि आवश्यक बदल करून Travel Agent आपल्या शिफारसींची प्रासंगिकता व अचूकता यांचे सतत मूल्यमापन करतो.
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

Travel Agent मध्ये सुधारक RAG दृष्टिकोन समाविष्ट करणारे Python कोडचे एक सोपे उदाहरण येथे दिले आहे:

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

### आगाऊ संदर्भ लोड करणे

आगाऊ संदर्भ लोड करताना क्वेरीवर प्रक्रिया करण्यापूर्वी मॉडेलमध्ये संबंधित संदर्भ किंवा पार्श्वभूमीची माहिती लोड केली जाते. यामुळे सुरुवातीपासूनच मॉडेलला ही माहिती उपलब्ध होते आणि प्रक्रियेदरम्यान अतिरिक्त डेटा मिळवण्याची गरज न पडता अधिक माहितीपूर्ण उत्तरे तयार करण्यात मदत होते.

Python मधील ट्रॅव्हल एजंट ॲप्लिकेशनसाठी आगाऊ संदर्भ लोड करणे कसे दिसू शकते याचे एक सोपे उदाहरण येथे दिले आहे:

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

#### स्पष्टीकरण

1. **प्रारंभिकीकरण (`__init__` पद्धत)**: ही `TravelAgent` क्लासमध्ये पॅरिस, टोकियो, न्यूयॉर्क आणि सिडनी यांसारख्या लोकप्रिय ठिकाणांची माहिती असलेला शब्दकोश आधीच लोड केला जातो. या शब्दकोशात प्रत्येक ठिकाणाचा देश, चलन, भाषा आणि प्रमुख आकर्षणे यांसारखे तपशील असतात.

2. **माहिती मिळवणे (`get_destination_info` पद्धत)**: वापरकर्ता एखाद्या विशिष्ट ठिकाणाबद्दल विचारतो, तेव्हा `get_destination_info` पद्धत आधीच लोड केलेल्या संदर्भ शब्दकोशातून संबंधित माहिती मिळवते.

संदर्भ आधीच लोड केल्यामुळे, ट्रॅव्हल एजंट ॲप्लिकेशनला ही माहिती बाह्य स्रोताकडून प्रत्यक्ष वेळेत मिळवावी न लागता वापरकर्त्यांच्या प्रश्नांना झटपट उत्तरे देता येतात. यामुळे ॲप्लिकेशन अधिक कार्यक्षम आणि प्रतिसादक्षम बनते.

### पुनरावृत्तीपूर्वी उद्दिष्टासह आराखड्याची सुरुवात करणे

उद्दिष्टासह आराखड्याची सुरुवात करणे म्हणजे स्पष्ट उद्दिष्ट किंवा अपेक्षित परिणाम मनात ठेवून काम सुरू करणे. हे उद्दिष्ट आधीच निश्चित केल्यामुळे, पुनरावृत्तीच्या प्रक्रियेत मॉडेल त्याचा मार्गदर्शक तत्त्व म्हणून वापर करू शकते. यामुळे प्रत्येक पुनरावृत्ती अपेक्षित परिणाम साध्य करण्याच्या दिशेने पुढे जाते आणि प्रक्रिया अधिक कार्यक्षम व केंद्रित होते.

Python मधील ट्रॅव्हल एजंटसाठी पुनरावृत्ती करण्यापूर्वी उद्दिष्टासह प्रवास आराखडा कसा सुरू करता येईल याचे उदाहरण येथे दिले आहे:

### परिस्थिती

एका ट्रॅव्हल एजंटला ग्राहकासाठी सानुकूल सुट्टीचे नियोजन करायचे आहे. ग्राहकाच्या आवडीनिवडी आणि बजेटनुसार त्याचे समाधान सर्वाधिक होईल असा प्रवासाचा कार्यक्रम तयार करणे हे उद्दिष्ट आहे.

### टप्पे

1. ग्राहकाच्या आवडीनिवडी आणि बजेट निश्चित करा.
2. या आवडीनिवडींवर आधारित प्रारंभिक आराखडा तयार करा.
3. ग्राहकाचे समाधान वाढवण्यासाठी आराखड्यात पुनरावृत्ती करून सुधारणा करा.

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

#### कोडचे स्पष्टीकरण

1. **प्रारंभिकीकरण (`__init__` पद्धत)**: ही `TravelAgent` क्लास संभाव्य ठिकाणांची यादी घेऊन सुरू होतो. प्रत्येक ठिकाणासाठी नाव, खर्च आणि उपक्रमाचा प्रकार यांसारखी वैशिष्ट्ये असतात.

2. **आराखड्याची सुरुवात (`bootstrap_plan` पद्धत)**: ही पद्धत ग्राहकाच्या आवडीनिवडी आणि बजेटवर आधारित प्रारंभिक प्रवास आराखडा तयार करते. ती ठिकाणांच्या यादीतून जाऊन ग्राहकाच्या आवडीनिवडींशी जुळणारी आणि बजेटमध्ये बसणारी ठिकाणे आराखड्यात समाविष्ट करते.

3. **आवडीनिवडींशी जुळवणे (`match_preferences` पद्धत)**: ही पद्धत एखादे ठिकाण ग्राहकाच्या आवडीनिवडींशी जुळते की नाही हे तपासते.

4. **आराखड्यात पुनरावृत्ती करणे (`iterate_plan` पद्धत)**: ही पद्धत ग्राहकाच्या आवडीनिवडी आणि बजेटच्या मर्यादा लक्षात घेऊन आराखड्यातील प्रत्येक ठिकाणाऐवजी अधिक योग्य ठिकाण ठेवण्याचा प्रयत्न करते आणि प्रारंभिक आराखड्यात सुधारणा करते.

5. **खर्च मोजणे (`calculate_cost` पद्धत)**: ही पद्धत संभाव्य नवीन ठिकाणासह सध्याच्या आराखड्याचा एकूण खर्च मोजते.

#### वापराचे उदाहरण

- **प्रारंभिक आराखडा**: ट्रॅव्हल एजंट प्रेक्षणीय स्थळे पाहण्याची ग्राहकाची आवड आणि $2000 चे बजेट यांवर आधारित प्रारंभिक आराखडा तयार करतो. $2000.
- **सुधारित आराखडा**: ट्रॅव्हल एजंट ग्राहकाच्या आवडीनिवडी आणि बजेटनुसार आराखड्यात पुनरावृत्ती करून सुधारणा करतो.

स्पष्ट उद्दिष्टासह आराखड्याची सुरुवात करून (उदा., ग्राहकाचे समाधान सर्वाधिक करणे) आणि आराखड्यात पुनरावृत्ती करून सुधारणा केल्यामुळे, ट्रॅव्हल एजंट ग्राहकासाठी सानुकूल आणि अनुकूलित प्रवासाचा कार्यक्रम तयार करू शकतो. या पद्धतीमुळे सुरुवातीपासूनच प्रवासाचा आराखडा ग्राहकाच्या आवडीनिवडी आणि बजेटशी जुळतो आणि प्रत्येक पुनरावृत्तीनंतर अधिक चांगला होतो.

### पुनर्क्रमवारी आणि गुणांकनासाठी LLM चा लाभ घेणे

मोठ्या भाषा मॉडेल्सचा (LLM चा) मिळवलेल्या दस्तऐवजांची किंवा तयार केलेल्या उत्तरांची उपयुक्तता आणि गुणवत्ता तपासून पुनर्क्रमवारी व गुणांकनासाठी वापर करता येतो. हे कसे कार्य करते ते पाहूया:

**माहिती पुनर्प्राप्ती:** प्रारंभिक पुनर्प्राप्ती टप्प्यात क्वेरीच्या आधारे संभाव्य दस्तऐवजांचा किंवा उत्तरांचा संच मिळवला जातो.

**पुनर्क्रमवारी:** LLM या पर्यायांचे मूल्यमापन करून त्यांची उपयुक्तता आणि गुणवत्तेनुसार पुनर्क्रमवारी करतो. यामुळे सर्वाधिक उपयुक्त आणि उच्च-गुणवत्तेची माहिती सर्वप्रथम दाखवली जाते.

**गुणांकन:** LLM प्रत्येक पर्यायाला त्याची उपयुक्तता आणि गुणवत्ता दर्शवणारे गुण देतो. यामुळे वापरकर्त्यासाठी सर्वोत्तम उत्तर किंवा दस्तऐवज निवडण्यात मदत होते.

पुनर्क्रमवारी आणि गुणांकनासाठी LLM चा लाभ घेतल्याने, प्रणाली अधिक अचूक आणि संदर्भानुरूप माहिती देऊ शकते आणि वापरकर्त्याचा एकूण अनुभव सुधारू शकते.

Python मध्ये वापरकर्त्याच्या आवडीनिवडींनुसार प्रवासाच्या ठिकाणांची पुनर्क्रमवारी आणि गुणांकन करण्यासाठी ट्रॅव्हल एजंट Large Language Model चा (LLM) कसा वापर करू शकतो याचे उदाहरण येथे दिले आहे:

#### परिस्थिती - आवडीनिवडीनुसार प्रवास

ट्रॅव्हल एजंटला ग्राहकाच्या आवडीनिवडीनुसार सर्वोत्तम प्रवासस्थळांची शिफारस करायची आहे. सर्वाधिक योग्य पर्याय दाखवले जातील याची खात्री करण्यासाठी LLM ठिकाणांची पुनर्क्रमवारी आणि गुणांकन करण्यात मदत करेल.

#### टप्पे:

1. वापरकर्त्याच्या आवडीनिवडी गोळा करा.
2. प्रवासासाठी संभाव्य ठिकाणांची यादी मिळवा.
3. वापरकर्त्याच्या आवडीनिवडीनुसार ठिकाणांची पुनर्क्रमवारी आणि गुणांकन करण्यासाठी LLM वापरा.

Azure OpenAI Services वापरण्यासाठी मागील उदाहरणात कसे बदल करता येतील ते येथे दिले आहे:

#### आवश्यकता

1. तुमच्याकडे Azure सदस्यता असणे आवश्यक आहे.
2. Azure OpenAI संसाधन तयार करा आणि तुमची API key मिळवा.

#### Python कोडचे उदाहरण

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

#### कोडचे स्पष्टीकरण - Preference Booker

1. **प्रारंभिकीकरण**: हा `TravelAgent` क्लास संभाव्य प्रवासस्थळांची यादी घेऊन सुरू होतो. प्रत्येक ठिकाणासाठी नाव आणि वर्णन यांसारखी वैशिष्ट्ये असतात.

2. **शिफारसी मिळवणे (`get_recommendations` पद्धत)**: ही पद्धत वापरकर्त्याच्या आवडीनिवडींवर आधारित Azure OpenAI सेवेसाठी प्रॉम्प्ट तयार करते आणि पुनर्क्रमवारी केलेली व गुणांकन केलेली ठिकाणे मिळवण्यासाठी Azure OpenAI API कडे HTTP POST विनंती पाठवते.

3. **प्रॉम्प्ट तयार करणे (`generate_prompt` पद्धत)**: ही पद्धत वापरकर्त्याच्या आवडीनिवडी आणि ठिकाणांची यादी यांचा समावेश असलेला Azure OpenAI साठीचा प्रॉम्प्ट तयार करते. दिलेल्या आवडीनिवडींनुसार ठिकाणांची पुनर्क्रमवारी आणि गुणांकन करण्यासाठी हा प्रॉम्प्ट मॉडेलला मार्गदर्शन करतो.

4. **API कॉल**: ही `requests` लायब्ररी Azure OpenAI API एंडपॉइंटकडे HTTP POST विनंती पाठवण्यासाठी वापरली जाते. प्रतिसादात पुनर्क्रमवारी केलेली आणि गुणांकन केलेली ठिकाणे असतात.

5. **वापराचे उदाहरण**: ट्रॅव्हल एजंट वापरकर्त्याच्या आवडीनिवडी गोळा करतो (उदा., प्रेक्षणीय स्थळे पाहण्यात आणि विविध संस्कृतींमध्ये रस) आणि प्रवासस्थळांसाठी पुनर्क्रमवारी केलेल्या व गुणांकन केलेल्या शिफारसी मिळवण्यासाठी Azure OpenAI सेवा वापरतो.

याऐवजी `your_azure_openai_api_key` तुमची वास्तविक Azure OpenAI API key आणि `https://your-endpoint.com/...` तुमच्या Azure OpenAI डिप्लॉयमेंटचा वास्तविक एंडपॉइंट URL वापरण्याची खात्री करा.

पुनर्क्रमवारी आणि गुणांकनासाठी LLM चा लाभ घेऊन, ट्रॅव्हल एजंट ग्राहकांना अधिक वैयक्तिकृत आणि उपयुक्त प्रवास शिफारसी देऊ शकतो आणि त्यांचा एकूण अनुभव सुधारू शकतो.

### RAG: प्रॉम्प्टिंग तंत्र की साधन

पुनर्प्राप्ती-वर्धित निर्मिती (RAG) AI एजंट विकसित करताना प्रॉम्प्टिंग तंत्र आणि साधन अशा दोन्ही प्रकारे वापरता येते. या दोघांमधील फरक समजून घेतल्यास, तुमच्या प्रकल्पांमध्ये RAG चा अधिक प्रभावीपणे उपयोग करता येतो.

#### प्रॉम्प्टिंग तंत्र म्हणून RAG

**हे काय आहे?**

- प्रॉम्प्टिंग तंत्र म्हणून, RAG मध्ये मोठ्या माहिती-संग्रहातून किंवा डेटाबेसमधून संबंधित माहिती मिळवण्यासाठी विशिष्ट क्वेरी किंवा प्रॉम्प्ट तयार केले जातात. त्यानंतर या माहितीचा वापर उत्तरे किंवा कृती तयार करण्यासाठी केला जातो.

**हे कसे कार्य करते:**

1. **प्रॉम्प्ट तयार करा**: हाती असलेले कार्य किंवा वापरकर्त्याने दिलेली माहिती यांवर आधारित सुबद्ध प्रॉम्प्ट किंवा क्वेरी तयार करा.
2. **माहिती मिळवा**: आधीपासून उपलब्ध असलेल्या ज्ञानाधारात किंवा डेटासेटमध्ये संबंधित डेटा शोधण्यासाठी प्रॉम्प्ट वापरा.
3. **उत्तर तयार करा**: मिळवलेली माहिती आणि जनरेटिव्ह AI मॉडेल्स एकत्र करून सर्वसमावेशक आणि सुसंगत उत्तर तयार करा.

**ट्रॅव्हल एजंटमधील उदाहरण**:

- वापरकर्त्याची विनंती: "मला पॅरिसमधील संग्रहालयांना भेट द्यायची आहे."
- प्रॉम्प्ट: "पॅरिसमधील सर्वोत्तम संग्रहालये शोधा."
- मिळवलेली माहिती: Louvre Museum, Musée d'Orsay इत्यादींबद्दलचे तपशील.
- तयार केलेले उत्तर: "पॅरिसमधील काही सर्वोत्तम संग्रहालये येथे आहेत: Louvre Museum, Musée d'Orsay आणि Centre Pompidou."

#### साधन म्हणून RAG

**हे काय आहे?**

- साधन म्हणून RAG ही एकात्मिक प्रणाली आहे जी माहिती पुनर्प्राप्ती आणि निर्मितीची प्रक्रिया स्वयंचलित करते. त्यामुळे प्रत्येक क्वेरीसाठी प्रॉम्प्ट हाताने तयार न करता विकसकांना गुंतागुंतीची AI कार्यक्षमता लागू करणे सोपे होते.

**हे कसे कार्य करते:**

1. **एकत्रीकरण**: AI एजंटच्या संरचनेत RAG समाविष्ट करा, ज्यामुळे तो माहिती पुनर्प्राप्ती आणि निर्मितीची कामे आपोआप हाताळू शकतो.
2. **स्वयंचलन**: वापरकर्त्याची विनंती मिळाल्यापासून अंतिम उत्तर तयार होईपर्यंतची संपूर्ण प्रक्रिया हे साधन हाताळते; प्रत्येक टप्प्यासाठी स्पष्ट प्रॉम्प्ट देण्याची गरज नसते.
3. **कार्यक्षमता**: माहिती पुनर्प्राप्ती आणि निर्मितीची प्रक्रिया सुलभ करून एजंटची कामगिरी वाढवते आणि अधिक जलद व अचूक उत्तरे देण्यास सक्षम करते.

**ट्रॅव्हल एजंटमधील उदाहरण**:

- वापरकर्त्याची विनंती: "मला पॅरिसमधील संग्रहालयांना भेट द्यायची आहे."
- RAG साधन: संग्रहालयांची माहिती आपोआप मिळवते आणि उत्तर तयार करते.
- तयार केलेले उत्तर: "पॅरिसमधील काही सर्वोत्तम संग्रहालये येथे आहेत: Louvre Museum, Musée d'Orsay आणि Centre Pompidou."

### तुलना

| पैलू                 | प्रॉम्प्टिंग तंत्र                                        | साधन                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **हाताने विरुद्ध स्वयंचलित**| प्रत्येक क्वेरीसाठी प्रॉम्प्ट हाताने तयार करणे.               | माहिती पुनर्प्राप्ती आणि निर्मितीची स्वयंचलित प्रक्रिया.       |
| **नियंत्रण**            | माहिती पुनर्प्राप्ती प्रक्रियेवर अधिक नियंत्रण देते.             | माहिती पुनर्प्राप्ती आणि निर्मिती सुलभ व स्वयंचलित करते.|
| **लवचिकता**        | विशिष्ट गरजांनुसार सानुकूल प्रॉम्प्ट तयार करता येतात.      | मोठ्या प्रमाणावरील अंमलबजावणीसाठी अधिक कार्यक्षम.       |
| **गुंतागुंत**         | प्रॉम्प्ट तयार करून त्यांत बदल करावे लागतात.                  | AI एजंटच्या संरचनेत समाकलित करणे अधिक सोपे. |

### व्यावहारिक उदाहरणे

**प्रॉम्प्टिंग तंत्राचे उदाहरण:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**साधनाचे उदाहरण:**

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

### उपयुक्ततेचे मूल्यमापन

AI एजंटच्या कामगिरीचा उपयुक्ततेचे मूल्यमापन हा एक महत्त्वाचा पैलू आहे. एजंटने मिळवलेली आणि तयार केलेली माहिती वापरकर्त्यासाठी योग्य, अचूक आणि उपयुक्त आहे याची खात्री यामुळे होते. व्यावहारिक उदाहरणे आणि तंत्रांसह AI एजंटमधील उपयुक्ततेचे मूल्यमापन कसे करावे ते पाहूया.

#### उपयुक्ततेचे मूल्यमापन करण्यातील मुख्य संकल्पना

1. **संदर्भाची जाणीव**:
   - संबंधित माहिती मिळवण्यासाठी आणि तयार करण्यासाठी एजंटला वापरकर्त्याच्या क्वेरीचा संदर्भ समजला पाहिजे.
   - उदाहरण: वापरकर्त्याने "पॅरिसमधील सर्वोत्तम रेस्टॉरंट्स" विचारल्यास, एजंटने खाद्यपदार्थांचा प्रकार आणि बजेट यांसारख्या वापरकर्त्याच्या आवडीनिवडी लक्षात घेतल्या पाहिजेत.

2. **अचूकता**:
   - एजंटने दिलेली माहिती वस्तुस्थितीच्या दृष्टीने अचूक आणि अद्ययावत असावी.
   - उदाहरण: बंद झालेल्या किंवा कालबाह्य पर्यायांऐवजी सध्या सुरू असलेल्या आणि चांगले अभिप्राय मिळालेल्या रेस्टॉरंट्सची शिफारस करणे.

3. **वापरकर्त्याचा हेतू**:
   - सर्वाधिक उपयुक्त माहिती देण्यासाठी एजंटने क्वेरीमागील वापरकर्त्याचा हेतू ओळखला पाहिजे.
   - उदाहरण: वापरकर्त्याने "कमी बजेटमधील हॉटेल्स" विचारल्यास, एजंटने परवडणाऱ्या पर्यायांना प्राधान्य दिले पाहिजे.

4. **अभिप्राय चक्र**:
   - वापरकर्त्यांचा अभिप्राय सतत गोळा करून त्याचे विश्लेषण केल्याने एजंटला उपयुक्ततेचे मूल्यमापन करण्याची प्रक्रिया सुधारता येते.
   - उदाहरण: भविष्यातील उत्तरे सुधारण्यासाठी आधीच्या शिफारसींवरील वापरकर्त्यांचे गुणांकन आणि अभिप्राय समाविष्ट करणे.

#### उपयुक्ततेचे मूल्यमापन करण्यासाठी व्यावहारिक तंत्रे

1. **उपयुक्तता गुणांकन**:
   - प्रत्येक मिळवलेल्या घटकाला वापरकर्त्याच्या क्वेरीशी आणि आवडीनिवडींशी तो किती चांगला जुळतो यानुसार उपयुक्ततेचे गुण द्या.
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

2. **गाळणी आणि क्रमवारी**:
   - असंबंधित घटक वगळा आणि उरलेल्या घटकांना त्यांच्या उपयुक्ततेच्या गुणांनुसार क्रम द्या.
   - उदाहरण:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **नैसर्गिक भाषा प्रक्रिया (NLP)**:
   - वापरकर्त्याची क्वेरी समजून घेण्यासाठी आणि संबंधित माहिती मिळवण्यासाठी NLP तंत्रांचा वापर करा.
   - उदाहरण:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **वापरकर्त्याचा अभिप्राय समाविष्ट करणे**:
   - दिलेल्या शिफारसींबद्दल वापरकर्त्यांचा अभिप्राय गोळा करा आणि भविष्यातील उपयुक्तता मूल्यमापनांमध्ये बदल करण्यासाठी त्याचा वापर करा.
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

#### उदाहरण: ट्रॅव्हल एजंटमधील उपयुक्ततेचे मूल्यमापन

ट्रॅव्हल एजंट प्रवासाच्या शिफारसींच्या उपयुक्ततेचे मूल्यमापन कसे करू शकतो याचे व्यावहारिक उदाहरण येथे दिले आहे:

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

### हेतूनुसार शोध

हेतूनुसार शोध घेण्यासाठी वापरकर्त्याच्या क्वेरीमागील मूळ उद्देश किंवा ध्येय समजून त्याचा अर्थ लावावा लागतो, जेणेकरून सर्वाधिक उपयुक्त माहिती मिळवता आणि तयार करता येईल. हा दृष्टिकोन केवळ कीवर्ड जुळवण्यापलीकडे जातो आणि वापरकर्त्याच्या खऱ्या गरजा व संदर्भ समजून घेण्यावर भर देतो.

#### हेतूनुसार शोधातील मुख्य संकल्पना

1. **वापरकर्त्याचा हेतू समजून घेणे**:
   - वापरकर्त्याच्या हेतूचे तीन मुख्य प्रकारांत वर्गीकरण करता येते: माहिती मिळवणे, नेव्हिगेशन आणि व्यवहार करणे.
     - **माहिती मिळवण्याचा हेतू**: वापरकर्त्याला एखाद्या विषयाविषयी माहिती हवी असते (उदा., "पॅरिसमधील सर्वोत्तम संग्रहालये कोणती?").
     - **नेव्हिगेशनचा हेतू**: वापरकर्त्याला एखाद्या विशिष्ट वेबसाइटवर किंवा पृष्ठावर जायचे असते (उदा., "Louvre Museum ची अधिकृत वेबसाइट").
     - **व्यवहाराचा हेतू**: वापरकर्त्याला विमानाचे तिकीट बुक करणे किंवा खरेदी करणे यांसारखा व्यवहार करायचा असतो (उदा., "पॅरिसला जाण्याचे विमानाचे तिकीट बुक करा").

2. **संदर्भाची जाणीव**:
   - वापरकर्त्याच्या क्वेरीच्या संदर्भाचे विश्लेषण केल्याने त्याचा हेतू अचूकपणे ओळखण्यास मदत होते. यामध्ये आधीचे संवाद, वापरकर्त्याच्या आवडीनिवडी आणि सध्याच्या क्वेरीचे विशिष्ट तपशील विचारात घेतले जातात.

3. **नैसर्गिक भाषा प्रक्रिया (NLP)**:
   - वापरकर्त्यांनी दिलेल्या नैसर्गिक भाषेतील क्वेरी समजून घेण्यासाठी आणि त्यांचा अर्थ लावण्यासाठी NLP तंत्रांचा वापर केला जातो. यामध्ये घटक ओळखणे, भावनांचे विश्लेषण आणि क्वेरीचे विश्लेषण यांसारख्या कामांचा समावेश होतो.

4. **वैयक्तिकीकरण**:
   - वापरकर्त्याचा इतिहास, आवडीनिवडी आणि अभिप्राय यांनुसार शोध परिणाम वैयक्तिकृत केल्याने मिळवलेल्या माहितीची उपयुक्तता वाढते.

#### व्यावहारिक उदाहरण: ट्रॅव्हल एजंटमध्ये हेतूनुसार शोध

हेतूनुसार शोध कसा लागू करता येतो हे पाहण्यासाठी ट्रॅव्हल एजंटचे उदाहरण घेऊया.

1. **वापरकर्त्यांच्या पसंती जाणून घेणे**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **वापरकर्त्याचा हेतू समजून घेणे**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **संदर्भाची जाणीव**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **परिणाम शोधणे आणि वैयक्तिकृत करणे**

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

5. **वापराचे उदाहरण**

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

## ४. साधन म्हणून कोड निर्मिती

कोड तयार करणारे एजंट AI मॉडेल्सचा वापर करून कोड लिहितात आणि चालवतात, ज्यामुळे गुंतागुंतीच्या समस्या सोडवता येतात आणि कार्ये स्वयंचलित करता येतात.

### कोड तयार करणारे एजंट

कोड तयार करणारे एजंट जनरेटिव्ह AI मॉडेल्सचा वापर करून कोड लिहितात आणि चालवतात. हे एजंट गुंतागुंतीच्या समस्या सोडवू शकतात, कार्ये स्वयंचलित करू शकतात आणि विविध प्रोग्रामिंग भाषांमध्ये कोड तयार करून व चालवून उपयुक्त माहिती देऊ शकतात.

#### व्यावहारिक उपयोग

1. **स्वयंचलित कोड निर्मिती**: डेटा विश्लेषण, वेब स्क्रॅपिंग किंवा मशीन लर्निंग यांसारख्या विशिष्ट कार्यांसाठी कोडचे तुकडे तयार करा.
2. **RAG म्हणून SQL**: डेटाबेसमधून डेटा मिळवण्यासाठी आणि त्यात बदल करण्यासाठी SQL क्वेरी वापरा.
3. **समस्या सोडवणे**: अल्गोरिदमचे ऑप्टिमायझेशन किंवा डेटाचे विश्लेषण यांसारख्या विशिष्ट समस्या सोडवण्यासाठी कोड तयार करा आणि चालवा.

#### उदाहरण: डेटा विश्लेषणासाठी कोड तयार करणारा एजंट

तुम्ही कोड तयार करणारा एजंट तयार करत आहात अशी कल्पना करा. तो पुढीलप्रमाणे कार्य करू शकतो:

1. **कार्य**: कल आणि नमुने ओळखण्यासाठी डेटासेटचे विश्लेषण करा.
2. **पायऱ्या**:
   - डेटासेट डेटा विश्लेषण साधनात लोड करा.
   - डेटा फिल्टर आणि एकत्रित करण्यासाठी SQL क्वेरी तयार करा.
   - क्वेरी चालवा आणि परिणाम मिळवा.
   - दृश्यरूपे आणि निष्कर्ष तयार करण्यासाठी परिणामांचा वापर करा.
3. **आवश्यक संसाधने**: डेटासेट, डेटा विश्लेषण साधने आणि SQL क्षमतांचा प्रवेश.
4. **अनुभव**: भविष्यातील विश्लेषणांची अचूकता आणि उपयुक्तता सुधारण्यासाठी मागील विश्लेषणांचे परिणाम वापरा.

### उदाहरण: ट्रॅव्हल एजंटसाठी कोड तयार करणारा एजंट

या उदाहरणात, जनरेटिव्ह AI वापरून कोड तयार करणारा आणि चालवणारा ट्रॅव्हल एजंट तयार करू. प्रवासाचे पर्याय मिळवणे, परिणाम फिल्टर करणे आणि प्रवासाचा कार्यक्रम तयार करणे यांसारखी कामे हा एजंट करू शकतो.

#### कोड तयार करणाऱ्या एजंटचा आढावा

1. **वापरकर्त्यांच्या पसंती जाणून घेणे**: गंतव्यस्थान, प्रवासाच्या तारखा, बजेट आणि आवडी यांसारखी वापरकर्त्याने दिलेली माहिती गोळा करतो.
2. **डेटा मिळवण्यासाठी कोड तयार करणे**: उड्डाणे, हॉटेल्स आणि आकर्षणांबद्दलचा डेटा मिळवण्यासाठी कोडचे तुकडे तयार करतो.
3. **तयार केलेला कोड चालवणे**: रिअल-टाइम माहिती मिळवण्यासाठी तयार केलेला कोड चालवतो.
4. **प्रवासाचा कार्यक्रम तयार करणे**: मिळवलेला डेटा वैयक्तिकृत प्रवास योजनेत एकत्रित करतो.
5. **अभिप्रायानुसार बदल करणे**: वापरकर्त्याचा अभिप्राय मिळवतो आणि परिणाम अधिक चांगले करण्यासाठी आवश्यकतेनुसार कोड पुन्हा तयार करतो.

#### अंमलबजावणीची टप्प्याटप्प्याने प्रक्रिया

1. **वापरकर्त्यांच्या पसंती जाणून घेणे**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **डेटा मिळवण्यासाठी कोड तयार करणे**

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

3. **तयार केलेला कोड चालवणे**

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

4. **प्रवासाचा कार्यक्रम तयार करणे**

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

5. **अभिप्रायानुसार बदल करणे**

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

### पर्यावरण-जाणीव आणि तर्कशक्तीचा उपयोग

टेबलच्या स्कीमावर आधारित राहून पर्यावरण-जाणीव आणि तर्कशक्तीचा उपयोग केल्यास क्वेरी तयार करण्याची प्रक्रिया अधिक प्रभावी होऊ शकते.

हे कसे करता येईल याचे उदाहरण येथे दिले आहे:

1. **स्कीमा समजून घेणे**: सिस्टम टेबलची स्कीमा समजून घेईल आणि क्वेरी तयार करताना या माहितीचा आधार घेईल.
2. **अभिप्रायानुसार बदल करणे**: सिस्टम अभिप्रायानुसार वापरकर्त्याच्या पसंतींमध्ये बदल करेल आणि स्कीमामधील कोणती फील्ड अद्ययावत करायची हे ठरवेल.
3. **क्वेरी तयार करणे आणि चालवणे**: नवीन पसंतींनुसार अद्ययावत उड्डाणे आणि हॉटेल्सचा डेटा मिळवण्यासाठी सिस्टम क्वेरी तयार करून चालवेल.

या संकल्पना समाविष्ट करणारे अद्ययावत Python कोडचे उदाहरण येथे आहे:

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

#### स्पष्टीकरण - अभिप्रायानुसार बुकिंग

1. **स्कीमाची जाणीव**: ही `schema` शब्दकोश अभिप्रायानुसार पसंतींमध्ये कसा बदल करायचा हे ठरवतो. त्यात `favorites` आणि `avoid`यांसारखी फील्ड आणि त्यांच्याशी संबंधित बदल समाविष्ट आहेत.
2. **पसंतींमध्ये बदल करणे (`adjust_based_on_feedback` पद्धत)**: ही पद्धत वापरकर्त्याच्या अभिप्रायानुसार पसंतींमध्ये बदल करते.
3. **पर्यावरणावर आधारित बदल (`adjust_based_on_environment` पद्धत)**: ही पद्धत स्कीमा आणि अभिप्रायानुसार बदल सानुकूलित करते.
4. **क्वेरी तयार करणे आणि चालवणे**: समायोजित केलेल्या पसंतींनुसार अद्ययावत उड्डाणे आणि हॉटेल्सचा डेटा मिळवण्यासाठी सिस्टम कोड तयार करते आणि या क्वेरी चालवल्याचे अनुकरण करते.
5. **प्रवासाचा कार्यक्रम तयार करणे**: नवीन उड्डाणे, हॉटेल्स आणि आकर्षणांच्या डेटावर आधारित सिस्टम अद्ययावत प्रवासाचा कार्यक्रम तयार करते.

सिस्टमला पर्यावरणाची जाणीव करून देऊन आणि स्कीमाच्या आधारे तर्क लावल्यास, ती अधिक अचूक आणि उपयुक्त क्वेरी तयार करू शकते. त्यामुळे प्रवासाच्या शिफारसी अधिक चांगल्या होतात आणि वापरकर्त्याचा अनुभव अधिक वैयक्तिकृत होतो.

### पुनर्प्राप्ती-वर्धित निर्मितीसाठी SQL वापरणे (RAG) तंत्र

SQL (स्ट्रक्चर्ड क्वेरी लँग्वेज) डेटाबेसशी संवाद साधण्यासाठी हे एक प्रभावी साधन आहे. पुनर्प्राप्ती-वर्धित निर्मितीचा भाग म्हणून वापरल्यास (RAG) पद्धतीत, AI एजंटना प्रतिसाद किंवा कृती तयार करण्यासाठी माहिती मिळावी म्हणून SQL डेटाबेसमधून उपयुक्त डेटा मिळवू शकते. ट्रॅव्हल एजंटच्या संदर्भात RAG तंत्र म्हणून SQL कसे वापरता येते ते पाहू.

#### मुख्य संकल्पना

1. **डेटाबेसशी संवाद**:
   - डेटाबेसमध्ये क्वेरी करण्यासाठी, उपयुक्त माहिती मिळवण्यासाठी आणि डेटामध्ये बदल करण्यासाठी SQL वापरले जाते.
   - उदाहरण: प्रवासाच्या डेटाबेसमधून उड्डाणांचा तपशील, हॉटेलची माहिती आणि आकर्षणे मिळवणे.

2. **RAG सोबत एकत्रीकरण**:
   - वापरकर्त्याने दिलेल्या माहिती आणि पसंतींवर आधारित SQL क्वेरी तयार केल्या जातात.
   - मिळवलेला डेटा नंतर वैयक्तिकृत शिफारसी किंवा कृती तयार करण्यासाठी वापरला जातो.

3. **गतिशील क्वेरी निर्मिती**:
   - AI एजंट संदर्भ आणि वापरकर्त्याच्या गरजांनुसार गतिशील SQL क्वेरी तयार करतो.
   - उदाहरण: बजेट, तारखा आणि आवडींनुसार परिणाम फिल्टर करण्यासाठी SQL क्वेरी सानुकूलित करणे.

#### उपयोग

- **स्वयंचलित कोड निर्मिती**: विशिष्ट कार्यांसाठी कोडचे तुकडे तयार करा.
- **RAG म्हणून SQL**: डेटामध्ये बदल करण्यासाठी SQL क्वेरी वापरा.
- **समस्या सोडवणे**: समस्या सोडवण्यासाठी कोड तयार करा आणि चालवा.

**उदाहरण**:
डेटा विश्लेषण एजंट:

1. **कार्य**: कल शोधण्यासाठी डेटासेटचे विश्लेषण करा.
2. **पायऱ्या**:
   - डेटासेट लोड करा.
   - डेटा फिल्टर करण्यासाठी SQL क्वेरी तयार करा.
   - क्वेरी चालवा आणि परिणाम मिळवा.
   - दृश्यरूपे आणि निष्कर्ष तयार करा.
3. **संसाधने**: डेटासेटचा प्रवेश, SQL क्षमता.
4. **अनुभव**: भविष्यातील विश्लेषणे सुधारण्यासाठी मागील परिणाम वापरा.

#### व्यावहारिक उदाहरण: ट्रॅव्हल एजंटमध्ये SQL वापरणे

1. **वापरकर्त्यांच्या पसंती जाणून घेणे**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL क्वेरी तयार करणे**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL क्वेरी चालवणे**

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

4. **शिफारसी तयार करणे**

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

#### SQL क्वेरींची उदाहरणे

1. **उड्डाणाची क्वेरी**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **हॉटेलची क्वेरी**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **आकर्षणाची क्वेरी**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

पुनर्प्राप्ती-वर्धित निर्मितीचा भाग म्हणून SQL वापरून (RAG) तंत्राचा लाभ घेतल्यास, ट्रॅव्हल एजंटसारखे AI एजंट अचूक आणि वैयक्तिकृत शिफारसी देण्यासाठी उपयुक्त डेटा गतिशीलपणे मिळवू आणि वापरू शकतात.

### मेटाकॉग्निशनचे उदाहरण

मेटाकॉग्निशनची अंमलबजावणी दाखवण्यासाठी, अशी एक साधी प्रणाली तयार करू जी *निर्णय घेण्याच्या प्रक्रियेवर विचार करते* आणि समस्या सोडवते. या उदाहरणात, हॉटेलची निवड सर्वोत्तम करण्याचा प्रयत्न करणारी प्रणाली तयार करू; मात्र ती स्वतःच्या तर्काचे मूल्यमापनही करेल आणि चुका किंवा कमी योग्य निवडी झाल्यास आपली रणनीती बदलेल.

किंमत आणि गुणवत्ता यांच्या एकत्रित आधारावर हॉटेल निवडणारे एजंटचे साधे उदाहरण घेऊन आपण हे अनुकरण करू. एजंट आपल्या निर्णयांवर “विचार” करेल आणि त्यानुसार बदल करेल.

#### हे मेटाकॉग्निशन कसे दर्शवते:

1. **प्रारंभिक निर्णय**: गुणवत्तेचा परिणाम लक्षात न घेता एजंट सर्वात स्वस्त हॉटेल निवडेल.
2. **चिंतन आणि मूल्यमापन**: प्रारंभिक निवडीनंतर, वापरकर्त्याच्या अभिप्रायाच्या आधारे हॉटेलची निवड “वाईट” आहे का हे एजंट तपासेल. हॉटेलची गुणवत्ता खूपच कमी असल्याचे आढळल्यास, तो आपल्या तर्कप्रक्रियेवर विचार करेल.
3. **रणनीतीत बदल**: चिंतनानुसार एजंट आपली रणनीती बदलतो आणि “सर्वात स्वस्त” याऐवजी “highest_quality” निवडतो. त्यामुळे पुढील पुनरावृत्त्यांमध्ये त्याची निर्णयप्रक्रिया सुधारते.

याचे उदाहरण येथे आहे:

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

#### एजंटची मेटाकॉग्निशन क्षमता

येथे महत्त्वाची गोष्ट म्हणजे एजंटची ही क्षमता:
- आपल्या आधीच्या निवडी आणि निर्णयप्रक्रियेचे मूल्यमापन करणे.
- त्या चिंतनाच्या आधारे आपली रणनीती बदलणे, म्हणजेच प्रत्यक्षातील मेटाकॉग्निशन.

ही मेटाकॉग्निशनची एक साधी पद्धत आहे. यात अंतर्गत अभिप्रायाच्या आधारे सिस्टम आपल्या तर्कप्रक्रियेत बदल करू शकते.

### निष्कर्ष

मेटाकॉग्निशन हे एक प्रभावी साधन आहे, जे AI एजंटच्या क्षमतांमध्ये लक्षणीय वाढ करू शकते. मेटाकॉग्निटिव्ह प्रक्रिया समाविष्ट करून, तुम्ही अधिक बुद्धिमान, अनुकूल आणि कार्यक्षम एजंट तयार करू शकता. AI एजंटमधील मेटाकॉग्निशनच्या रोचक जगाचा अधिक अभ्यास करण्यासाठी अतिरिक्त संसाधनांचा वापर करा.

### मेटाकॉग्निशन डिझाइन पॅटर्नबद्दल आणखी प्रश्न आहेत?

सहभागी व्हा [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळेतील सत्रांना उपस्थित राहण्यासाठी आणि AI एजंट्सविषयीच्या तुमच्या प्रश्नांची उत्तरे मिळवण्यासाठी.

## मागील धडा

[मल्टी-एजंट डिझाइन पॅटर्न](../08-multi-agent/README.md)

## पुढील धडा

[उत्पादन वातावरणातील AI एजंट्स](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->