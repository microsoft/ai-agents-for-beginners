[![Disenyo ng Multi-Agent](../../../translated_images/tl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_
# Metakognisyon sa mga AI Agent

## Panimula

Gumagana ang [Python notebook](./code_samples/09-python-agent-framework.ipynb) sa isang proyekto ng Foundry gamit ang iyong pag-sign in sa CLI. Sundin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup); hindi kailangan para sa notebook ang API key na ipinapakita sa hiwalay na halimbawa sa ibaba.

Maligayang pagdating sa aralin tungkol sa metakognisyon sa mga AI agent! Idinisenyo ang kabanatang ito para sa mga baguhan na interesado kung paano mapag-iisipan ng mga AI agent ang sarili nilang mga proseso ng pag-iisip. Sa pagtatapos ng araling ito, mauunawaan mo ang mahahalagang konsepto at magkakaroon ka ng mga praktikal na halimbawa para mailapat ang metakognisyon sa disenyo ng AI agent.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

1. Maunawaan ang mga implikasyon ng mga siklo ng pangangatwiran sa mga depinisyon ng agent.
2. Gumamit ng mga pamamaraan sa pagpaplano at pagsusuri para makatulong sa mga agent na nagwawasto sa sarili.
3. Lumikha ng sarili mong mga agent na kayang manipulahin ang code upang magawa ang mga gawain.

## Panimula sa Metakognisyon

Tumutukoy ang metakognisyon sa mas mataas na antas ng mga prosesong kognitibo na kinabibilangan ng pag-iisip tungkol sa sariling pag-iisip. Para sa mga AI agent, nangangahulugan ito ng kakayahang suriin at isaayos ang mga kilos ng mga ito batay sa kamalayan sa sarili at mga nakaraang karanasan. Mahalagang konsepto ang metakognisyon, o “pag-iisip tungkol sa pag-iisip,” sa pagbuo ng mga agentic AI system. Kabilang dito ang pagkakaroon ng kamalayan ng mga AI system sa sarili nilang mga panloob na proseso at kakayahang subaybayan, kontrolin, at iangkop ang asal ng mga ito nang naaayon. Gaya ng ginagawa natin kapag inuunawa natin ang sitwasyon o sinusuri ang isang problema. Makakatulong ang kamalayang ito sa sarili sa mga AI system para makapagpasya nang mas mahusay, matukoy ang mga pagkakamali, at mapahusay ang pagganap ng mga ito sa paglipas ng panahon—na muling nag-uugnay sa Turing test at sa debate tungkol sa kung sasakupin ba ng AI ang mundo.

Sa konteksto ng mga agentic AI system, makakatulong ang metakognisyon sa pagharap sa ilang hamon, gaya ng:
- Transparency: Pagtiyak na maipapaliwanag ng mga AI system ang kanilang pangangatwiran at mga pasya.
- Pangangatwiran: Pagpapahusay sa kakayahan ng mga AI system na pagsamahin ang impormasyon at gumawa ng matitibay na pasya.
- Pag-aangkop: Pagpapahintulot sa mga AI system na umangkop sa mga bagong kapaligiran at nagbabagong kondisyon.
- Pagdama: Pagpapahusay sa katumpakan ng mga AI system sa pagkilala at pagbibigay-kahulugan sa datos mula sa kanilang kapaligiran.

### Ano ang Metakognisyon?

Ang metakognisyon, o “pag-iisip tungkol sa pag-iisip,” ay isang prosesong kognitibo na mas mataas ang antas at kinabibilangan ng kamalayan sa sarili at pagsasaayos sa sariling mga prosesong kognitibo. Sa larangan ng AI, binibigyang-kakayahan ng metakognisyon ang mga agent na suriin at iangkop ang kanilang mga estratehiya at kilos, na nagpapahusay sa kakayahan nilang lumutas ng problema at magpasya. Sa pag-unawa sa metakognisyon, makakagawa ka ng mga AI agent na hindi lamang mas matalino kundi mas madaling umangkop at mas episyente rin. Sa tunay na metakognisyon, makikita mong tahasang nangangatwiran ang AI tungkol sa sarili nitong pangangatwiran.

Halimbawa: “Mas pinili ko ang mas murang mga biyahe dahil… Baka may mga direktang biyahe akong hindi napansin, kaya susuriin ko ulit.”
Pagsubaybay kung paano o bakit nito pinili ang isang partikular na ruta.
- Pagpuna na nagkamali ito dahil labis itong umasa sa mga kagustuhan ng user noong nakaraan, kaya binabago nito ang estratehiya sa pagpapasya at hindi lamang ang panghuling rekomendasyon.
- Pagtukoy sa mga pattern gaya ng, “Sa tuwing mababanggit ng user na ‘masyadong matao,’ hindi lang dapat ako mag-alis ng ilang atraksyon kundi dapat ko ring pag-isipan kung may mali sa paraan ko ng pagpili ng ‘mga pangunahing atraksyon’ kung palagi kong ibinabatay ang ranggo sa kasikatan.”

### Kahalagahan ng Metakognisyon sa mga AI Agent

Mahalaga ang papel ng metakognisyon sa disenyo ng AI agent sa ilang kadahilanan:

![Kahalagahan ng Metakognisyon](../../../translated_images/tl/importance-of-metacognition.b381afe9aae352f7.webp)

- Pagninilay sa Sarili: Nasusuri ng mga agent ang sarili nilang pagganap at natutukoy ang mga bahaging maaari pang pagbutihin.
- Kakayahang Umangkop: Nabibigyang-daan ang mga agent na baguhin ang kanilang mga estratehiya batay sa mga nakaraang karanasan at nagbabagong kapaligiran.
- Pagwawasto ng Error: Kusang natutukoy at naitatama ng mga agent ang mga error, na nagbubunga ng mas tumpak na mga resulta.
- Pamamahala ng mga Mapagkukunan: Napapahusay ng mga agent ang paggamit ng mga mapagkukunan, gaya ng oras at lakas-pagkuwenta, sa pamamagitan ng pagpaplano at pagsusuri sa kanilang mga kilos.

## Mga Bahagi ng isang AI Agent

Bago talakayin ang mga prosesong metakognitibo, mahalagang maunawaan ang mga pangunahing bahagi ng isang AI agent. Karaniwang binubuo ang isang AI agent ng:

- Persona: Ang personalidad at mga katangian ng agent na nagtatakda kung paano ito nakikipag-ugnayan sa mga user.
- Mga Tool: Ang mga kakayahan at tungkuling kayang gampanan ng agent.
- Mga Kasanayan: Ang kaalaman at kadalubhasaan ng agent.

Nagtutulungan ang mga bahaging ito upang bumuo ng isang “yunit ng kadalubhasaan” na kayang magsagawa ng mga partikular na gawain.

**Halimbawa**:
Isaalang-alang ang isang travel agent—isang serbisyo ng agent na hindi lamang nagpaplano ng iyong bakasyon kundi nag-aangkop din ng ruta nito batay sa real-time na datos at mga karanasan ng mga customer sa kanilang mga nakaraang biyahe.

### Halimbawa: Metakognisyon sa isang Serbisyo ng Travel Agent

Isipin mong nagdidisenyo ka ng serbisyong travel agent na pinapagana ng AI. Tinutulungan ng agent na ito, ang “Travel Agent,” ang mga user na magplano ng kanilang mga bakasyon. Para maisama ang metakognisyon, kailangang suriin at isaayos ng Travel Agent ang mga kilos nito batay sa kamalayan sa sarili at mga nakaraang karanasan. Narito kung paano makatutulong ang metakognisyon:

#### Kasalukuyang Gawain

Ang kasalukuyang gawain ay tulungan ang isang user na magplano ng biyahe papuntang Paris.

#### Mga Hakbang sa Pagkumpleto ng Gawain

1. **Alamin ang mga Kagustuhan ng User**: Tanungin ang user tungkol sa mga petsa ng biyahe, badyet, mga interes (hal., mga museo, lutuin, pamimili), at anumang partikular na kinakailangan.
2. **Kumuha ng Impormasyon**: Maghanap ng mga opsiyon sa flight, matutuluyan, atraksyon, at restawran na tumutugma sa mga kagustuhan ng user.
3. **Bumuo ng mga Rekomendasyon**: Magbigay ng personalisadong iskedyul ng biyahe na may mga detalye ng flight, reserbasyon sa hotel, at mga mungkahing aktibidad.
4. **Mag-ayos Batay sa Feedback**: Hingin sa user ang feedback tungkol sa mga rekomendasyon at gawin ang mga kinakailangang pagbabago.

#### Mga Kinakailangang Mapagkukunan

- Access sa mga database ng pagpapareserba ng flight at hotel.
- Impormasyon tungkol sa mga atraksyon at restawran sa Paris.
- Datos ng feedback ng user mula sa mga nakaraang pakikipag-ugnayan.

#### Karanasan at Pagninilay sa Sarili

Gumagamit ang Travel Agent ng metakognisyon para suriin ang pagganap nito at matuto mula sa mga nakaraang karanasan. Halimbawa:

1. **Pagsusuri sa Feedback ng User**: Sinusuri ng Travel Agent ang feedback ng user para malaman kung aling mga rekomendasyon ang nagustuhan at kung alin ang hindi. Inaayon nito ang mga susunod na mungkahi batay rito.
2. **Kakayahang Umangkop**: Kung nabanggit na dati ng isang user na ayaw niya sa mga mataong lugar, iiwasan ng Travel Agent na magrekomenda ng mga sikat na pasyalan sa mga oras ng dagsa ng tao sa mga susunod na pagkakataon.
3. **Pagwawasto ng Error**: Kung nagkamali ang Travel Agent sa isang nakaraang pagpapareserba, gaya ng pagmumungkahi ng hotel na wala nang bakante, matututo itong mas masusing tiyakin ang availability bago magbigay ng mga rekomendasyon.

#### Praktikal na Halimbawa para sa Developer

Narito ang pinasimpleng halimbawa ng magiging hitsura ng code ng Travel Agent kapag isinama rito ang metakognisyon:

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

#### Bakit Mahalaga ang Metakognisyon

- **Pagninilay sa Sarili**: Nasusuri ng mga agent ang kanilang pagganap at natutukoy ang mga bahaging maaari pang pagbutihin.
- **Kakayahang Umangkop**: Nabibigyang-daan ang mga agent na baguhin ang kanilang mga estratehiya batay sa feedback at nagbabagong mga kondisyon.
- **Pagwawasto ng Error**: Kusang natutukoy at naitatama ng mga agent ang mga pagkakamali.
- **Pamamahala ng mga Mapagkukunan**: Napapahusay ng mga agent ang paggamit ng mga mapagkukunan, gaya ng oras at lakas-pagkuwenta.

Sa pagsasama ng metakognisyon, makapagbibigay ang Travel Agent ng mas personalisado at tumpak na mga rekomendasyon sa paglalakbay, na magpapahusay sa pangkalahatang karanasan ng user.

---

## 2. Pagpaplano sa mga Agent

Mahalagang bahagi ng asal ng mga AI agent ang pagpaplano. Kabilang dito ang paglalahad ng mga hakbang na kailangan para makamit ang isang layunin, habang isinasaalang-alang ang kasalukuyang kalagayan, mga mapagkukunan, at mga posibleng balakid.

### Mga Elemento ng Pagpaplano

- **Kasalukuyang Gawain**: Malinaw na tukuyin ang gawain.
- **Mga Hakbang sa Pagkumpleto ng Gawain**: Hatiin ang gawain sa mga hakbang na madaling pangasiwaan.
- **Mga Kinakailangang Mapagkukunan**: Tukuyin ang mga kinakailangang mapagkukunan.
- **Karanasan**: Gamitin ang mga nakaraang karanasan bilang batayan sa pagpaplano.

**Halimbawa**:
Narito ang mga hakbang na kailangang gawin ng Travel Agent para epektibong matulungan ang isang user na magplano ng biyahe:

### Mga Hakbang para sa Travel Agent

1. **Alamin ang mga Kagustuhan ng User**
   - Tanungin ang user tungkol sa mga detalye ng mga petsa ng biyahe, badyet, mga interes, at anumang partikular na kinakailangan.
   - Mga halimbawa: “Kailan mo planong bumiyahe?” “Ano ang saklaw ng iyong badyet?” “Anong mga aktibidad ang gusto mong gawin kapag nagbabakasyon?”

2. **Kumuha ng Impormasyon**
   - Maghanap ng mga angkop na opsiyon sa paglalakbay batay sa mga kagustuhan ng user.
   - **Mga Flight**: Maghanap ng mga available na flight na pasok sa badyet ng user at sa mga gusto niyang petsa ng biyahe.
   - **Matutuluyan**: Maghanap ng mga hotel o paupahang ari-arian na tumutugma sa mga kagustuhan ng user tungkol sa lokasyon, presyo, at mga pasilidad.
   - **Mga Atraksyon at Restawran**: Tukuyin ang mga sikat na atraksyon, aktibidad, at kainan na naaayon sa mga interes ng user.

3. **Bumuo ng mga Rekomendasyon**
   - Pagsama-samahin ang nakuhang impormasyon sa isang personalisadong iskedyul ng biyahe.
   - Magbigay ng mga detalye gaya ng mga opsiyon sa flight, reserbasyon sa hotel, at mga mungkahing aktibidad, at tiyaking naaayon ang mga rekomendasyon sa mga kagustuhan ng user.

4. **Ipakita sa User ang Iskedyul ng Biyahe**
   - Ibahagi sa user ang iminungkahing iskedyul ng biyahe para masuri niya ito.
   - Halimbawa: “Narito ang iminungkahing iskedyul para sa biyahe mo papuntang Paris. Kabilang dito ang mga detalye ng flight, mga booking sa hotel, at listahan ng mga inirerekomendang aktibidad at restawran. Sabihin mo sa akin kung ano ang palagay mo!”

5. **Kunin ang Feedback**
   - Hingin sa user ang feedback tungkol sa iminungkahing iskedyul ng biyahe.
   - Mga halimbawa: “Gusto mo ba ang mga opsiyon sa flight?” “Angkop ba sa mga pangangailangan mo ang hotel?” “May mga aktibidad ka bang gustong idagdag o alisin?”

6. **Mag-ayos Batay sa Feedback**
   - Baguhin ang iskedyul ng biyahe batay sa feedback ng user.
   - Gawin ang mga kinakailangang pagbabago sa mga rekomendasyon sa flight, matutuluyan, at aktibidad para mas tumugma ang mga ito sa mga kagustuhan ng user.

7. **Panghuling Pagkumpirma**
   - Ipakita sa user ang na-update na iskedyul ng biyahe para sa panghuling pagkumpirma.
   - Halimbawa: “Ginawa ko na ang mga pagbabago batay sa iyong feedback. Narito ang na-update na iskedyul ng biyahe. Ayos ba ang lahat para sa iyo?”

8. **Mag-book at Kumpirmahin ang mga Reserbasyon**
   - Kapag inaprubahan na ng user ang iskedyul ng biyahe, magpatuloy sa pag-book ng mga flight, matutuluyan, at anumang nakaplanong aktibidad.
   - Ipadala sa user ang mga detalye ng pagkumpirma.

9. **Magbigay ng Patuloy na Suporta**
   - Manatiling handang tumulong sa user sa anumang pagbabago o karagdagang kahilingan bago at habang bumibiyahe siya.
   - Halimbawa: “Kung kailangan mo pa ng tulong habang nasa biyahe, huwag mag-atubiling makipag-ugnayan sa akin anumang oras!”

### Halimbawa ng Pakikipag-ugnayan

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

## 3. Corrective RAG System

Una, unawain muna natin ang pagkakaiba ng RAG Tool at Pre-emptive Context Load

![RAG kumpara sa Paglo-load ng Konteksto](../../../translated_images/tl/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

Pinagsasama ng RAG ang isang sistema ng pagkuha ng impormasyon at isang generative model. Kapag may query, kinukuha ng sistema ng pagkuha ng impormasyon ang mga kaugnay na dokumento o datos mula sa panlabas na pinagmulan, at ginagamit ang impormasyong ito upang dagdagan ang input ng generative model. Tinutulungan nito ang model na makabuo ng mga tugong mas tumpak at mas angkop sa konteksto.

Sa isang RAG system, kumukuha ang agent ng kaugnay na impormasyon mula sa knowledge base at ginagamit ito para bumuo ng mga angkop na tugon o kilos.

### Pamamaraan ng Corrective RAG

Nakatuon ang pamamaraan ng Corrective RAG sa paggamit ng mga teknik ng RAG upang itama ang mga error at pahusayin ang katumpakan ng mga AI agent. Kabilang dito ang:

1. **Pamamaraan sa Prompt**: Paggamit ng mga partikular na prompt para gabayan ang agent sa pagkuha ng kaugnay na impormasyon.
2. **Tool**: Pagpapatupad ng mga algorithm at mekanismong nagbibigay-kakayahan sa agent na suriin ang kaugnayan ng nakuhang impormasyon at bumuo ng mga tumpak na tugon.
3. **Pagsusuri**: Patuloy na pagtatasa sa pagganap ng agent at paggawa ng mga pagbabago upang mapahusay ang katumpakan at episyensiya nito.

#### Halimbawa: Corrective RAG sa isang Search Agent

Isaalang-alang ang isang search agent na kumukuha ng impormasyon mula sa web para sagutin ang mga query ng user. Maaaring kabilang sa pamamaraan ng Corrective RAG ang:

1. **Pamamaraan sa Prompt**: Pagbuo ng mga query sa paghahanap batay sa input ng user.
2. **Tool**: Paggamit ng natural language processing at mga algorithm ng machine learning para bigyan ng ranggo at salain ang mga resulta ng paghahanap.
3. **Pagsusuri**: Pagsusuri sa feedback ng user upang matukoy at maitama ang mga kamalian sa nakuhang impormasyon.

### Corrective RAG sa Travel Agent

Pinahuhusay ng Corrective RAG (Retrieval-Augmented Generation) ang kakayahan ng AI na kumuha at bumuo ng impormasyon habang itinatama ang anumang kamalian. Tingnan natin kung paano magagamit ng Travel Agent ang pamamaraan ng Corrective RAG para makapagbigay ng mas tumpak at may-kaugnayang mga rekomendasyon sa paglalakbay.

Kabilang dito ang:

- **Pamamaraan sa Prompt:** Paggamit ng mga partikular na prompt para gabayan ang agent sa pagkuha ng kaugnay na impormasyon.
- **Tool:** Pagpapatupad ng mga algorithm at mekanismong nagbibigay-kakayahan sa agent na suriin ang kaugnayan ng nakuhang impormasyon at bumuo ng mga tumpak na tugon.
- **Pagsusuri:** Patuloy na pagtatasa sa pagganap ng agent at paggawa ng mga pagbabago upang mapahusay ang katumpakan at episyensiya nito.

#### Mga Hakbang sa Pagpapatupad ng Corrective RAG sa Travel Agent

1. **Paunang Pakikipag-ugnayan sa User**
   - Kinukuha ng Travel Agent ang mga paunang kagustuhan ng user, gaya ng destinasyon, mga petsa ng biyahe, badyet, at mga interes.
   - Halimbawa:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pagkuha ng Impormasyon**
   - Kumukuha ang Travel Agent ng impormasyon tungkol sa mga flight, matutuluyan, atraksyon, at restawran batay sa mga kagustuhan ng user.
   - Halimbawa:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Pagbuo ng mga Paunang Rekomendasyon**
   - Ginagamit ng Travel Agent ang nakuhang impormasyon upang bumuo ng personalisadong iskedyul ng biyahe.
   - Halimbawa:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Pagkuha ng Feedback ng User**
   - Hingin ng Travel Agent sa user ang feedback tungkol sa mga paunang rekomendasyon.
   - Halimbawa:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proseso ng Corrective RAG**
   - **Pamamaraan sa Prompt**: Bumubuo ang Travel Agent ng mga bagong query sa paghahanap batay sa feedback ng user.
     - Halimbawa:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tool**: Gumagamit ang Travel Agent ng mga algorithm upang bigyan ng ranggo at salain ang mga bagong resulta ng paghahanap, at binibigyang-diin ang kaugnayan ng mga ito batay sa feedback ng user.
     - Halimbawa:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Pagsusuri**: Patuloy na sinusuri ng Travel Agent ang kaugnayan at katumpakan ng mga rekomendasyon nito sa pamamagitan ng pagsusuri sa feedback ng user at paggawa ng mga kinakailangang pagbabago.
     - Halimbawa:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktikal na Halimbawa

Narito ang pinasimpleng halimbawa ng Python code na gumagamit ng pamamaraan ng Corrective RAG sa Travel Agent:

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

### Paunang Pagkarga ng Konteksto

Ang paunang pagkarga ng konteksto ay kinabibilangan ng pagkarga ng may-kaugnayang konteksto o impormasyon sa background sa modelo bago magproseso ng query. Nangangahulugan ito na may access ang modelo sa impormasyong ito mula pa sa simula, na makatutulong dito na makabuo ng mas may-kaalamang mga tugon nang hindi na kailangang kumuha ng karagdagang datos habang nagpoproseso.

Narito ang pinasimpleng halimbawa kung paano maaaring gawin ang paunang pagkarga ng konteksto para sa isang travel agent application sa Python:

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

#### Paliwanag

1. **Pagsisimula (`__init__` method)**: Paunang nagkakarga ang `TravelAgent` class ng diksyunaryong naglalaman ng impormasyon tungkol sa mga sikat na destinasyon gaya ng Paris, Tokyo, New York, at Sydney. Kasama sa diksyunaryong ito ang mga detalye gaya ng bansa, salapi, wika, at mga pangunahing pasyalan para sa bawat destinasyon.

2. **Pagkuha ng Impormasyon (`get_destination_info` method)**: Kapag nagtanong ang isang user tungkol sa isang partikular na destinasyon, kinukuha ng `get_destination_info` method ang may-kaugnayang impormasyon mula sa diksyunaryo ng paunang naikargang konteksto.

Sa pamamagitan ng paunang pagkarga ng konteksto, mabilis na makasasagot ang travel agent application sa mga query ng user nang hindi kinakailangang kunin ang impormasyong ito mula sa panlabas na pinagmulan nang real-time. Dahil dito, nagiging mas episyente at mas tumutugon ang application.

### Pagbuo ng Panimulang Plano na may Layunin Bago Mag-ulit

Ang pagbuo ng panimulang plano na may layunin ay nangangahulugan ng pagsisimula nang may malinaw na pakay o resultang nais makamit. Sa pamamagitan ng pagtukoy sa layuning ito sa simula pa lang, magagamit ito ng modelo bilang gabay sa buong paulit-ulit na proseso. Nakakatulong ito upang matiyak na sa bawat pag-ulit ay mas napapalapit sa pagkamit ng ninanais na resulta, kaya nagiging mas episyente at nakatuon ang proseso.

Narito ang halimbawa kung paano ka maaaring bumuo ng panimulang plano sa paglalakbay na may layunin bago mag-ulit para sa isang travel agent sa Python:

### Sitwasyon

Nais ng isang travel agent na magplano ng pasadyang bakasyon para sa isang kliyente. Layunin nitong gumawa ng itineraryo sa paglalakbay na nagpapalaki sa kasiyahan ng kliyente batay sa kanilang mga kagustuhan at badyet.

### Mga Hakbang

1. Tukuyin ang mga kagustuhan at badyet ng kliyente.
2. Bumuo ng paunang plano batay sa mga kagustuhang ito.
3. Ulitin ang proseso upang pinuhin ang plano at i-optimize ito para sa kasiyahan ng kliyente.

#### Python Code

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

#### Paliwanag ng Code

1. **Pagsisimula (`__init__` method)**: Sinisimulan ang `TravelAgent` class gamit ang listahan ng mga posibleng destinasyon, na bawat isa ay may mga katangiang gaya ng pangalan, gastos, at uri ng aktibidad.

2. **Pagbuo ng Panimulang Plano (`bootstrap_plan` method)**: Gumagawa ang method na ito ng paunang plano sa paglalakbay batay sa mga kagustuhan at badyet ng kliyente. Inuulit nito ang mga destinasyon sa listahan at idinaragdag ang mga ito sa plano kung tumutugma ang mga ito sa mga kagustuhan ng kliyente at pasok sa badyet.

3. **Pagtutugma ng mga Kagustuhan (`match_preferences` method)**: Sinusuri ng method na ito kung tumutugma ang isang destinasyon sa mga kagustuhan ng kliyente.

4. **Pag-ulit sa Plano (`iterate_plan` method)**: Pinipino ng method na ito ang paunang plano sa pamamagitan ng pagsubok na palitan ang bawat destinasyon sa plano ng mas angkop na destinasyon, nang isinasaalang-alang ang mga kagustuhan at limitasyon sa badyet ng kliyente.

5. **Pagkalkula ng Gastos (`calculate_cost` method)**: Kinakalkula ng method na ito ang kabuuang gastos ng kasalukuyang plano, kasama ang posibleng bagong destinasyon.

#### Halimbawa ng Paggamit

- **Paunang Plano**: Gumagawa ang travel agent ng paunang plano batay sa kagustuhan ng kliyente na mamasyal at sa badyet na $2000.
- **Pinong Plano**: Inuulit ng travel agent ang proseso sa plano at ini-optimize ito ayon sa mga kagustuhan at badyet ng kliyente.

Sa pamamagitan ng pagbuo ng panimulang plano na may malinaw na layunin (hal., palakihin ang kasiyahan ng kliyente) at pag-ulit upang pinuhin ito, makagagawa ang travel agent ng pasadya at na-optimize na itineraryo sa paglalakbay para sa kliyente. Tinitiyak ng paraang ito na naaayon ang plano sa paglalakbay sa mga kagustuhan at badyet ng kliyente mula pa sa simula, at napapahusay ito sa bawat pag-ulit.

### Paggamit sa LLM para sa Muling Pagraranggo at Pagmamarka

Maaaring gamitin ang Large Language Models (LLM) sa muling pagraranggo at pagmamarka sa pamamagitan ng pagsusuri sa kaugnayan at kalidad ng mga nakuhang dokumento o nabuong tugon. Ganito ang proseso:

**Pagkuha:** Kinukuha sa paunang hakbang ng pagkuha ang isang hanay ng mga posibleng dokumento o tugon batay sa query.

**Muling pagraranggo:** Sinusuri ng LLM ang mga posibleng kandidato at muling niraranggo ang mga ito batay sa kaugnayan at kalidad ng mga ito. Tinitiyak ng hakbang na ito na unang ipapakita ang pinakanauugnay at pinakamataas ang kalidad na impormasyon.

**Pagmamarka:** Nagtatalaga ang LLM ng mga marka sa bawat kandidato bilang pagsukat sa kaugnayan at kalidad ng mga ito. Nakakatulong ito sa pagpili ng pinakamahusay na tugon o dokumento para sa user.

Sa paggamit ng mga LLM para sa muling pagraranggo at pagmamarka, makapagbibigay ang system ng mas tumpak at may-kaugnayang impormasyon batay sa konteksto, na magpapahusay sa pangkalahatang karanasan ng user.

Narito ang halimbawa kung paano maaaring gumamit ang isang travel agent ng Large Language Model (LLM) upang muling magranggo at magmarka ng mga destinasyon sa paglalakbay batay sa mga kagustuhan ng user sa Python:

#### Sitwasyon - Paglalakbay Batay sa mga Kagustuhan

Nais magrekomenda ng travel agent ng pinakamagagandang destinasyon sa paglalakbay sa isang kliyente batay sa kanilang mga kagustuhan. Tutulong ang LLM na muling magranggo at magmarka sa mga destinasyon upang matiyak na maipapakita ang mga opsyong pinakanauugnay.

#### Mga Hakbang:

1. Kolektahin ang mga kagustuhan ng user.
2. Kumuha ng listahan ng mga posibleng destinasyon sa paglalakbay.
3. Gamitin ang LLM upang muling magranggo at magmarka sa mga destinasyon batay sa mga kagustuhan ng user.

Narito kung paano mo maa-update ang naunang halimbawa upang gumamit ng Azure OpenAI Services:

#### Mga Kinakailangan

1. Kailangan mong magkaroon ng Azure subscription.
2. Gumawa ng Azure OpenAI resource at kunin ang iyong API key.

#### Halimbawang Python Code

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

#### Paliwanag ng Code - Preference Booker

1. **Pagsisimula**: Sinisimulan ang `TravelAgent` class gamit ang listahan ng mga posibleng destinasyon sa paglalakbay, na bawat isa ay may mga katangiang gaya ng pangalan at paglalarawan.

2. **Pagkuha ng mga Rekomendasyon (`get_recommendations` method)**: Bumubuo ang method na ito ng prompt para sa Azure OpenAI service batay sa mga kagustuhan ng user at nagpapadala ng HTTP POST request sa Azure OpenAI API upang makakuha ng mga destinasyong muling niranggo at minarkahan.

3. **Pagbuo ng Prompt (`generate_prompt` method)**: Bumubuo ang method na ito ng prompt para sa Azure OpenAI, kasama ang mga kagustuhan ng user at ang listahan ng mga destinasyon. Ginagabayan ng prompt ang modelo upang muling magranggo at magmarka sa mga destinasyon batay sa mga ibinigay na kagustuhan.

4. **Pagtawag sa API**: Ginagamit ang `requests` library upang magpadala ng HTTP POST request sa endpoint ng Azure OpenAI API. Naglalaman ang tugon ng mga destinasyong muling niranggo at minarkahan.

5. **Halimbawa ng Paggamit**: Kinokolekta ng travel agent ang mga kagustuhan ng user (hal., interes sa pamamasyal at sari-saring kultura) at ginagamit ang Azure OpenAI service upang makakuha ng mga rekomendasyon sa mga destinasyon sa paglalakbay na muling niranggo at minarkahan.

Tiyaking palitan ang `your_azure_openai_api_key` ng aktuwal mong Azure OpenAI API key at ang `https://your-endpoint.com/...` ng aktuwal na endpoint URL ng iyong Azure OpenAI deployment.

Sa paggamit sa LLM para sa muling pagraranggo at pagmamarka, makapagbibigay ang travel agent ng mas personal at nauugnay na mga rekomendasyon sa paglalakbay sa mga kliyente, na magpapahusay sa kanilang pangkalahatang karanasan.

### RAG: Pamamaraan ng Pagbuo ng Prompt kumpara sa Tool

Maaaring maging pamamaraan ng pagbuo ng prompt at tool ang Retrieval-Augmented Generation (RAG) sa pagbuo ng mga AI agent. Makakatulong sa iyo ang pag-unawa sa pagkakaiba ng dalawa upang mas epektibong magamit ang RAG sa iyong mga proyekto.

#### RAG bilang Pamamaraan ng Pagbuo ng Prompt

**Ano ito?**

- Bilang pamamaraan ng pagbuo ng prompt, kinabibilangan ang RAG ng pagbuo ng mga partikular na query o prompt upang gabayan ang pagkuha ng may-kaugnayang impormasyon mula sa malaking koleksiyon o database. Pagkatapos, ginagamit ang impormasyong ito upang bumuo ng mga tugon o kilos.

**Paano ito gumagana:**

1. **Bumuo ng mga Prompt**: Gumawa ng maayos ang pagkakabuo ng mga prompt o query batay sa kasalukuyang gawain o input ng user.
2. **Kumuha ng Impormasyon**: Gamitin ang mga prompt upang maghanap ng may-kaugnayang datos mula sa umiiral nang knowledge base o dataset.
3. **Bumuo ng Tugon**: Pagsamahin ang nakuhang impormasyon at mga generative AI model upang makagawa ng komprehensibo at magkakaugnay na tugon.

**Halimbawa sa Travel Agent**:

- Input ng User: "Gusto kong bumisita sa mga museo sa Paris."
- Prompt: "Hanapin ang mga nangungunang museo sa Paris."
- Nakuhang Impormasyon: Mga detalye tungkol sa Louvre Museum, Musée d'Orsay, atbp.
- Nabuo na Tugon: "Narito ang ilan sa mga nangungunang museo sa Paris: Louvre Museum, Musée d'Orsay, at Centre Pompidou."

#### RAG bilang Tool

**Ano ito?**

- Bilang tool, ang RAG ay isang pinagsamang sistema na nag-o-automate sa proseso ng pagkuha at pagbuo, kaya mas madali para sa mga developer na magpatupad ng mga kumplikadong tungkulin ng AI nang hindi mano-manong bumubuo ng mga prompt para sa bawat query.

**Paano ito gumagana:**

1. **Pagsasama**: Isama ang RAG sa arkitektura ng AI agent upang awtomatiko nitong mapangasiwaan ang mga gawain sa pagkuha at pagbuo.
2. **Pag-automate**: Pinamamahalaan ng tool ang buong proseso, mula sa pagtanggap ng input ng user hanggang sa pagbuo ng huling tugon, nang hindi nangangailangan ng mga tahasang prompt para sa bawat hakbang.
3. **Episyensya**: Pinahuhusay ang kakayahan ng agent sa pamamagitan ng pagpapasimple ng proseso ng pagkuha at pagbuo, kaya nakagagawa ito ng mas mabilis at mas tumpak na mga tugon.

**Halimbawa sa Travel Agent**:

- Input ng User: "Gusto kong bumisita sa mga museo sa Paris."
- RAG Tool: Awtomatikong kumukuha ng impormasyon tungkol sa mga museo at bumubuo ng tugon.
- Nabuo na Tugon: "Narito ang ilan sa mga nangungunang museo sa Paris: Louvre Museum, Musée d'Orsay, at Centre Pompidou."

### Paghahambing

| Aspeto                 | Pamamaraan ng Pagbuo ng Prompt                            | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Mano-mano kumpara sa Awtomatiko**| Mano-manong pagbuo ng mga prompt para sa bawat query.               | Awtomatikong proseso ng pagkuha at pagbuo.       |
| **Kontrol**            | Nagbibigay ng higit na kontrol sa proseso ng pagkuha.             | Pinapasimple at ino-automate ang pagkuha at pagbuo.|
| **Kakayahang umangkop**        | Nagbibigay-daan sa mga pasadyang prompt batay sa mga partikular na pangangailangan.      | Mas episyente para sa mga malakihang implementasyon.       |
| **Pagiging kumplikado**         | Nangangailangan ng pagbuo at pagsasaayos ng mga prompt.                  | Mas madaling isama sa arkitektura ng AI agent. |

### Mga Praktikal na Halimbawa

**Halimbawa ng Pamamaraan ng Pagbuo ng Prompt:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Halimbawa ng Tool:**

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

### Pagsusuri sa Kaugnayan

Mahalagang aspeto ng kakayahan ng AI agent ang pagsusuri sa kaugnayan. Tinitiyak nito na ang impormasyong kinukuha at binubuo ng agent ay angkop, tumpak, at kapaki-pakinabang sa user. Talakayin natin kung paano susuriin ang kaugnayan sa mga AI agent, kasama ang mga praktikal na halimbawa at pamamaraan.

#### Mahahalagang Konsepto sa Pagsusuri ng Kaugnayan

1. **Pag-unawa sa Konteksto**:
   - Dapat maunawaan ng agent ang konteksto ng query ng user upang makakuha at makabuo ng may-kaugnayang impormasyon.
   - Halimbawa: Kung hihingi ang isang user ng "pinakamagagandang restaurant sa Paris," dapat isaalang-alang ng agent ang mga kagustuhan ng user, gaya ng uri ng lutuin at badyet.

2. **Katumpakan**:
   - Dapat tama ayon sa mga katotohanan at napapanahon ang impormasyong ibinibigay ng agent.
   - Halimbawa: Magrekomenda ng mga restaurant na kasalukuyang bukas at may magagandang review sa halip na mga lumang opsyon o mga sarado na.

3. **Layunin ng User**:
   - Dapat mahinuha ng agent ang layunin ng user sa likod ng query upang maibigay ang pinakanauugnay na impormasyon.
   - Halimbawa: Kung hihingi ang isang user ng "mga abot-kayang hotel," dapat unahin ng agent ang mga murang opsyon.

4. **Paulit-ulit na Siklo ng Feedback**:
   - Nakakatulong sa agent na pinuhin ang proseso ng pagsusuri sa kaugnayan nito ang patuloy na pangangalap at pagsusuri ng feedback ng user.
   - Halimbawa: Isama ang mga rating at feedback ng user tungkol sa mga naunang rekomendasyon upang mapahusay ang mga tugon sa hinaharap.

#### Mga Praktikal na Pamamaraan sa Pagsusuri ng Kaugnayan

1. **Pagmamarka sa Kaugnayan**:
   - Magtalaga ng marka ng kaugnayan sa bawat nakuhang item batay sa kung gaano ito tumutugma sa query at mga kagustuhan ng user.
   - Halimbawa:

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

2. **Pag-filter at Pagraranggo**:
   - Alisin ang mga item na walang kaugnayan at rangguhan ang natitira batay sa mga marka ng kaugnayan ng mga ito.
   - Halimbawa:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Pagproseso ng Natural na Wika (NLP)**:
   - Gumamit ng mga pamamaraan ng NLP upang maunawaan ang query ng user at kumuha ng may-kaugnayang impormasyon.
   - Halimbawa:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Pagsasama ng Feedback ng User**:
   - Kolektahin ang feedback ng user tungkol sa mga ibinigay na rekomendasyon at gamitin ito upang iakma ang mga susunod na pagsusuri sa kaugnayan.
   - Halimbawa:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Halimbawa: Pagsusuri sa Kaugnayan sa Travel Agent

Narito ang praktikal na halimbawa kung paano masusuri ng Travel Agent ang kaugnayan ng mga rekomendasyon sa paglalakbay:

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

### Paghahanap Batay sa Layunin

Ang paghahanap batay sa layunin ay kinabibilangan ng pag-unawa at pagbibigay-kahulugan sa pinagbabatayang dahilan o layunin ng query ng user upang makuha at makabuo ng pinakanauugnay at kapaki-pakinabang na impormasyon. Higit pa rito ang paraang ito sa pagtutugma lamang ng mga keyword at nakatuon ito sa pag-unawa sa aktuwal na pangangailangan at konteksto ng user.

#### Mahahalagang Konsepto sa Paghahanap Batay sa Layunin

1. **Pag-unawa sa Layunin ng User**:
   - Maaaring uriin sa tatlong pangunahing uri ang layunin ng user: paghahanap ng impormasyon, paghahanap ng tiyak na pahina, at pagsasagawa ng transaksyon.
     - **Layuning Pang-impormasyon**: Naghahanap ang user ng impormasyon tungkol sa isang paksa (hal., "Ano ang pinakamagagandang museo sa Paris?").
     - **Layuning Mag-navigate**: Nais pumunta ng user sa isang partikular na website o pahina (hal., "opisyal na website ng Louvre Museum").
     - **Layuning Magsagawa ng Transaksyon**: Nais magsagawa ng transaksyon ang user, gaya ng pag-book ng flight o pagbili (hal., "Mag-book ng flight papuntang Paris").

2. **Pag-unawa sa Konteksto**:
   - Nakakatulong ang pagsusuri sa konteksto ng query ng user upang matukoy nang wasto ang layunin nito. Kabilang dito ang pagsasaalang-alang sa mga naunang interaksiyon, kagustuhan ng user, at mga partikular na detalye ng kasalukuyang query.

3. **Pagproseso ng Natural na Wika (NLP)**:
   - Ginagamit ang mga pamamaraan ng NLP upang maunawaan at bigyang-kahulugan ang mga query na nasa natural na wika na ibinibigay ng mga user. Kabilang dito ang mga gawaing gaya ng pagkilala sa mga entity, pagsusuri ng damdamin, at pag-parse ng query.

4. **Pag-personalize**:
   - Pinahuhusay ang kaugnayan ng nakuhang impormasyon sa pamamagitan ng pag-personalize ng mga resulta ng paghahanap batay sa kasaysayan, mga kagustuhan, at feedback ng user.

#### Praktikal na Halimbawa: Paghahanap Batay sa Layunin sa Travel Agent

Gamitin natin ang Travel Agent bilang halimbawa upang makita kung paano maipapatupad ang paghahanap batay sa layunin.

1. **Pagtitipon ng mga Kagustuhan ng User**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Pag-unawa sa Layunin ng User**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Pagkamulat sa Konteksto**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Paghahanap at Pag-personalize ng mga Resulta**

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

5. **Halimbawa ng Paggamit**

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

## 4. Pagbuo ng Code bilang Tool

Gumagamit ang mga agent na bumubuo ng code ng mga AI model upang magsulat at magpatakbo ng code, lumutas ng masalimuot na problema, at mag-automate ng mga gawain.

### Mga Agent na Bumubuo ng Code

Gumagamit ang mga agent na bumubuo ng code ng mga generative AI model upang magsulat at magpatakbo ng code. Kayang lumutas ng mga agent na ito ng masalimuot na problema, mag-automate ng mga gawain, at magbigay ng mahahalagang pananaw sa pamamagitan ng pagbuo at pagpapatakbo ng code sa iba't ibang programming language.

#### Mga Praktikal na Aplikasyon

1. **Awtomatikong Pagbuo ng Code**: Bumuo ng mga snippet ng code para sa mga partikular na gawain, gaya ng pagsusuri ng datos, pag-scrape ng web, o machine learning.
2. **SQL bilang RAG**: Gumamit ng mga SQL query upang kumuha at manipulahin ang datos mula sa mga database.
3. **Paglutas ng Problema**: Lumikha at magpatakbo ng code upang lumutas ng mga partikular na problema, gaya ng pag-optimize ng mga algorithm o pagsusuri ng datos.

#### Halimbawa: Agent na Bumubuo ng Code para sa Pagsusuri ng Datos

Isipin na nagdidisenyo ka ng agent na bumubuo ng code. Ganito ito maaaring gumana:

1. **Gawain**: Suriin ang isang dataset upang matukoy ang mga trend at pattern.
2. **Mga Hakbang**:
   - I-load ang dataset sa isang tool para sa pagsusuri ng datos.
   - Bumuo ng mga SQL query upang salain at pagsama-samahin ang datos.
   - Patakbuhin ang mga query at kunin ang mga resulta.
   - Gamitin ang mga resulta upang bumuo ng mga visualization at pananaw.
3. **Mga Kinakailangang Mapagkukunan**: Access sa dataset, mga tool para sa pagsusuri ng datos, at mga kakayahan sa SQL.
4. **Karanasan**: Gamitin ang mga resulta ng nakaraang pagsusuri upang mapahusay ang katumpakan at kaugnayan ng mga susunod na pagsusuri.

### Halimbawa: Agent na Bumubuo ng Code para sa Travel Agent

Sa halimbawang ito, magdidisenyo tayo ng agent na bumubuo ng code, ang Travel Agent, upang tulungan ang mga user sa pagpaplano ng kanilang biyahe sa pamamagitan ng pagbuo at pagpapatakbo ng code. Kayang asikasuhin ng agent na ito ang mga gawaing gaya ng pagkuha ng mga opsyon sa paglalakbay, pagsala ng mga resulta, at pagbuo ng itinerary gamit ang generative AI.

#### Pangkalahatang-ideya ng Agent na Bumubuo ng Code

1. **Pagtitipon ng mga Kagustuhan ng User**: Kinokolekta ang input ng user gaya ng destinasyon, mga petsa ng biyahe, badyet, at mga interes.
2. **Pagbuo ng Code para Kumuha ng Datos**: Bumubuo ng mga snippet ng code upang kumuha ng datos tungkol sa mga flight, hotel, at atraksyon.
3. **Pagpapatakbo ng Nabuong Code**: Pinapatakbo ang nabuong code upang kumuha ng impormasyon sa real time.
4. **Pagbuo ng Itinerary**: Pinagsasama-sama ang nakuhang datos upang makabuo ng personalized na plano sa paglalakbay.
5. **Pagsasaayos Batay sa Feedback**: Tumatanggap ng feedback ng user at muling bumubuo ng code kung kinakailangan upang pinuhin ang mga resulta.

#### Sunod-sunod na Pagpapatupad

1. **Pagtitipon ng mga Kagustuhan ng User**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Pagbuo ng Code para Kumuha ng Datos**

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

3. **Pagpapatakbo ng Nabuong Code**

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

4. **Pagbuo ng Itinerary**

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

5. **Pagsasaayos Batay sa Feedback**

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

### Paggamit sa kamalayan sa kapaligiran at pangangatwiran

Talagang mapahuhusay ang proseso ng pagbuo ng query batay sa schema ng talahanayan sa pamamagitan ng paggamit sa kamalayan sa kapaligiran at pangangatwiran.

Narito ang halimbawa kung paano ito magagawa:

1. **Pag-unawa sa Schema**: Mauunawaan ng system ang schema ng talahanayan at gagamitin ang impormasyong ito upang maging batayan sa pagbuo ng query.
2. **Pagsasaayos Batay sa Feedback**: Isasaayos ng system ang mga kagustuhan ng user batay sa feedback at aalamin kung aling mga field sa schema ang kailangang i-update.
3. **Pagbuo at Pagpapatakbo ng mga Query**: Bubuo at magpapatakbo ang system ng mga query upang kumuha ng na-update na datos ng flight at hotel batay sa mga bagong kagustuhan.

Narito ang na-update na halimbawa ng Python code na nagsasama ng mga konseptong ito:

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

#### Paliwanag - Pag-book Batay sa Feedback

1. **Kamalayan sa Schema**: Tinutukoy ng diksyunaryong `schema` kung paano dapat isaayos ang mga kagustuhan batay sa feedback. Kabilang dito ang mga field gaya ng `favorites` at `avoid`, kasama ang mga katumbas na pagsasaayos.
2. **Pagsasaayos ng mga Kagustuhan (paraan na `adjust_based_on_feedback`)**: Isinasaayos ng paraang ito ang mga kagustuhan batay sa feedback ng user at sa schema.
3. **Mga Pagsasaayos Batay sa Kapaligiran (paraan na `adjust_based_on_environment`)**: Pinasasadya ng paraang ito ang mga pagsasaayos batay sa schema at feedback.
4. **Pagbuo at Pagpapatakbo ng mga Query**: Bumubuo ang system ng code upang kumuha ng na-update na datos ng flight at hotel batay sa mga isinaayos na kagustuhan at ginagaya ang pagpapatakbo ng mga query na ito.
5. **Pagbuo ng Itinerary**: Lumilikha ang system ng na-update na itinerary batay sa bagong datos ng flight, hotel, at atraksyon.

Sa pamamagitan ng paggawa sa system na may kamalayan sa kapaligiran at nangangatwiran batay sa schema, makakabuo ito ng mas tumpak at may-kaugnayang mga query, na hahantong sa mas mahuhusay na rekomendasyon sa paglalakbay at mas personalized na karanasan ng user.

### Paggamit sa SQL bilang Teknikang Retrieval-Augmented Generation (RAG)

Makapangyarihang tool ang SQL (Structured Query Language) para sa pakikipag-ugnayan sa mga database. Kapag ginamit bilang bahagi ng pamamaraang Retrieval-Augmented Generation (RAG), maaaring kumuha ang SQL ng may-kaugnayang datos mula sa mga database upang magsilbing batayan sa mga tugon o pagkilos ng mga AI agent at makatulong sa pagbuo ng mga ito. Tuklasin natin kung paano magagamit ang SQL bilang teknikang RAG sa konteksto ng Travel Agent.

#### Mahahalagang Konsepto

1. **Pakikipag-ugnayan sa Database**:
   - Ginagamit ang SQL upang mag-query ng mga database, kumuha ng may-kaugnayang impormasyon, at manipulahin ang datos.
   - Halimbawa: Pagkuha ng mga detalye ng flight, impormasyon ng hotel, at mga atraksyon mula sa database ng paglalakbay.

2. **Pagsasama sa RAG**:
   - Binubuo ang mga SQL query batay sa input at mga kagustuhan ng user.
   - Pagkatapos, ginagamit ang nakuhang datos upang bumuo ng mga personalized na rekomendasyon o pagkilos.

3. **Dinamikong Pagbuo ng Query**:
   - Bumubuo ang AI agent ng mga dinamikong SQL query batay sa konteksto at mga pangangailangan ng user.
   - Halimbawa: Pagpapasadya ng mga SQL query upang salain ang mga resulta batay sa badyet, mga petsa, at mga interes.

#### Mga Aplikasyon

- **Awtomatikong Pagbuo ng Code**: Bumuo ng mga snippet ng code para sa mga partikular na gawain.
- **SQL bilang RAG**: Gumamit ng mga SQL query upang manipulahin ang datos.
- **Paglutas ng Problema**: Lumikha at magpatakbo ng code upang lumutas ng mga problema.

**Halimbawa**:
Isang agent para sa pagsusuri ng datos:

1. **Gawain**: Suriin ang isang dataset upang matukoy ang mga trend.
2. **Mga Hakbang**:
   - I-load ang dataset.
   - Bumuo ng mga SQL query upang salain ang datos.
   - Patakbuhin ang mga query at kunin ang mga resulta.
   - Bumuo ng mga visualization at pananaw.
3. **Mga Mapagkukunan**: Access sa dataset, mga kakayahan sa SQL.
4. **Karanasan**: Gamitin ang mga nakaraang resulta upang mapahusay ang mga susunod na pagsusuri.

#### Praktikal na Halimbawa: Paggamit ng SQL sa Travel Agent

1. **Pagtitipon ng mga Kagustuhan ng User**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Pagbuo ng mga SQL Query**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Pagpapatakbo ng mga SQL Query**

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

4. **Pagbuo ng mga Rekomendasyon**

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

#### Mga Halimbawang SQL Query

1. **Query para sa Flight**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Query para sa Hotel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Query para sa Atraksyon**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Sa paggamit sa SQL bilang bahagi ng teknikang Retrieval-Augmented Generation (RAG), maaaring dinamikong kumuha at gumamit ng may-kaugnayang datos ang mga AI agent gaya ng Travel Agent upang makapagbigay ng tumpak at personalized na mga rekomendasyon.

### Halimbawa ng Metakognisyon

Kaya, upang ipakita ang isang pagpapatupad ng metakognisyon, gumawa tayo ng simpleng agent na *nagninilay sa proseso nito ng pagpapasya* habang lumulutas ng problema. Para sa halimbawang ito, bubuo tayo ng system kung saan sinusubukan ng isang agent na i-optimize ang pagpili ng hotel, ngunit sinusuri rin nito ang sarili nitong pangangatwiran at inaayos ang estratehiya nito kapag nagkakamali ito o gumagawa ng mga pasyang hindi pinakamainam.

Gagayahin natin ito gamit ang isang payak na halimbawa kung saan pumipili ang agent ng mga hotel batay sa kombinasyon ng presyo at kalidad, ngunit "magninilay" ito sa mga pasya nito at magsasaayos nang naaayon.

#### Paano nito ipinapakita ang metakognisyon:

1. **Paunang Pasya**: Pipiliin ng agent ang pinakamurang hotel nang hindi nauunawaan ang epekto nito sa kalidad.
2. **Pagninilay at Pagsusuri**: Pagkatapos ng paunang pagpili, titingnan ng agent kung "hindi maganda" ang pinili nitong hotel batay sa feedback ng user. Kung makita nitong masyadong mababa ang kalidad ng hotel, pagninilayan nito ang pangangatwiran nito.
3. **Pagsasaayos ng Estratehiya**: Isinasaayos ng agent ang estratehiya nito batay sa pagninilay nito, at lumilipat mula sa "pinakamura" tungo sa "pinakamataas_na_kalidad", kaya napapahusay ang proseso nito ng pagpapasya sa mga susunod na pag-uulit.

Narito ang isang halimbawa:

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

#### Mga Kakayahang Metakognitibo ng mga Agent

Ang mahalaga rito ay ang kakayahan ng agent na:
- Suriin ang mga nauna nitong pinili at ang proseso nito ng pagpapasya.
- Isaayos ang estratehiya nito batay sa pagninilay na iyon, ibig sabihin, isagawa ang metakognisyon.

Isa itong payak na anyo ng metakognisyon kung saan kayang isaayos ng system ang proseso nito ng pangangatwiran batay sa panloob na feedback.

### Kongklusyon

Makapangyarihang tool ang metakognisyon na maaaring lubos na magpahusay sa mga kakayahan ng mga AI agent. Sa pagsasama ng mga prosesong metakognitibo, makakagawa ka ng mga agent na mas matalino, madaling umangkop, at episyente. Gamitin ang mga karagdagang mapagkukunan upang higit pang tuklasin ang kamangha-manghang mundo ng metakognisyon sa mga AI agent.

### May Iba Pa Bang Tanong Tungkol sa Pattern ng Disenyo ng Metakognisyon?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makilala ang iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa AI Agents.

## Nakaraang Aralin

[Pattern ng Disenyo ng Multi-Agent](../08-multi-agent/README.md)

## Susunod na Aralin

[Mga AI Agent sa Produksyon](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->