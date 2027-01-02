[![Disenyo ng Multi-Agent](../../../translated_images/tl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_
# Metakognisyon sa mga Ahente ng AI

## Panimula

Ang [Python notebook](./code_samples/09-python-agent-framework.ipynb) ay tumatakbo sa isang proyekto sa Foundry gamit ang pag-sign in sa CLI. Sundin ang [pag-setup ng kurso](../00-course-setup/README.md#verify-your-setup); hindi kailangan para sa notebook ang API key na ipinapakita sa hiwalay na halimbawa sa ibaba.

Maligayang pagdating sa aralin tungkol sa metakognisyon sa mga ahente ng AI! Dinisenyo ang kabanatang ito para sa mga baguhan na interesadong malaman kung paano mapag-iisipan ng mga ahente ng AI ang sarili nilang proseso ng pag-iisip. Sa pagtatapos ng araling ito, mauunawaan mo ang mahahalagang konsepto at magkakaroon ka ng mga praktikal na halimbawang magagamit sa pagdidisenyo ng metakognisyon sa mga ahente ng AI.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

1. Maunawaan ang mga implikasyon ng mga siklo ng pangangatwiran sa mga depinisyon ng ahente.
2. Gumamit ng mga pamamaraan sa pagpaplano at pagsusuri para tulungan ang mga ahenteng kusang nagwawasto sa sarili.
3. Lumikha ng sarili mong mga ahenteng kayang magmanipula ng code upang maisagawa ang mga gawain.

## Panimula sa Metakognisyon

Tumutukoy ang metakognisyon sa mga prosesong kognitibo na mas mataas ang antas at kinabibilangan ng pag-iisip tungkol sa sarili mong pag-iisip. Para sa mga ahente ng AI, nangangahulugan ito ng kakayahang suriin at baguhin ang mga kilos batay sa kamalayan sa sarili at mga nakaraang karanasan. Mahalagang konsepto ang metakognisyon, o “pag-iisip tungkol sa pag-iisip,” sa pagbuo ng mga sistemang AI na kumikilos bilang mga ahente. Kabilang dito ang pagkakaroon ng kamalayan ng mga sistema ng AI sa sarili nilang mga panloob na proseso at kakayahang subaybayan, kontrolin, at iakma ang kanilang pag-uugali nang naaayon. Katulad ito ng ginagawa natin kapag binabasa natin ang sitwasyon o sinusuri ang isang problema. Makakatulong ang kamalayang ito sa sarili sa mga sistema ng AI upang makagawa ng mas mahuhusay na pasya, makatukoy ng mga pagkakamali, at mapahusay ang kanilang pagganap sa paglipas ng panahon—na muling nag-uugnay sa atin sa Turing test at sa debate kung sasakupin ba ng AI ang mundo.

Sa konteksto ng mga sistemang AI na kumikilos bilang mga ahente, makakatulong ang metakognisyon upang matugunan ang ilang hamon, gaya ng:
- Transparency: Pagtitiyak na maipapaliwanag ng mga sistema ng AI ang kanilang pangangatwiran at mga pasya.
- Pangangatwiran: Pagpapahusay sa kakayahan ng mga sistema ng AI na pagsama-samahin ang impormasyon at gumawa ng matitinong pasya.
- Pag-aangkop: Pagbibigay-daan sa mga sistema ng AI na umangkop sa mga bagong kapaligiran at nagbabagong kondisyon.
- Persepsyon: Pagpapahusay sa katumpakan ng mga sistema ng AI sa pagkilala at pagbibigay-kahulugan sa datos mula sa kanilang kapaligiran.

### Ano ang Metakognisyon?

Ang metakognisyon, o “pag-iisip tungkol sa pag-iisip,” ay isang prosesong kognitibo na mas mataas ang antas at kinabibilangan ng kamalayan sa sarili at pagkontrol sa sariling mga prosesong kognitibo. Sa larangan ng AI, binibigyang-kakayahan ng metakognisyon ang mga ahente na suriin at iakma ang kanilang mga estratehiya at kilos, na nagpapahusay sa kanilang kakayahang lumutas ng problema at gumawa ng pasya. Sa pag-unawa sa metakognisyon, makakagawa ka ng mga ahente ng AI na hindi lamang mas matalino kundi mas madaling umangkop at mas episyente rin. Sa tunay na metakognisyon, tahasang nangangatuwiran ang AI tungkol sa sarili nitong pangangatwiran.

Halimbawa: “Pinili ko muna ang mas murang mga flight dahil… Baka may mga direktang flight akong hindi napansin, kaya susuriin ko ulit.”
Pagsubaybay kung paano o bakit nito pinili ang isang partikular na ruta.
- Pagpuna na nagkamali ito dahil labis itong umasa sa mga kagustuhan ng user noong nakaraan, kaya binabago nito ang estratehiya sa pagpapasya at hindi lamang ang huling rekomendasyon.
- Pagtukoy sa mga padron gaya ng, “Tuwing sinasabi ng user na ‘masyadong matao,’ hindi lang dapat alisin ang ilang pasyalan kundi dapat ko ring pag-isipan kung may mali sa paraan ko ng pagpili ng ‘mga pangunahing pasyalan’ kung palagi kong inaayos ang mga ito ayon sa kasikatan.”

### Kahalagahan ng Metakognisyon sa mga Ahente ng AI

Mahalaga ang papel ng metakognisyon sa disenyo ng mga ahente ng AI sa ilang kadahilanan:

![Kahalagahan ng Metakognisyon](../../../translated_images/tl/importance-of-metacognition.b381afe9aae352f7.webp)

- Pagninilay sa Sarili: Nasusuri ng mga ahente ang sarili nilang pagganap at natutukoy ang mga bahaging dapat pagbutihin.
- Kakayahang Umangkop: Nababagago ng mga ahente ang kanilang mga estratehiya batay sa mga nakaraang karanasan at nagbabagong kapaligiran.
- Pagwawasto ng Error: Kusang natutukoy at naitatama ng mga ahente ang mga error, kaya nagiging mas tumpak ang mga resulta.
- Pamamahala ng mga Mapagkukunan: Napapahusay ng mga ahente ang paggamit ng mga mapagkukunan, gaya ng oras at lakas ng pag-compute, sa pamamagitan ng pagpaplano at pagsusuri sa kanilang mga kilos.

## Mga Bahagi ng Ahente ng AI

Bago talakayin ang mga prosesong metakognitibo, mahalagang maunawaan ang mga pangunahing bahagi ng isang ahente ng AI. Karaniwang binubuo ang isang ahente ng AI ng:

- Persona: Ang personalidad at mga katangian ng ahente na nagtatakda kung paano ito nakikipag-ugnayan sa mga user.
- Mga Tool: Ang mga kakayahan at tungkuling kayang gawin ng ahente.
- Mga Kasanayan: Ang kaalaman at kadalubhasaan ng ahente.

Nagtutulungan ang mga bahaging ito upang bumuo ng “yunit ng kadalubhasaan” na kayang magsagawa ng mga partikular na gawain.

**Halimbawa**:
Isaalang-alang ang isang ahente sa paglalakbay—serbisyo ng ahente na hindi lamang nagpaplano ng bakasyon mo kundi nagbabago rin ng ruta nito batay sa real-time na datos at mga karanasan sa paglalakbay ng mga dating customer.

### Halimbawa: Metakognisyon sa Serbisyo ng Ahente sa Paglalakbay

Isipin na nagdidisenyo ka ng serbisyong ahente sa paglalakbay na pinapagana ng AI. Tinutulungan ng ahenteng ito, “Travel Agent,” ang mga user na magplano ng kanilang bakasyon. Para maisama ang metakognisyon, kailangang suriin at iakma ng Travel Agent ang mga kilos nito batay sa kamalayan sa sarili at mga nakaraang karanasan. Ganito maaaring gumanap ng papel ang metakognisyon:

#### Kasalukuyang Gawain

Ang kasalukuyang gawain ay tulungan ang isang user na magplano ng biyahe papuntang Paris.

#### Mga Hakbang sa Pagkumpleto ng Gawain

1. **Kunin ang mga Kagustuhan ng User**: Tanungin ang user tungkol sa mga petsa ng biyahe, badyet, at mga interes nito (hal., mga museo, lutuing lokal, pamimili), at anumang partikular na pangangailangan.
2. **Kumuha ng Impormasyon**: Maghanap ng mga flight, matutuluyan, pasyalan, at restawrang tumutugma sa mga kagustuhan ng user.
3. **Bumuo ng mga Rekomendasyon**: Magbigay ng personalisadong itinerary na may mga detalye ng flight, reserbasyon sa hotel, at mga mungkahing aktibidad.
4. **Magbago Batay sa Feedback**: Humingi ng feedback sa user tungkol sa mga rekomendasyon at gawin ang mga kinakailangang pagbabago.

#### Mga Kinakailangang Mapagkukunan

- Access sa mga database ng booking ng flight at hotel.
- Impormasyon tungkol sa mga pasyalan at restawran sa Paris.
- Datos ng feedback ng user mula sa mga nakaraang pakikipag-ugnayan.

#### Karanasan at Pagninilay sa Sarili

Gumagamit ang Travel Agent ng metakognisyon upang suriin ang pagganap nito at matuto mula sa mga nakaraang karanasan. Halimbawa:

1. **Pagsusuri sa Feedback ng User**: Sinusuri ng Travel Agent ang feedback ng user upang matukoy kung aling mga rekomendasyon ang nagustuhan at alin ang hindi. Inaayon nito ang mga mungkahi sa hinaharap.
2. **Kakayahang Umangkop**: Kung nabanggit na ng user na hindi nito gusto ang mga mataong lugar, iiwasan ng Travel Agent na magrekomenda ng mga sikat na pasyalan sa mga oras na pinakamaraming tao sa hinaharap.
3. **Pagwawasto ng Error**: Kung nagkamali ang Travel Agent sa isang booking noon, gaya ng pagmumungkahi ng hotel na wala nang bakanteng kuwarto, matututo itong masusing suriin ang availability bago magbigay ng mga rekomendasyon.

#### Praktikal na Halimbawa para sa Developer

Narito ang pinasimpleng halimbawa kung ano ang maaaring maging hitsura ng code ng Travel Agent kapag isinama rito ang metakognisyon:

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

- **Pagninilay sa Sarili**: Nasusuri ng mga ahente ang kanilang pagganap at natutukoy ang mga bahaging dapat pagbutihin.
- **Kakayahang Umangkop**: Nababago ng mga ahente ang mga estratehiya batay sa feedback at nagbabagong kondisyon.
- **Pagwawasto ng Error**: Kusang natutukoy at naitatama ng mga ahente ang mga pagkakamali.
- **Pamamahala ng mga Mapagkukunan**: Napapahusay ng mga ahente ang paggamit ng mga mapagkukunan, gaya ng oras at lakas ng pag-compute.

Sa pagsasama ng metakognisyon, makapagbibigay ang Travel Agent ng mas personalisado at tumpak na mga rekomendasyon sa paglalakbay, kaya mas mapapahusay ang pangkalahatang karanasan ng user.

---

## 2. Pagpaplano sa mga Ahente

Mahalagang bahagi ng pag-uugali ng mga ahente ng AI ang pagpaplano. Kabilang dito ang pagtukoy sa mga hakbang na kailangan upang makamit ang isang layunin, habang isinasaalang-alang ang kasalukuyang kalagayan, mga mapagkukunan, at posibleng mga hadlang.

### Mga Elemento ng Pagpaplano

- **Kasalukuyang Gawain**: Malinaw na tukuyin ang gawain.
- **Mga Hakbang sa Pagkumpleto ng Gawain**: Hatiin ang gawain sa mga hakbang na kayang pangasiwaan.
- **Mga Kinakailangang Mapagkukunan**: Tukuyin ang mga kinakailangang mapagkukunan.
- **Karanasan**: Gamitin ang mga nakaraang karanasan bilang batayan sa pagpaplano.

**Halimbawa**:
Narito ang mga hakbang na kailangang gawin ng Travel Agent upang epektibong matulungan ang user na magplano ng biyahe:

### Mga Hakbang para sa Travel Agent

1. **Kunin ang mga Kagustuhan ng User**
   - Hingin sa user ang mga detalye tungkol sa mga petsa ng biyahe, badyet, interes, at anumang partikular na pangangailangan.
   - Mga Halimbawa: “Kailan mo planong bumiyahe?” “Magkano ang saklaw ng badyet mo?” “Anong mga aktibidad ang gusto mong gawin kapag nagbabakasyon?”

2. **Kumuha ng Impormasyon**
   - Maghanap ng mga angkop na opsyon sa paglalakbay batay sa mga kagustuhan ng user.
   - **Mga Flight**: Maghanap ng mga available na flight na pasok sa badyet ng user at sa mga pinili nitong petsa ng biyahe.
   - **Matutuluyan**: Maghanap ng mga hotel o paupahang matutuluyan na tumutugma sa mga kagustuhan ng user sa lokasyon, presyo, at mga pasilidad.
   - **Mga Pasyalan at Restawran**: Tukuyin ang mga sikat na pasyalan, aktibidad, at kainan na tugma sa mga interes ng user.

3. **Bumuo ng mga Rekomendasyon**
   - Pagsama-samahin ang nakuhang impormasyon sa isang personalisadong itinerary.
   - Magbigay ng mga detalye gaya ng mga opsyon sa flight, reserbasyon sa hotel, at mga mungkahing aktibidad, at tiyaking nakaayon ang mga rekomendasyon sa mga kagustuhan ng user.

4. **Ipakita ang Itinerary sa User**
   - Ibahagi sa user ang iminungkahing itinerary upang masuri niya ito.
   - Halimbawa: “Narito ang mungkahing itinerary para sa biyahe mo sa Paris. Kasama rito ang mga detalye ng flight, mga booking sa hotel, at listahan ng mga inirerekomendang aktibidad at restawran. Ipaalam mo sa akin ang palagay mo!"

5. **Kumuha ng Feedback**
   - Humingi ng feedback sa user tungkol sa iminungkahing itinerary.
   - Mga Halimbawa: “Gusto mo ba ang mga opsyon sa flight?” “Angkop ba sa mga pangangailangan mo ang hotel?” “May mga aktibidad ka bang gustong idagdag o alisin?”

6. **Magbago Batay sa Feedback**
   - Baguhin ang itinerary batay sa feedback ng user.
   - Gawin ang mga kinakailangang pagbabago sa mga rekomendasyon sa flight, matutuluyan, at aktibidad upang mas maitugma ang mga ito sa mga kagustuhan ng user.

7. **Panghuling Pagkumpirma**
   - Ipakita sa user ang binagong itinerary para sa panghuling pagkumpirma.
   - Halimbawa: “Ginawa ko na ang mga pagbabago batay sa feedback mo. Narito ang binagong itinerary. Ayos ba ang lahat para sa iyo?”

8. **I-book at Kumpirmahin ang mga Reserbasyon**
   - Kapag inaprubahan na ng user ang itinerary, ituloy ang pag-book ng mga flight, matutuluyan, at anumang aktibidad na napagplanuhan na.
   - Ipadala sa user ang mga detalye ng kumpirmasyon.

9. **Magbigay ng Patuloy na Suporta**
   - Manatiling handang tumulong sa user sa anumang pagbabago o karagdagang kahilingan bago at habang nasa biyahe siya.
   - Halimbawa: “Kung kailangan mo pa ng tulong habang nasa biyahe, huwag mag-atubiling makipag-ugnayan sa akin anumang oras!"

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

## 3. Sistemang Corrective RAG

Una, unawain muna natin ang pagkakaiba ng RAG Tool at Pre-emptive Context Load

![RAG kumpara sa Pagkarga ng Konteksto](../../../translated_images/tl/rag-vs-context.9eae588520c00921.webp)

### Pagbuo na Pinahusay ng Pagkuha ng Impormasyon (RAG)

Pinagsasama ng RAG ang sistema ng pagkuha ng impormasyon at modelong generatibo. Kapag may query, kumukuha ang sistema ng pagkuha ng impormasyon ng mga kaugnay na dokumento o datos mula sa panlabas na pinagmulan, at ginagamit ang nakuhang impormasyong ito upang dagdagan ang input ng modelong generatibo. Nakakatulong ito sa modelo na makabuo ng mga tugong mas tumpak at mas angkop sa konteksto.

Sa sistemang RAG, kumukuha ang ahente ng kaugnay na impormasyon mula sa knowledge base at ginagamit ito upang makabuo ng mga angkop na tugon o kilos.

### Pamamaraang Corrective RAG

Nakatuon ang pamamaraang Corrective RAG sa paggamit ng mga teknik ng RAG upang itama ang mga error at pahusayin ang katumpakan ng mga ahente ng AI. Kabilang dito ang:

1. **Pamamaraan sa Pagbuo ng Prompt**: Paggamit ng mga partikular na prompt upang gabayan ang ahente sa pagkuha ng kaugnay na impormasyon.
2. **Tool**: Pagpapatupad ng mga algorithm at mekanismong nagbibigay-kakayahan sa ahente na suriin ang kaugnayan ng nakuhang impormasyon at bumuo ng mga tumpak na tugon.
3. **Pagsusuri**: Patuloy na pagsusuri sa pagganap ng ahente at paggawa ng mga pagbabago upang mapahusay ang katumpakan at episyensiya nito.

#### Halimbawa: Corrective RAG sa Ahente sa Paghahanap

Isaalang-alang ang isang ahente sa paghahanap na kumukuha ng impormasyon mula sa web upang sagutin ang mga query ng user. Maaaring kabilang sa pamamaraang Corrective RAG ang:

1. **Pamamaraan sa Pagbuo ng Prompt**: Pagbuo ng mga query sa paghahanap batay sa input ng user.
2. **Tool**: Paggamit ng mga algorithm sa natural language processing at machine learning upang lagyan ng ranggo at salain ang mga resulta ng paghahanap.
3. **Pagsusuri**: Pagsusuri sa feedback ng user upang matukoy at maitama ang mga kamalian sa nakuhang impormasyon.

### Corrective RAG sa Travel Agent

Corrective RAG (Pagbuo na Pinahusay ng Pagkuha ng Impormasyon) pinahuhusay ang kakayahan ng AI na kumuha at bumuo ng impormasyon habang itinatama ang anumang kamalian. Tingnan natin kung paano magagamit ng Travel Agent ang pamamaraang Corrective RAG upang makapagbigay ng mas tumpak at may-kaugnayang mga rekomendasyon sa paglalakbay.

Kabilang dito ang:

- **Pamamaraan sa Pagbuo ng Prompt:** Paggamit ng mga partikular na prompt upang gabayan ang ahente sa pagkuha ng kaugnay na impormasyon.
- **Tool:** Pagpapatupad ng mga algorithm at mekanismong nagbibigay-kakayahan sa ahente na suriin ang kaugnayan ng nakuhang impormasyon at bumuo ng mga tumpak na tugon.
- **Pagsusuri:** Patuloy na pagsusuri sa pagganap ng ahente at paggawa ng mga pagbabago upang mapahusay ang katumpakan at episyensiya nito.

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
   - Kumukuha ang Travel Agent ng impormasyon tungkol sa mga flight, matutuluyan, pasyalan, at restawran batay sa mga kagustuhan ng user.
   - Halimbawa:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Pagbuo ng mga Paunang Rekomendasyon**
   - Ginagamit ng Travel Agent ang nakuhang impormasyon upang bumuo ng isang personalisadong itinerary.
   - Halimbawa:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Pagkuha ng Feedback ng User**
   - Humihingi ang Travel Agent ng feedback sa user tungkol sa mga paunang rekomendasyon.
   - Halimbawa:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proseso ng Corrective RAG**
   - **Pamamaraan sa Pagbuo ng Prompt**: Bumubuo ang Travel Agent ng mga bagong query sa paghahanap batay sa feedback ng user.
     - Halimbawa:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tool**: Gumagamit ang Travel Agent ng mga algorithm upang lagyan ng ranggo at salain ang mga bagong resulta ng paghahanap, at binibigyang-diin ang kaugnayan ng mga ito batay sa feedback ng user.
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

Narito ang isang pinasimpleng halimbawa ng Python code na gumagamit ng pamamaraang Corrective RAG sa Travel Agent:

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

### Paunang Pag-load ng Konteksto

Kabilang sa paunang pag-load ng konteksto ang paglalagay ng kaugnay na konteksto o impormasyon sa background sa modelo bago iproseso ang isang query. Nangangahulugan ito na may access na ang modelo sa impormasyong ito sa simula pa lang, kaya makakagawa ito ng mas may-kaalamang mga tugon nang hindi na kailangang kumuha ng karagdagang datos habang nagpoproseso.

Narito ang isang pinasimpleng halimbawa kung ano ang maaaring hitsura ng paunang pag-load ng konteksto para sa isang travel agent application sa Python:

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

1. **Pagsisimula (`__init__` na pamamaraan)**: Paunang naglo-load ang `TravelAgent` class ng diksyunaryong naglalaman ng impormasyon tungkol sa mga sikat na destinasyon gaya ng Paris, Tokyo, New York, at Sydney. Kabilang sa diksyunaryong ito ang mga detalye gaya ng bansa, currency, wika, at mga pangunahing atraksyon para sa bawat destinasyon.

2. **Pagkuha ng Impormasyon (`get_destination_info` na pamamaraan)**: Kapag nagtanong ang isang user tungkol sa isang partikular na destinasyon, kinukuha ng `get_destination_info` pamamaraan ang kaugnay na impormasyon mula sa paunang na-load na diksyunaryo ng konteksto.

Sa pamamagitan ng paunang pag-load ng konteksto, mabilis na makasasagot ang travel agent application sa mga query ng user nang hindi kinakailangang kumuha ng impormasyong ito mula sa panlabas na pinagmulan nang real-time. Dahil dito, nagiging mas episyente at mabilis tumugon ang application.

### Pagsisimula ng Plano sa Pamamagitan ng Layunin Bago ang Paulit-ulit na Pagpapahusay

Ang pagsisimula ng plano sa pamamagitan ng layunin ay nangangahulugang magsimula nang may malinaw na layunin o inaasahang resulta. Kapag itinakda ang layuning ito sa simula pa lang, magagamit ito ng modelo bilang gabay sa buong paulit-ulit na proseso. Nakakatulong ito para matiyak na bawat pag-ulit ay papalapit sa ninanais na resulta, kaya nagiging mas episyente at nakatuon ang proseso.

Narito ang isang halimbawa kung paano magsisimula ng plano sa paglalakbay na may layunin bago ito paulit-ulit na pahusayin para sa isang travel agent sa Python:

### Sitwasyon

Nais magplano ng isang travel agent ng bakasyong nakaayon sa isang kliyente. Layunin nitong gumawa ng itinerary sa paglalakbay na magpapalaki sa kasiyahan ng kliyente batay sa mga kagustuhan at badyet nito.

### Mga Hakbang

1. Tukuyin ang mga kagustuhan at badyet ng kliyente.
2. Simulan ang paunang plano batay sa mga kagustuhang ito.
3. Paulit-ulit na pahusayin ang plano upang ma-optimize ito para sa kasiyahan ng kliyente.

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

#### Paliwanag sa Code

1. **Pagsisimula (`__init__` na pamamaraan)**: Ang `TravelAgent` class ay sinisimulan gamit ang listahan ng mga posibleng destinasyon, na bawat isa ay may mga katangiang gaya ng pangalan, gastos, at uri ng aktibidad.

2. **Pagsisimula ng Plano (`bootstrap_plan` na pamamaraan)**: Gumagawa ang pamamaraang ito ng paunang plano sa paglalakbay batay sa mga kagustuhan at badyet ng kliyente. Binabaybay nito ang listahan ng mga destinasyon at idinaragdag ang mga ito sa plano kung tugma ang mga ito sa mga kagustuhan ng kliyente at pasok sa badyet.

3. **Pagtutugma sa mga Kagustuhan (`match_preferences` na pamamaraan)**: Sinusuri ng pamamaraang ito kung tugma ang isang destinasyon sa mga kagustuhan ng kliyente.

4. **Paulit-ulit na Pagpapahusay sa Plano (`iterate_plan` na pamamaraan)**: Pinahuhusay ng pamamaraang ito ang paunang plano sa pamamagitan ng pagsubok na palitan ang bawat destinasyon sa plano ng mas angkop na kapalit, habang isinasaalang-alang ang mga kagustuhan ng kliyente at mga limitasyon sa badyet.

5. **Pagkalkula ng Gastos (`calculate_cost` na pamamaraan)**: Kinakalkula ng pamamaraang ito ang kabuuang gastos ng kasalukuyang plano, kabilang ang posibleng bagong destinasyon.

#### Halimbawa ng Paggamit

- **Paunang Plano**: Gumagawa ang travel agent ng paunang plano batay sa kagustuhan ng kliyente na mamasyal at sa badyet na $2000.
- **Pinahusay na Plano**: Paulit-ulit na pinahuhusay ng travel agent ang plano upang ma-optimize ito para sa mga kagustuhan at badyet ng kliyente.

Sa pagsisimula ng plano sa pamamagitan ng malinaw na layunin (hal., palakihin ang kasiyahan ng kliyente) at paulit-ulit na pagpapahusay dito, makagagawa ang travel agent ng planong paglalakbay na nakaayon sa kliyente at na-optimize. Tinitiyak ng paraang ito na tumutugma sa mga kagustuhan at badyet ng kliyente ang plano sa paglalakbay mula pa sa simula at lalo pa itong napahuhusay sa bawat pag-ulit.

### Paggamit sa LLM para sa Muling Pagraranggo at Pagmamarka

Maaaring gamitin ang mga Large Language Model (LLM) para sa muling pagraranggo at pagmamarka sa pamamagitan ng pagsusuri sa kaugnayan at kalidad ng mga nakuhang dokumento o nabuong tugon. Ganito ito gumagana:

**Pagkuha:** Kinukuha sa paunang hakbang ng pagkuha ang isang pangkat ng mga kandidato para sa dokumento o tugon batay sa query.

**Muling Pagraranggo:** Sinusuri ng LLM ang mga kandidatong ito at muling niraranggo ang mga ito batay sa kaugnayan at kalidad. Tinitiyak ng hakbang na ito na unang maipapakita ang pinakakaugnay at pinakamataas ang kalidad na impormasyon.

**Pagmamarka:** Binibigyan ng LLM ng marka ang bawat kandidato upang ipakita ang kaugnayan at kalidad nito. Nakakatulong ito sa pagpili ng pinakamainam na tugon o dokumento para sa user.

Sa paggamit ng mga LLM para sa muling pagraranggo at pagmamarka, makapagbibigay ang system ng mas tumpak at mas angkop sa konteksto na impormasyon, kaya napapabuti ang pangkalahatang karanasan ng user.

Narito ang isang halimbawa kung paano maaaring gumamit ang isang travel agent ng Large Language Model (LLM) upang muling iranggo at markahan ang mga destinasyon sa paglalakbay batay sa mga kagustuhan ng user sa Python:

#### Sitwasyon - Paglalakbay Batay sa mga Kagustuhan

Nais magrekomenda ng isang travel agent ng pinakamahuhusay na destinasyon sa paglalakbay sa isang kliyente batay sa mga kagustuhan nito. Tutulong ang LLM na muling iranggo at markahan ang mga destinasyon upang matiyak na maipapakita ang mga opsyong pinakanaaangkop.

#### Mga Hakbang:

1. Kunin ang mga kagustuhan ng user.
2. Kumuha ng listahan ng mga posibleng destinasyon sa paglalakbay.
3. Gamitin ang LLM upang muling iranggo at markahan ang mga destinasyon batay sa mga kagustuhan ng user.

Narito kung paano mo maa-update ang nakaraang halimbawa upang magamit ang Azure OpenAI Services:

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

#### Paliwanag sa Code - Preference Booker

1. **Pagsisimula**: Ang `TravelAgent` class ay sinisimulan gamit ang listahan ng mga posibleng destinasyon sa paglalakbay, na bawat isa ay may mga katangiang gaya ng pangalan at paglalarawan.

2. **Pagkuha ng mga Rekomendasyon (`get_recommendations` na pamamaraan)**: Bumubuo ang pamamaraang ito ng prompt para sa Azure OpenAI service batay sa mga kagustuhan ng user at nagpapadala ng HTTP POST request sa Azure OpenAI API upang makakuha ng mga muling niranggo at minarkahang destinasyon.

3. **Pagbuo ng Prompt (`generate_prompt` na pamamaraan)**: Binubuo ng pamamaraang ito ang prompt para sa Azure OpenAI, kasama ang mga kagustuhan ng user at ang listahan ng mga destinasyon. Ginagabayan ng prompt ang modelo na muling iranggo at markahan ang mga destinasyon batay sa ibinigay na mga kagustuhan.

4. **Pagtawag sa API**: Ginagamit ang `requests` library upang magpadala ng HTTP POST request sa endpoint ng Azure OpenAI API. Naglalaman ang tugon ng mga muling niranggo at minarkahang destinasyon.

5. **Halimbawa ng Paggamit**: Kinukuha ng travel agent ang mga kagustuhan ng user (hal., interes sa pamamasyal at sari-saring kultura) at ginagamit ang Azure OpenAI service upang makakuha ng mga muling niranggo at minarkahang rekomendasyon para sa mga destinasyon sa paglalakbay.

Tiyaking papalitan ang `your_azure_openai_api_key` ng aktuwal mong Azure OpenAI API key at ang `https://your-endpoint.com/...` ng aktuwal na endpoint URL ng iyong Azure OpenAI deployment.

Sa paggamit ng LLM para sa muling pagraranggo at pagmamarka, makapagbibigay ang travel agent ng mas personal at mas angkop na mga rekomendasyon sa paglalakbay para sa mga kliyente, kaya napapaganda ang kanilang pangkalahatang karanasan.

### RAG: Pamamaraan ng Pag-prompt kumpara sa Tool

Ang Retrieval-Augmented Generation (RAG) ay maaaring maging kapwa pamamaraan ng pag-prompt at tool sa pagbuo ng mga AI agent. Makakatulong ang pag-unawa sa pagkakaiba ng dalawa upang mas epektibo mong magamit ang RAG sa iyong mga proyekto.

#### RAG bilang Pamamaraan ng Pag-prompt

**Ano ito?**

- Bilang pamamaraan ng pag-prompt, kabilang sa RAG ang pagbuo ng mga partikular na query o prompt upang gabayan ang pagkuha ng kaugnay na impormasyon mula sa malaking koleksiyon o database. Pagkatapos, ginagamit ang impormasyong ito upang bumuo ng mga tugon o pagkilos.

**Paano ito gumagana:**

1. **Bumuo ng mga Prompt**: Gumawa ng maayos ang pagkakabuo ng mga prompt o query batay sa kasalukuyang gawain o input ng user.
2. **Kumuha ng Impormasyon**: Gamitin ang mga prompt upang maghanap ng kaugnay na datos mula sa umiiral nang knowledge base o dataset.
3. **Bumuo ng Tugon**: Pagsamahin ang nakuhang impormasyon at mga generative AI model upang makagawa ng komprehensibo at magkakaugnay na tugon.

**Halimbawa sa Travel Agent**:

- Input ng user: "Gusto kong bumisita sa mga museo sa Paris."
- Prompt: "Maghanap ng mga pangunahing museo sa Paris."
- Nakuhang impormasyon: Mga detalye tungkol sa Louvre Museum, Musée d'Orsay, at iba pa.
- Nabuong tugon: "Narito ang ilan sa mga pangunahing museo sa Paris: Louvre Museum, Musée d'Orsay, at Centre Pompidou."

#### RAG bilang Tool

**Ano ito?**

- Bilang tool, ang RAG ay isang pinagsamang system na nag-aautomatiko sa proseso ng pagkuha at pagbuo, kaya mas madali para sa mga developer na magpatupad ng masalimuot na mga kakayahan ng AI nang hindi manu-manong bumubuo ng mga prompt para sa bawat query.

**Paano ito gumagana:**

1. **Pagsasama**: Isama ang RAG sa arkitektura ng AI agent upang awtomatiko nitong mapangasiwaan ang mga gawain sa pagkuha at pagbuo.
2. **Awtomasyon**: Pinamamahalaan ng tool ang buong proseso, mula sa pagtanggap ng input ng user hanggang sa pagbuo ng huling tugon, nang hindi nangangailangan ng tahasang mga prompt sa bawat hakbang.
3. **Episyensiya**: Pinahuhusay nito ang pagganap ng agent sa pamamagitan ng pagpapasimple sa proseso ng pagkuha at pagbuo, kaya mas mabilis at mas tumpak ang mga tugon.

**Halimbawa sa Travel Agent**:

- Input ng user: "Gusto kong bumisita sa mga museo sa Paris."
- RAG Tool: Awtomatikong kumukuha ng impormasyon tungkol sa mga museo at bumubuo ng tugon.
- Nabuong tugon: "Narito ang ilan sa mga pangunahing museo sa Paris: Louvre Museum, Musée d'Orsay, at Centre Pompidou."

### Paghahambing

| Aspeto                 | Pamamaraan ng Pag-prompt                                        | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuwal kumpara sa Awtomatiko**| Manu-manong pagbubuo ng mga prompt para sa bawat query.               | Awtomatikong proseso ng pagkuha at pagbuo.       |
| **Kontrol**            | Nagbibigay ng higit na kontrol sa proseso ng pagkuha.             | Pinapasimple at inaautomatiko ang pagkuha at pagbuo.|
| **Kakayahang Umangkop**        | Nagbibigay-daan sa mga pinasadyang prompt batay sa mga partikular na pangangailangan.      | Mas episyente para sa malawakang pagpapatupad.       |
| **Pagiging Masalimuot**         | Nangangailangan ng pagbubuo at pagsasaayos ng mga prompt.                  | Mas madaling isama sa arkitektura ng AI agent. |

### Mga Praktikal na Halimbawa

**Halimbawa ng Pamamaraan ng Pag-prompt:**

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

Mahalagang aspeto ng pagganap ng AI agent ang pagsusuri sa kaugnayan. Tinitiyak nitong ang impormasyong kinukuha at binubuo ng agent ay angkop, tumpak, at kapaki-pakinabang sa user. Talakayin natin kung paano susuriin ang kaugnayan sa mga AI agent, kasama ang mga praktikal na halimbawa at pamamaraan.

#### Mahahalagang Konsepto sa Pagsusuri ng Kaugnayan

1. **Pag-unawa sa Konteksto**:
   - Dapat maunawaan ng agent ang konteksto ng query ng user upang makakuha at makabuo ng kaugnay na impormasyon.
   - Halimbawa: Kung humingi ang user ng "pinakamahuhusay na restaurant sa Paris," dapat isaalang-alang ng agent ang mga kagustuhan ng user, gaya ng uri ng lutuin at badyet.

2. **Katumpakan**:
   - Dapat makatotohanan at napapanahon ang impormasyong ibinibigay ng agent.
   - Halimbawa: Magrekomenda ng mga restaurant na kasalukuyang bukas at may magagandang review sa halip na mga lipas na o sarado na.

3. **Layunin ng User**:
   - Dapat mahinuha ng agent ang layunin ng user sa likod ng query upang maibigay ang pinakanaaangkop na impormasyon.
   - Halimbawa: Kung humingi ang user ng "mga hotel na pasok sa badyet," dapat unahin ng agent ang mga abot-kayang opsyon.

4. **Siklo ng Feedback**:
   - Nakakatulong ang patuloy na pagkolekta at pagsusuri ng feedback ng user upang mapahusay ng agent ang proseso nito sa pagsusuri ng kaugnayan.
   - Halimbawa: Isama ang mga rating at feedback ng user tungkol sa mga nakaraang rekomendasyon upang mapabuti ang mga susunod na tugon.

#### Mga Praktikal na Pamamaraan sa Pagsusuri ng Kaugnayan

1. **Pagmamarka ng Kaugnayan**:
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
   - Alisin ang mga item na walang kaugnayan at iranggo ang natitira batay sa mga marka ng kaugnayan ng mga ito.
   - Halimbawa:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Pagproseso ng Natural na Wika (NLP)**:
   - Gumamit ng mga pamamaraan ng NLP upang maunawaan ang query ng user at kumuha ng kaugnay na impormasyon.
   - Halimbawa:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Pagsasama ng Feedback ng User**:
   - Kolektahin ang feedback ng user tungkol sa mga ibinigay na rekomendasyon at gamitin ito upang isaayos ang mga susunod na pagsusuri ng kaugnayan.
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

#### Halimbawa: Pagsusuri ng Kaugnayan sa Travel Agent

Narito ang isang praktikal na halimbawa kung paano masusuri ng Travel Agent ang kaugnayan ng mga rekomendasyon sa paglalakbay:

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

Kabilang sa paghahanap batay sa layunin ang pag-unawa at pagbibigay-kahulugan sa pinagbabatayang layunin o adhikain ng query ng user upang makuha at mabuo ang pinakanaaangkop at kapaki-pakinabang na impormasyon. Higit pa ito sa simpleng pagtutugma ng mga keyword at nakatuon ito sa pag-unawa sa tunay na pangangailangan at konteksto ng user.

#### Mahahalagang Konsepto sa Paghahanap Batay sa Layunin

1. **Pag-unawa sa Layunin ng User**:
   - Maaaring uriin ang layunin ng user sa tatlong pangunahing uri: paghahanap ng impormasyon, paghahanap ng lokasyon, at transaksiyon.
     - **Layuning Pang-impormasyon**: Naghahanap ang user ng impormasyon tungkol sa isang paksa (hal., "Ano ang pinakamahuhusay na museo sa Paris?").
     - **Layuning Panghanap-lokasyon**: Nais pumunta ng user sa isang partikular na website o pahina (hal., "opisyal na website ng Louvre Museum").
     - **Layuning Pangtransaksiyon**: Nais magsagawa ng transaksiyon ang user, gaya ng pag-book ng flight o pagbili (hal., "Mag-book ng flight papuntang Paris").

2. **Pag-unawa sa Konteksto**:
   - Nakakatulong ang pagsusuri sa konteksto ng query ng user upang matukoy nang tumpak ang layunin nito. Kabilang dito ang pagsasaalang-alang sa mga naunang pakikipag-ugnayan, kagustuhan ng user, at mga partikular na detalye ng kasalukuyang query.

3. **Pagproseso ng Natural na Wika (NLP)**:
   - Ginagamit ang mga pamamaraan ng NLP upang maunawaan at bigyang-kahulugan ang mga query na nasa natural na wika na ibinibigay ng mga user. Kabilang dito ang mga gawaing gaya ng pagkilala sa mga entity, pagsusuri ng damdamin, at pag-parse ng query.

4. **Pag-personalize**:
   - Pinahuhusay ng pag-personalize sa mga resulta ng paghahanap batay sa kasaysayan, mga kagustuhan, at feedback ng user ang kaugnayan ng nakuhang impormasyon.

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

## 4. Pagbuo ng Code bilang Kasangkapan

Gumagamit ang mga ahenteng bumubuo ng code ng mga AI model upang magsulat at magpatakbo ng code, lumutas ng mga komplikadong problema, at mag-automate ng mga gawain.

### Mga Ahenteng Bumubuo ng Code

Gumagamit ang mga ahenteng bumubuo ng code ng mga generative AI model upang magsulat at magpatakbo ng code. Kayang lutasin ng mga ahenteng ito ang mga komplikadong problema, mag-automate ng mga gawain, at magbigay ng mahahalagang kabatiran sa pamamagitan ng pagbuo at pagpapatakbo ng code sa iba't ibang programming language.

#### Mga Praktikal na Aplikasyon

1. **Awtomatikong Pagbuo ng Code**: Bumuo ng mga snippet ng code para sa mga partikular na gawain, gaya ng pagsusuri ng data, web scraping, o machine learning.
2. **SQL bilang RAG**: Gumamit ng mga SQL query upang kumuha at magmanipula ng data mula sa mga database.
3. **Paglutas ng Problema**: Lumikha at magpatakbo ng code upang lutasin ang mga partikular na problema, gaya ng pag-optimize ng mga algorithm o pagsusuri ng data.

#### Halimbawa: Ahenteng Bumubuo ng Code para sa Pagsusuri ng Data

Isipin na nagdidisenyo ka ng ahenteng bumubuo ng code. Ganito ito maaaring gumana:

1. **Gawain**: Suriin ang isang dataset upang matukoy ang mga trend at pattern.
2. **Mga Hakbang**:
   - I-load ang dataset sa isang tool sa pagsusuri ng data.
   - Bumuo ng mga SQL query upang salain at pagsama-samahin ang data.
   - Patakbuhin ang mga query at kunin ang mga resulta.
   - Gamitin ang mga resulta upang bumuo ng mga visualization at kabatiran.
3. **Mga Kinakailangang Resource**: Access sa dataset, mga tool sa pagsusuri ng data, at mga kakayahan sa SQL.
4. **Karanasan**: Gamitin ang mga resulta ng nakaraang pagsusuri upang mapahusay ang katumpakan at kaugnayan ng mga susunod na pagsusuri.

### Halimbawa: Ahenteng Bumubuo ng Code para sa Paglalakbay

Sa halimbawang ito, magdidisenyo tayo ng ahenteng bumubuo ng code, ang Travel Agent, upang tulungan ang mga user na magplano ng kanilang biyahe sa pamamagitan ng pagbuo at pagpapatakbo ng code. Kayang asikasuhin ng ahenteng ito ang mga gawaing gaya ng pagkuha ng mga opsyon sa paglalakbay, pagsala sa mga resulta, at pagbuo ng itinerary gamit ang generative AI.

#### Pangkalahatang-ideya ng Ahenteng Bumubuo ng Code

1. **Pagtitipon ng mga Kagustuhan ng User**: Kinokolekta nito ang input ng user, gaya ng destinasyon, mga petsa ng biyahe, badyet, at mga interes.
2. **Pagbuo ng Code para Kumuha ng Data**: Bumubuo ito ng mga snippet ng code upang kumuha ng data tungkol sa mga flight, hotel, at atraksyon.
3. **Pagpapatakbo ng Nabuong Code**: Pinapatakbo nito ang nabuong code upang kumuha ng impormasyong napapanahon.
4. **Pagbuo ng Itinerary**: Pinagsasama nito ang nakuhang data bilang isang planong pangbiyahe na iniangkop sa user.
5. **Pagsasaayos Batay sa Feedback**: Tumatanggap ito ng feedback ng user at muling bumubuo ng code kung kinakailangan upang paghusayin ang mga resulta.

#### Pagpapatupad nang Sunod-sunod na Hakbang

1. **Pagtitipon ng mga Kagustuhan ng User**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Pagbuo ng Code para Kumuha ng Data**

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

### Paggamit sa Kamalayan sa Kapaligiran at Pangangatwiran

Talagang mapapahusay ang proseso ng pagbuo ng query batay sa schema ng talahanayan sa pamamagitan ng paggamit sa kamalayan sa kapaligiran at pangangatwiran.

Narito ang isang halimbawa kung paano ito maisasagawa:

1. **Pag-unawa sa Schema**: Uunawain ng system ang schema ng talahanayan at gagamitin ang impormasyong ito bilang batayan sa pagbuo ng query.
2. **Pagsasaayos Batay sa Feedback**: Isasaayos ng system ang mga kagustuhan ng user batay sa feedback at aalamin kung aling mga field sa schema ang kailangang i-update.
3. **Pagbuo at Pagpapatakbo ng mga Query**: Bubuo at magpapatakbo ang system ng mga query upang kumuha ng na-update na data tungkol sa mga flight at hotel batay sa mga bagong kagustuhan.

Narito ang isang na-update na halimbawa ng Python code na gumagamit sa mga konseptong ito:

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

#### Paliwanag - Pagbu-book Batay sa Feedback

1. **Kamalayan sa Schema**: Ang `schema` diksyunaryo ang tumutukoy kung paano dapat isaayos ang mga kagustuhan batay sa feedback. Kabilang dito ang mga field gaya ng `favorites` at `avoid`, kasama ang mga katumbas na pagsasaayos.
2. **Pagsasaayos ng mga Kagustuhan (`adjust_based_on_feedback` pamamaraan)**: Isinasaayos ng pamamaraang ito ang mga kagustuhan batay sa feedback ng user at sa schema.
3. **Mga Pagsasaayos Batay sa Kapaligiran (`adjust_based_on_environment` pamamaraan)**: Ibinabagay ng pamamaraang ito ang mga pagsasaayos batay sa schema at feedback.
4. **Pagbuo at Pagpapatakbo ng mga Query**: Bumubuo ang system ng code upang kumuha ng na-update na data tungkol sa mga flight at hotel batay sa mga isinaayos na kagustuhan, at ginagaya nito ang pagpapatakbo ng mga query na ito.
5. **Pagbuo ng Itinerary**: Gumagawa ang system ng na-update na itinerary batay sa bagong data tungkol sa mga flight, hotel, at atraksyon.

Sa pamamagitan ng pag-angkop ng system sa kapaligiran at pangangatwiran batay sa schema, makabubuo ito ng mga query na mas tumpak at mas may kaugnayan, na magreresulta sa mas mahuhusay na rekomendasyon sa paglalakbay at mas personalisadong karanasan ng user.

### Paggamit sa SQL bilang Retrieval-Augmented Generation (RAG) na Teknik

Ang SQL (Structured Query Language) ay isang mahusay na kasangkapan para makipag-ugnayan sa mga database. Kapag ginamit bilang bahagi ng isang Retrieval-Augmented Generation (RAG) na paraan, nakakakuha ang SQL ng may-kaugnayang data mula sa mga database upang maging batayan ng mga tugon o pagkilos ng mga AI agent at makatulong sa pagbuo ng mga ito. Suriin natin kung paano magagamit ang SQL bilang teknik na RAG sa konteksto ng Travel Agent.

#### Mahahalagang Konsepto

1. **Pakikipag-ugnayan sa Database**:
   - Ginagamit ang SQL upang mag-query ng mga database, kumuha ng may-kaugnayang impormasyon, at magmanipula ng data.
   - Halimbawa: Pagkuha ng mga detalye ng flight, impormasyon tungkol sa hotel, at mga atraksyon mula sa database ng paglalakbay.

2. **Pagsasama sa RAG**:
   - Binubuo ang mga SQL query batay sa input at mga kagustuhan ng user.
   - Pagkatapos, ginagamit ang nakuhang data upang bumuo ng mga personalisadong rekomendasyon o pagkilos.

3. **Dinamikong Pagbuo ng Query**:
   - Bumubuo ang AI agent ng mga dinamikong SQL query batay sa konteksto at mga pangangailangan ng user.
   - Halimbawa: Pag-aangkop ng mga SQL query upang salain ang mga resulta batay sa badyet, mga petsa, at mga interes.

#### Mga Aplikasyon

- **Awtomatikong Pagbuo ng Code**: Bumuo ng mga snippet ng code para sa mga partikular na gawain.
- **SQL bilang RAG**: Gumamit ng mga SQL query upang magmanipula ng data.
- **Paglutas ng Problema**: Lumikha at magpatakbo ng code upang lumutas ng mga problema.

**Halimbawa**:
Isang ahente sa pagsusuri ng data:

1. **Gawain**: Suriin ang isang dataset upang makita ang mga trend.
2. **Mga Hakbang**:
   - I-load ang dataset.
   - Bumuo ng mga SQL query upang salain ang data.
   - Patakbuhin ang mga query at kunin ang mga resulta.
   - Bumuo ng mga visualization at kabatiran.
3. **Mga Resource**: Access sa dataset, mga kakayahan sa SQL.
4. **Karanasan**: Gamitin ang mga nakaraang resulta upang paghusayin ang mga susunod na pagsusuri.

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

#### Mga Halimbawa ng SQL Query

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

Sa paggamit ng SQL bilang bahagi ng Retrieval-Augmented Generation (RAG) na teknik, dinamiko nang makakakuha at makakagamit ang mga AI agent gaya ng Travel Agent ng may-kaugnayang data upang magbigay ng tumpak at personalisadong mga rekomendasyon.

### Halimbawa ng Metacognition

Kaya upang maipakita ang pagpapatupad ng metacognition, lumikha tayo ng isang simpleng ahente na *nagninilay sa proseso nito sa pagpapasya* habang nilulutas ang isang problema. Para sa halimbawang ito, bubuo tayo ng sistemang sumusubok na piliin ang pinakamainam na hotel, ngunit sinusuri rin nito ang sarili nitong pangangatwiran at inaayos ang estratehiya kapag nagkakamali ito o nakakagawa ng mga hindi pinakamainam na pagpili.

Gagayahin natin ito gamit ang isang payak na halimbawa kung saan pumipili ang ahente ng mga hotel batay sa pinagsamang presyo at kalidad, ngunit "nagninilay" ito sa mga desisyon nito at nagsasaayos nang naaayon.

#### Kung paano ito nagpapakita ng metacognition:

1. **Paunang Desisyon**: Pipiliin ng ahente ang pinakamurang hotel nang hindi isinasaalang-alang ang epekto ng kalidad.
2. **Pagninilay at Pagsusuri**: Pagkatapos ng paunang pagpili, susuriin ng ahente kung "hindi maganda" ang napiling hotel gamit ang feedback ng user. Kung matuklasan nitong masyadong mababa ang kalidad ng hotel, pagninilayan nito ang pangangatwiran nito.
3. **Pagsasaayos ng Estratehiya**: Isinasaayos ng ahente ang estratehiya nito batay sa pagninilay nito at lumilipat mula sa "pinakamura" tungo sa "highest_quality", kaya napapahusay nito ang proseso ng pagpapasya sa mga susunod na pag-uulit.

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

#### Mga Kakayahan ng mga Ahente sa Metacognition

Ang mahalaga rito ay ang kakayahan ng ahente na:
- Suriin ang mga nauna nitong pagpili at proseso ng pagpapasya.
- Isaayos ang estratehiya nito batay sa pagninilay na iyon, ibig sabihin, isagawa ang metacognition.

Isa itong payak na anyo ng metacognition kung saan kayang isaayos ng system ang proseso ng pangangatwiran nito batay sa panloob na feedback.

### Konklusyon

Makapangyarihang kasangkapan ang metacognition na lubhang makapagpapahusay sa mga kakayahan ng mga AI agent. Sa pagsasama ng mga prosesong metacognitive, makakadisenyo ka ng mga ahenteng mas matalino, madaling umangkop, at episyente. Gamitin ang mga karagdagang mapagkukunan upang higit pang tuklasin ang kamangha-manghang mundo ng metacognition sa mga AI agent.

### May Iba Ka Pa Bang Tanong Tungkol sa Metacognition Design Pattern?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agents.

## Nakaraang Aralin

[Pattern ng Disenyo ng Multi-Agent](../08-multi-agent/README.md)

## Susunod na Aralin

[Mga AI Agent sa Produksyon](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->