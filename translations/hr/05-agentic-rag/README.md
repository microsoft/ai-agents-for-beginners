[![Agentic RAG](../../../translated_images/hr/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknite sliku iznad da biste pogledali videozapis ove lekcije)_

# Agentic RAG

Ova lekcija pruža sveobuhvatan pregled sustava Agentic RAG (Agentic RAG), novog pristupa umjetnoj inteligenciji u kojem veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora. Za razliku od statičnih obrazaca dohvaćanja pa čitanja, Agentic RAG uključuje iterativne pozive LLM-u, isprepletene s pozivima alata ili funkcija i strukturiranim izlazima. Sustav procjenjuje rezultate, poboljšava upite, po potrebi poziva dodatne alate i nastavlja taj ciklus dok ne postigne zadovoljavajuće rješenje.

## Uvod

Za [Pythonovu bilježnicu](./code_samples/05-python-agent-framework.ipynb), dovršite [postavljanje bilježnice Foundry](../00-course-setup/README.md#verify-your-setup). Baza znanja pohranjena je u memoriji: nisu potrebni servis Azure AI Search, indeks ni ključ.

U ovoj ćete lekciji obraditi

- **Razumijevanje sustava Agentic RAG:**  Upoznajte novi pristup umjetnoj inteligenciji u kojem veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora podataka.
- **Razumijevanje iterativnog pristupa tvorca i provjeravatelja:** Shvatite iterativni niz poziva LLM-u, isprepletenih s pozivima alata ili funkcija i strukturiranim izlazima, osmišljen kako bi poboljšao točnost i obradio neispravne upite.
- **Istraživanje praktičnih primjena:** Prepoznajte situacije u kojima Agentic RAG dolazi do izražaja, kao što su okruženja u kojima je točnost na prvom mjestu, složene interakcije s bazama podataka i dugotrajni tijekovi rada.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako/razumjeti:

- **Razumijevanje sustava Agentic RAG:** Upoznajte novi pristup umjetnoj inteligenciji u kojem veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora podataka.
- **Iterativni pristup tvorca i provjeravatelja:** Shvatite koncept iterativnog niza poziva LLM-u, isprepletenih s pozivima alata ili funkcija i strukturiranim izlazima, osmišljenog za poboljšanje točnosti i obradu neispravnih upita.
- **Preuzimanje upravljanja procesom zaključivanja:** Shvatite sposobnost sustava da upravlja vlastitim procesom zaključivanja i donosi odluke o pristupu problemima bez oslanjanja na unaprijed definirane putove.
- **Tijek rada:** Shvatite kako agentski model samostalno odlučuje dohvatiti izvješća o tržišnim trendovima, utvrditi podatke o konkurenciji, povezati interne prodajne pokazatelje, sintetizirati nalaze i procijeniti strategiju.
- **Iterativne petlje, integracija alata i memorija:** Saznajte kako se sustav oslanja na obrazac interakcije u petlji, pri čemu održava stanje i memoriju kroz više koraka kako bi izbjegao ponavljanje i donosio informirane odluke.
- **Obrada načina otkaza i samoispravljanje:** Istražite robusne mehanizme samoispravljanja sustava, uključujući iteraciju i ponovno postavljanje upita, upotrebu dijagnostičkih alata i oslanjanje na ljudski nadzor kao pričuvnu mjeru.
- **Granice autonomije:** Shvatite ograničenja sustava Agentic RAG, s naglaskom na autonomiju ograničenu na određenu domenu, ovisnost o infrastrukturi i poštovanje zaštitnih ograničenja.
- **Praktični slučajevi upotrebe i vrijednost:** Prepoznajte situacije u kojima Agentic RAG dolazi do izražaja, kao što su okruženja u kojima je točnost na prvom mjestu, složene interakcije s bazama podataka i dugotrajni tijekovi rada.
- **Upravljanje, transparentnost i povjerenje:** Saznajte koliko su važni upravljanje i transparentnost, uključujući objašnjivo zaključivanje, kontrolu pristranosti i ljudski nadzor.

## Što je Agentic RAG?

Generiranje prošireno agentskim dohvatom (Agentic RAG) novi je pristup umjetnoj inteligenciji u kojem veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora. Za razliku od statičnih obrazaca dohvaćanja pa čitanja, Agentic RAG uključuje iterativne pozive LLM-u, isprepletene s pozivima alata ili funkcija i strukturiranim izlazima. Sustav procjenjuje rezultate, poboljšava upite, po potrebi poziva dodatne alate i nastavlja taj ciklus dok ne postigne zadovoljavajuće rješenje. Ovaj iterativni pristup „tvorca i provjeravatelja” poboljšava točnost, obrađuje neispravne upite i osigurava visokokvalitetne rezultate.

Sustav aktivno upravlja vlastitim procesom zaključivanja, preoblikuje neuspjele upite, bira različite metode dohvaćanja i integrira više alata — poput vektorskog pretraživanja u Azure AI Searchu, SQL baza podataka ili prilagođenih API-ja — prije nego što oblikuje konačni odgovor. Osobina koja razlikuje agentski sustav jest njegova sposobnost da upravlja vlastitim procesom zaključivanja. Tradicionalne implementacije sustava RAG oslanjaju se na unaprijed definirane putove, dok agentski sustav samostalno određuje slijed koraka na temelju kvalitete pronađenih informacija.

## Definiranje generiranja proširenog agentskim dohvatom (Agentic RAG)

Generiranje prošireno agentskim dohvatom (Agentic RAG) novi je pristup razvoju umjetne inteligencije u kojem LLM-ovi ne samo da dohvaćaju informacije iz vanjskih izvora podataka nego i samostalno planiraju sljedeće korake. Za razliku od statičnih obrazaca dohvaćanja pa čitanja ili pažljivo skriptiranih nizova upita, Agentic RAG uključuje petlju iterativnih poziva LLM-u, isprepletenih s pozivima alata ili funkcija i strukturiranim izlazima. U svakom koraku sustav procjenjuje dobivene rezultate, odlučuje treba li poboljšati upite, po potrebi poziva dodatne alate i nastavlja taj ciklus dok ne postigne zadovoljavajuće rješenje.

Ovaj iterativni način rada „tvorca i provjeravatelja” osmišljen je za poboljšanje točnosti, obradu neispravnih upita prema strukturiranim bazama podataka (npr. NL2SQL)te osiguravanje uravnoteženih i visokokvalitetnih rezultata. Umjesto da se oslanja isključivo na pažljivo osmišljene nizove upita, sustav aktivno upravlja vlastitim procesom zaključivanja. Može preoblikovati neuspjele upite, odabrati različite metode dohvaćanja i integrirati više alata — poput vektorskog pretraživanja u Azure AI Searchu, SQL baza podataka ili prilagođenih API-ja — prije nego što oblikuje konačni odgovor. Time se uklanja potreba za pretjerano složenim okvirima za orkestraciju. Umjesto toga, razmjerno jednostavna petlja „poziv LLM-a → upotreba alata → poziv LLM-a → …” može proizvesti sofisticirane rezultate utemeljene na pouzdanim informacijama.

![Osnovna petlja sustava Agentic RAG](../../../translated_images/hr/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Preuzimanje upravljanja procesom zaključivanja

Osobina koja sustav čini „agentskim” jest njegova sposobnost da upravlja vlastitim procesom zaključivanja. Tradicionalne implementacije sustava RAG često ovise o tome da ljudi unaprijed definiraju put za model: lanac razmišljanja koji određuje što i kada treba dohvatiti.
No, kada je sustav uistinu agentski, sam odlučuje kako pristupiti problemu. Ne izvršava samo skriptu, nego samostalno određuje slijed koraka na temelju kvalitete pronađenih informacija.
Primjerice, ako dobije zadatak izraditi strategiju lansiranja proizvoda, ne oslanja se samo na upit koji opisuje cijeli tijek istraživanja i donošenja odluka. Umjesto toga, agentski model samostalno odlučuje:

1. Dohvatiti aktualna izvješća o tržišnim trendovima pomoću Bing Web Groundinga
2. Pronaći relevantne podatke o konkurenciji pomoću Azure AI Searcha.
3.	Povezati povijesne interne prodajne pokazatelje pomoću Azure SQL Databasea.
4. Sintetizirati nalaze u usklađenu strategiju orkestriranu putem Azure OpenAI Servicea.
5.	Procijeniti strategiju kako bi otkrio nedostatke ili nedosljednosti te, prema potrebi, pokrenuo novi krug dohvaćanja.
O svim tim koracima — poboljšavanju upita, odabiru izvora i ponavljanju postupka dok ne bude „zadovoljan” odgovorom — odlučuje model, a ne unaprijed napisana skripta koju je izradio čovjek.

## Iterativne petlje, integracija alata i memorija

![Arhitektura integracije alata](../../../translated_images/hr/tool-integration.0f569710b5c17c10.webp)

Agentski sustav oslanja se na obrazac interakcije u petlji:

- **Početni poziv:** Cilj korisnika (odnosno korisnički upit) predstavlja se LLM-u.
- **Pozivanje alata:** Ako model utvrdi da nedostaju informacije ili da su upute dvosmislene, odabire alat ili metodu dohvaćanja — primjerice, upit vektorskoj bazi podataka (npr. hibridno pretraživanje privatnih podataka u Azure AI Searchu) ili strukturirani SQL poziv — kako bi prikupio dodatni kontekst.
- **Procjena i poboljšavanje:** Nakon pregleda vraćenih podataka model odlučuje jesu li informacije dovoljne. Ako nisu, poboljšava upit, isprobava drugi alat ili prilagođava pristup.
- **Ponavljanje do postizanja zadovoljavajućeg rezultata:** Ovaj se ciklus nastavlja dok model ne utvrdi da ima dovoljno jasnoće i dokaza za pružanje konačnog, dobro obrazloženog odgovora.
- **Memorija i stanje:** Budući da sustav održava stanje i memoriju kroz više koraka, može se prisjetiti prethodnih pokušaja i njihovih ishoda, izbjeći ponavljanja i donositi informiranije odluke tijekom rada.

S vremenom se tako stvara dojam razvijajućeg razumijevanja, što modelu omogućuje snalaženje u složenim zadacima s više koraka bez potrebe da čovjek stalno intervenira ili preoblikuje upit.

## Obrada načina otkaza i samoispravljanje

Autonomija sustava Agentic RAG uključuje i robusne mehanizme samoispravljanja. Kada sustav naiđe na prepreku — primjerice, dohvati nerelevantne dokumente ili naiđe na neispravne upite — može:

- **Ponoviti postupak i ponovno postaviti upit:** Umjesto da vrati odgovore male vrijednosti, model pokušava s novim strategijama pretraživanja, preoblikuje upite prema bazi podataka ili pregledava alternativne skupove podataka.
- **Upotrijebiti dijagnostičke alate:** Sustav može pozvati dodatne funkcije osmišljene za otklanjanje poteškoća u koracima zaključivanja ili provjeru točnosti dohvaćenih podataka. Alati poput Azure AI Tracinga bit će važni za robusnu vidljivost i nadzor.
- **Osloniti se na ljudski nadzor:** U situacijama s visokim rizikom ili opetovanim neuspjesima model može označiti nesigurnost i zatražiti ljudsku pomoć. Nakon što čovjek pruži korektivne povratne informacije, model ih može uzeti u obzir u daljnjem radu.

Ovaj iterativni i dinamični pristup omogućuje modelu kontinuirano poboljšavanje, pa on nije samo sustav koji daje jednokratan odgovor, već uči iz vlastitih pogrešaka tijekom sesije.

![Mehanizam samoispravljanja](../../../translated_images/hr/self-correction.da87f3783b7f174b.webp)

## Granice autonomije

Unatoč autonomiji unutar zadatka, Agentic RAG nije usporediv s općom umjetnom inteligencijom. Njegove „agentske” mogućnosti ograničene su alatima, izvorima podataka i pravilima koje su zadali ljudski razvojni inženjeri. Ne može sam izumljati alate ni izaći izvan postavljenih granica domene. Umjesto toga, odlikuje se dinamičnom orkestracijom dostupnih resursa.
Ključne razlike u odnosu na naprednije oblike umjetne inteligencije uključuju:

1. **Autonomija ograničena na određenu domenu:** Sustavi Agentic RAG usmjereni su na ostvarivanje ciljeva koje je definirao korisnik unutar poznate domene, a za poboljšanje rezultata koriste strategije poput preoblikovanja upita ili odabira alata.
2. **Ovisnost o infrastrukturi:** Mogućnosti sustava ovise o alatima i podacima koje su integrirali razvojni inženjeri. Bez ljudske intervencije ne može nadići ta ograničenja.
3. **Poštovanje zaštitnih ograničenja:** Etičke smjernice, pravila usklađenosti i poslovne politike i dalje su vrlo važni. Sloboda agenta uvijek je ograničena sigurnosnim mjerama i mehanizmima nadzora (nadamo se?)

## Praktični slučajevi upotrebe i vrijednost

Agentic RAG dolazi do izražaja u situacijama koje zahtijevaju iterativno poboljšavanje i preciznost:

1. **Okruženja u kojima je točnost na prvom mjestu:** Pri provjerama usklađenosti, regulatornoj analizi ili pravnom istraživanju agentski model može opetovano provjeravati činjenice, konzultirati više izvora i preoblikovati upite dok ne sastavi temeljito provjeren odgovor.
2. **Složene interakcije s bazama podataka:** Pri radu sa strukturiranim podacima, gdje upiti često mogu ne uspjeti ili ih je potrebno prilagoditi, sustav može samostalno poboljšavati upite pomoću Azure SQL-a ili Microsoft Fabric OneLakea te tako osigurati da konačno dohvaćanje odgovara namjeri korisnika.
3. **Dugotrajni tijekovi rada:** Tijekom duljih sesija mogu se pojaviti nove informacije. Agentic RAG može kontinuirano uključivati nove podatke i mijenjati strategije kako sve više uči o području problema.

## Upravljanje, transparentnost i povjerenje

Kako ovi sustavi postaju autonomniji u zaključivanju, upravljanje i transparentnost postaju ključni:

- **Objašnjivo zaključivanje:** Model može pružiti revizijski trag upita koje je postavio, izvora koje je konzultirao i koraka zaključivanja kojima je došao do zaključka. Alati poput Azure AI Content Safetyja i Azure AI Tracinga / te GenAIOpsa mogu pomoći u očuvanju transparentnosti i ublažavanju rizika.
- **Kontrola pristranosti i uravnoteženo dohvaćanje:** Razvojni inženjeri mogu prilagoditi strategije dohvaćanja kako bi osigurali razmatranje uravnoteženih i reprezentativnih izvora podataka te redovito provjeravati izlaze radi otkrivanja pristranosti ili iskrivljenih obrazaca pomoću prilagođenih modela za napredne organizacije koje se bave znanošću o podacima i koriste Azure Machine Learning.
- **Ljudski nadzor i usklađenost:** Ljudska provjera i dalje je nužna za osjetljive zadatke. Agentic RAG ne zamjenjuje ljudsku prosudbu pri donošenju odluka s velikim posljedicama, nego je nadopunjuje pružanjem temeljitije provjerenih mogućnosti.

Neophodni su alati koji pružaju jasan zapis radnji. Bez njih otklanjanje poteškoća u procesu s više koraka može biti vrlo teško. Pogledajte sljedeći primjer agenta koji je pokrenula tvrtka Literal AI (tvrtka koja stoji iza Chainlita) :

![PrimjerPokretanjaAgenta](../../../translated_images/hr/AgentRunExample.471a94bc40cbdc0c.webp)

## Zaključak

Agentic RAG prirodan je razvoj načina na koji sustavi umjetne inteligencije obrađuju složene zadatke koji zahtijevaju mnogo podataka. Primjenom obrasca interakcije u petlji, samostalnim odabirom alata i poboljšavanjem upita sve dok ne postigne visokokvalitetan rezultat, sustav nadilazi statično praćenje upita i postaje prilagodljiviji donositelj odluka svjestan konteksta. Iako su te agentske mogućnosti i dalje ograničene infrastrukturom koju definiraju ljudi i etičkim smjernicama, omogućuju bogatije, dinamičnije i naposljetku korisnije interakcije s umjetnom inteligencijom za poduzeća i krajnje korisnike.

### Imate još pitanja o sustavu Agentic RAG?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementacija generiranja proširenog dohvatom (RAG) pomoću Azure OpenAI Servicea: saznajte kako upotrebljavati vlastite podatke uz Azure OpenAI Service. Ovaj modul Microsoft Learn pruža sveobuhvatan vodič za implementaciju sustava RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Procjena i vidljivost u Microsoft Foundryju</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Što je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: cjelovit vodič za generiranje prošireno dohvatom utemeljeno na agentima – vijesti iz svijeta generiranja proširenog dohvatom</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentski RAG: unaprijedite svoj RAG preoblikovanjem upita i samostalnim upitima! Kuharica za umjetnu inteligenciju otvorenog koda Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodavanje agentskih slojeva u RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budućnost asistenata za znanje: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kako izgraditi agentske RAG sustave</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Korištenje usluge Microsoft Foundry Agent Service za skaliranje AI agenata</a>

### Akademski radovi

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iterativno usavršavanje uz samopovratne informacije</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: jezični agenti s verbalnim učenjem potkrepljenim povratnom informacijom</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: veliki jezični modeli mogu se samostalno ispravljati uz kritičko vrednovanje interakcijom s alatima</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentsko generiranje potpomognuto dohvatom: pregled agentskog RAG-a</a>

## Brzo testiranje ovog agenta (Neobavezno)

Nakon što naučite implementirati agente u [Lekcija 16](../16-deploying-scalable-agents/README.md), možete brzo testirati ovu lekciju `TravelRAGAgent` — provjeravajući ostaju li njezini odgovori utemeljeni u bazi znanja — pomoću [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Pogledajte [`tests/README.md`](../tests/README.md) kako je pokrenuti.

## Prethodna lekcija

[Obrazac dizajna upotrebe alata](../04-tool-use/README.md)

## Sljedeća lekcija

[Izgradnja pouzdanih AI agenata](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->