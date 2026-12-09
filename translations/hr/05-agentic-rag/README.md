[![Agentic RAG](../../../translated_images/hr/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Agentic RAG

Ova lekcija pruža sveobuhvatan pregled Agentic Retrieval-Augmented Generation (Agentic RAG), novog AI paradigme u kojoj veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora. Za razliku od statičnih obrazaca dohvaćanja pa čitanja, Agentic RAG uključuje iterativne pozive LLM-u, isprepletene s pozivima alata ili funkcija te strukturiranim izlazima. Sustav procjenjuje rezultate, dorađuje upite, po potrebi poziva dodatne alate i nastavlja ovaj ciklus dok ne postigne zadovoljavajuće rješenje.

## Uvod

Za [Python bilježnicu](./code_samples/05-python-agent-framework.ipynb) dovršite [postavljanje bilježnice u Foundryju](../00-course-setup/README.md#verify-your-setup). Njezina je baza znanja u memoriji: nije potrebna usluga Azure AI Search, indeks ni ključ.

U ovoj ćete lekciji naučiti

- **Razumjeti Agentic RAG:**  Upoznati se s novom paradigmom u AI-ju u kojoj veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora podataka.
- **Shvatiti iterativni pristup stvaratelja i provjeravatelja:** Razumjeti petlju iterativnih poziva LLM-u, isprepletenih s pozivima alata ili funkcija te strukturiranim izlazima, osmišljenu za poboljšanje točnosti i obradu neispravno oblikovanih upita.
- **Istražiti praktične primjene:** Prepoznati scenarije u kojima Agentic RAG dolazi do izražaja, kao što su okruženja u kojima je točnost na prvom mjestu, složene interakcije s bazama podataka i dugotrajni tijekovi rada.

## Ciljevi učenja

Nakon dovršetka ove lekcije znat ćete kako/razumjeti:

- **Razumijevanje Agentic RAG-a:** Upoznati se s novom paradigmom u AI-ju u kojoj veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora podataka.
- **Iterativni pristup stvaratelja i provjeravatelja:** Shvatiti koncept petlje iterativnih poziva LLM-u, isprepletenih s pozivima alata ili funkcija te strukturiranim izlazima, osmišljene za poboljšanje točnosti i obradu neispravno oblikovanih upita.
- **Preuzimanje odgovornosti za proces zaključivanja:** Razumjeti sposobnost sustava da preuzme odgovornost za vlastiti proces zaključivanja i odlučuje kako pristupiti problemima bez oslanjanja na unaprijed definirane putanje.
- **Tijek rada:** Razumjeti kako agentni model samostalno odlučuje dohvatiti izvješća o tržišnim trendovima, utvrditi podatke o konkurenciji, usporediti interne pokazatelje prodaje, sintetizirati nalaze i procijeniti strategiju.
- **Iterativne petlje, integracija alata i memorija:** Upoznati se s oslanjanjem sustava na obrazac interakcije u petlji, održavanjem stanja i memorije kroz korake kako bi se izbjegle ponavljajuće petlje i donosile informirane odluke.
- **Rješavanje načina otkazivanja i samoispravljanje:** Istražiti robusne mehanizme samoispravljanja sustava, uključujući ponavljanje i ponovno postavljanje upita, korištenje dijagnostičkih alata i oslanjanje na ljudski nadzor.
- **Granice autonomije:** Razumjeti ograničenja Agentic RAG-a, s naglaskom na autonomiju specifičnu za domenu, ovisnost o infrastrukturi i poštovanje zaštitnih mjera.
- **Praktični slučajevi upotrebe i vrijednost:** Prepoznati scenarije u kojima Agentic RAG dolazi do izražaja, kao što su okruženja u kojima je točnost na prvom mjestu, složene interakcije s bazama podataka i dugotrajni tijekovi rada.
- **Upravljanje, transparentnost i povjerenje:** Upoznati se s važnošću upravljanja i transparentnosti, uključujući objašnjivo zaključivanje, kontrolu pristranosti i ljudski nadzor.

## Što je Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) nova je paradigma u AI-ju u kojoj veliki jezični modeli (LLM-ovi) samostalno planiraju sljedeće korake dok dohvaćaju informacije iz vanjskih izvora. Za razliku od statičnih obrazaca dohvaćanja pa čitanja, Agentic RAG uključuje iterativne pozive LLM-u, isprepletene s pozivima alata ili funkcija te strukturiranim izlazima. Sustav procjenjuje rezultate, dorađuje upite, po potrebi poziva dodatne alate i nastavlja ovaj ciklus dok ne postigne zadovoljavajuće rješenje. Ovaj iterativni pristup „stvaratelja i provjeravatelja” poboljšava točnost, obrađuje neispravno oblikovane upite i osigurava visokokvalitetne rezultate.

Sustav aktivno preuzima odgovornost za vlastiti proces zaključivanja, preoblikuje neuspjele upite, odabire različite metode dohvaćanja i integrira više alata — kao što su vektorsko pretraživanje u Azure AI Searchu, SQL baze podataka ili prilagođeni API-ji — prije nego što oblikuje konačan odgovor. Prepoznatljivo svojstvo agentnog sustava njegova je sposobnost da preuzme odgovornost za vlastiti proces zaključivanja. Tradicionalne implementacije RAG-a oslanjaju se na unaprijed definirane putanje, ali agentni sustav samostalno određuje slijed koraka na temelju kvalitete pronađenih informacija.

## Definiranje Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) nova je paradigma u razvoju AI-ja u kojoj LLM-ovi ne samo da dohvaćaju informacije iz vanjskih izvora podataka nego i samostalno planiraju sljedeće korake. Za razliku od statičnih obrazaca dohvaćanja pa čitanja ili pažljivo skriptiranih nizova uputa, Agentic RAG uključuje petlju iterativnih poziva LLM-u, isprepletenih s pozivima alata ili funkcija te strukturiranim izlazima. Pri svakom koraku sustav procjenjuje dobivene rezultate, odlučuje treba li doraditi upite, po potrebi poziva dodatne alate i nastavlja ovaj ciklus dok ne postigne zadovoljavajuće rješenje.

Ovaj iterativni način rada „stvaratelja i provjeravatelja” osmišljen je za poboljšanje točnosti, obradu neispravno oblikovanih upita prema strukturiranim bazama podataka (npr. NL2SQL) i osiguravanje uravnoteženih, visokokvalitetnih rezultata. Umjesto da se oslanja isključivo na pažljivo osmišljene lance uputa, sustav aktivno preuzima odgovornost za vlastiti proces zaključivanja. Može preoblikovati neuspjele upite, odabrati različite metode dohvaćanja i integrirati više alata — kao što su vektorsko pretraživanje u Azure AI Searchu, SQL baze podataka ili prilagođeni API-ji — prije nego što oblikuje konačan odgovor. Time se uklanja potreba za pretjerano složenim okvirima za orkestraciju. Umjesto toga, relativno jednostavna petlja „poziv LLM-u → upotreba alata → poziv LLM-u → …” može proizvesti sofisticirane rezultate utemeljene na kvalitetnim podacima.

![Osnovna petlja Agentic RAG-a](../../../translated_images/hr/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Preuzimanje odgovornosti za proces zaključivanja

Prepoznatljivo svojstvo zbog kojeg je sustav „agentni” njegova je sposobnost da preuzme odgovornost za vlastiti proces zaključivanja. Tradicionalne implementacije RAG-a često ovise o tome da ljudi unaprijed definiraju putanju za model: lanac razmišljanja koji opisuje što treba dohvatiti i kada.
No kad je sustav uistinu agentni, samostalno odlučuje kako pristupiti problemu. Ne izvršava samo skriptu; autonomno određuje slijed koraka na temelju kvalitete pronađenih informacija.
Na primjer, ako se od njega zatraži izrada strategije lansiranja proizvoda, neće se oslanjati isključivo na uputu koja detaljno opisuje cijeli tijek rada za istraživanje i donošenje odluka. Umjesto toga, agentni model samostalno odlučuje:

1. Dohvatiti aktualna izvješća o tržišnim trendovima pomoću Bing Web Groundinga
2. Utvrditi relevantne podatke o konkurenciji pomoću Azure AI Searcha.
3.	Usporediti povijesne interne pokazatelje prodaje pomoću Azure SQL Databasea.
4. Sintetizirati nalaze u koherentnu strategiju orkestriranu putem Azure OpenAI Servicea.
5.	Procijeniti strategiju radi utvrđivanja nedostataka ili nedosljednosti te, ako je potrebno, pokrenuti novi krug dohvaćanja.
O svim tim koracima — doradi upita, odabiru izvora i ponavljanju sve dok model nije „zadovoljan” odgovorom — odlučuje model, a ne čovjek koji ih unaprijed skriptira.

## Iterativne petlje, integracija alata i memorija

![Arhitektura integracije alata](../../../translated_images/hr/tool-integration.0f569710b5c17c10.webp)

Agentni sustav oslanja se na obrazac interakcije u petlji:

- **Početni poziv:** Cilj korisnika (odnosno korisnička uputa) predstavlja se LLM-u.
- **Pozivanje alata:** Ako model utvrdi da nedostaju informacije ili da su upute dvosmislene, odabire alat ili metodu dohvaćanja — primjerice upit vektorskoj bazi podataka (npr. hibridno pretraživanje u Azure AI Searchu nad privatnim podacima) ili strukturirani SQL poziv — kako bi prikupio dodatni kontekst.
- **Procjena i dorada:** Nakon pregleda vraćenih podataka model odlučuje jesu li informacije dovoljne. Ako nisu, dorađuje upit, isprobava drugi alat ili prilagođava pristup.
- **Ponavljanje do zadovoljavajućeg rezultata:** Ovaj se ciklus nastavlja dok model ne utvrdi da ima dovoljno jasnoće i dokaza za pružanje konačnog, dobro obrazloženog odgovora.
- **Memorija i stanje:** Budući da sustav održava stanje i memoriju kroz korake, može se prisjetiti prethodnih pokušaja i njihovih rezultata, izbjeći ponavljajuće petlje i donositi informiranije odluke kako napreduje.

S vremenom se tako stvara dojam sve dubljeg razumijevanja, što modelu omogućuje da se snalazi u složenim zadacima s više koraka bez potrebe za stalnim ljudskim intervencijama ili preoblikovanjem uputa.

## Obrada načina otkazivanja i samoispravljanje

Autonomija Agentic RAG-a uključuje i robusne mehanizme samoispravljanja. Kad sustav zapne — primjerice, kad dohvaća nerelevantne dokumente ili naiđe na neispravno oblikovane upite — može:

- **Ponavljati i ponovno postavljati upite:** Umjesto vraćanja odgovora male vrijednosti, model pokušava nove strategije pretraživanja, preoblikuje upite prema bazi podataka ili pregledava alternativne skupove podataka.
- **Koristiti dijagnostičke alate:** Sustav može pozvati dodatne funkcije koje mu pomažu otkloniti pogreške u koracima zaključivanja ili potvrditi točnost dohvaćenih podataka. Alati kao što je Azure AI Tracing bit će važni za robusno praćenje vidljivosti i nadzora.
- **Osloniti se na ljudski nadzor:** U situacijama s visokim rizikom ili ponavljanim neuspjesima model može označiti nesigurnost i zatražiti ljudsko vodstvo. Kad čovjek pruži povratne informacije za ispravak, model tu pouku može primijeniti ubuduće.

Ovaj iterativni i dinamični pristup omogućuje modelu kontinuirano poboljšavanje te osigurava da sustav ne radi samo jednokratno, nego uči iz pogrešaka tijekom sesije.

![Mehanizam samoispravljanja](../../../translated_images/hr/self-correction.da87f3783b7f174b.webp)

## Granice autonomije

Unatoč autonomiji unutar pojedinog zadatka, Agentic RAG nije isto što i umjetna opća inteligencija. Njegove „agentne” mogućnosti ograničene su alatima, izvorima podataka i pravilima koje su osigurali ljudski programeri. Ne može izumiti vlastite alate ni izaći izvan postavljenih granica domene. Umjesto toga, izvrsno dinamički orkestrira dostupne resurse.
Ključne razlike u odnosu na naprednije oblike AI-ja uključuju:

1. **Autonomija specifična za domenu:** Sustavi Agentic RAG usmjereni su na ostvarivanje ciljeva koje je definirao korisnik unutar poznate domene, koristeći strategije poput preoblikovanja upita ili odabira alata radi poboljšanja rezultata.
2. **Ovisnost o infrastrukturi:** Mogućnosti sustava ovise o alatima i podacima koje integriraju programeri. Bez ljudske intervencije ne može prijeći te granice.
3. **Poštovanje zaštitnih mjera:** Etičke smjernice, pravila usklađenosti i poslovne politike i dalje su vrlo važni. Slobodu agenta uvijek ograničavaju sigurnosne mjere i mehanizmi nadzora (nadamo se?)

## Praktični slučajevi upotrebe i vrijednost

Agentic RAG posebno je koristan u scenarijima koji zahtijevaju iterativnu doradu i preciznost:

1. **Okruženja u kojima je točnost na prvom mjestu:** U provjerama usklađenosti, regulatornoj analizi ili pravnim istraživanjima agentni model može opetovano provjeravati činjenice, pregledavati više izvora i preoblikovati upite dok ne izradi temeljito provjeren odgovor.
2. **Složene interakcije s bazama podataka:** Pri radu sa strukturiranim podacima, gdje upiti često mogu ne uspjeti ili ih je potrebno prilagoditi, sustav može samostalno dorađivati upite pomoću Azure SQL-a ili Microsoft Fabric OneLakea, osiguravajući da konačno dohvaćanje odgovara namjeri korisnika.
3. **Dugotrajni tijekovi rada:** Dugotrajnije sesije mogu se razvijati kako se pojavljuju nove informacije. Agentic RAG može neprekidno uključivati nove podatke i mijenjati strategije kako saznaje više o području problema.

## Upravljanje, transparentnost i povjerenje

Kako ti sustavi postaju autonomniji u zaključivanju, upravljanje i transparentnost ključni su:

- **Objašnjivo zaključivanje:** Model može pružiti revizijski trag upita koje je postavio, izvora koje je pregledao i koraka zaključivanja koje je poduzeo da bi došao do zaključka. Alati kao što su Azure AI Content Safety i Azure AI Tracing / GenAIOps mogu pomoći u održavanju transparentnosti i ublažavanju rizika.
- **Kontrola pristranosti i uravnoteženo dohvaćanje:** Programeri mogu prilagoditi strategije dohvaćanja kako bi osigurali razmatranje uravnoteženih i reprezentativnih izvora podataka te redovito revidirati izlaze radi otkrivanja pristranosti ili iskrivljenih obrazaca pomoću prilagođenih modela za napredne organizacije koje se bave podatkovnom znanošću i koriste Azure Machine Learning.
- **Ljudski nadzor i usklađenost:** Za osjetljive zadatke ljudska je provjera i dalje nužna. Agentic RAG ne zamjenjuje ljudsko prosuđivanje pri donošenju odluka s visokim ulozima — on ga nadopunjuje pružajući temeljitije provjerene mogućnosti.

Ključno je imati alate koji pružaju jasnu evidenciju radnji. Bez njih otklanjanje pogrešaka u procesu s više koraka može biti vrlo teško. U nastavku je primjer izvođenja agenta iz alata Literal AI (tvrtke koja stoji iza Chainlita):

![Primjer izvođenja agenta](../../../translated_images/hr/AgentRunExample.471a94bc40cbdc0c.webp)

## Zaključak

Agentic RAG predstavlja prirodan napredak u načinu na koji AI sustavi obrađuju složene zadatke koji zahtijevaju mnogo podataka. Usvajanjem obrasca interakcije u petlji, samostalnim odabirom alata i doradom upita sve dok ne postigne visokokvalitetan rezultat, sustav nadilazi statično slijeđenje uputa i postaje prilagodljiviji donositelj odluka svjestan konteksta. Iako su te agentne mogućnosti i dalje ograničene infrastrukturom i etičkim smjernicama koje definiraju ljudi, omogućuju bogatije, dinamičnije i naposljetku korisnije AI interakcije za poduzeća i krajnje korisnike.

### Imate li još pitanja o Agentic RAG-u?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementacija generiranja potpomognutog dohvaćanjem (RAG) uz Azure OpenAI Service: Saznajte kako upotrebljavati vlastite podatke uz Azure OpenAI Service. Ovaj modul na Microsoft Learnu pruža sveobuhvatan vodič za implementaciju RAG-a</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluacija i praćenje vidljivosti u Microsoft Foundryju</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Što je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: cjelovit vodič za generiranje potpomognuto dohvaćanjem temeljeno na agentima – Novosti iz svijeta generiranja RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentski RAG: ubrzajte svoj RAG reformulacijom upita i samostalnim postavljanjem upita! Hugging Faceov kuhar otvorenog koda za AI</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodavanje agentskih slojeva u RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budućnost asistenata za znanje: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kako izgraditi agentske RAG sustave</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Upotreba usluge Microsoft Foundry Agent za skaliranje AI agenata</a>

### Akademski radovi

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativno usavršavanje uz samostalnu povratnu informaciju</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Jezični agenti s verbalnim učenjem potkrepljenjem</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Veliki jezični modeli mogu se samostalno ispravljati uz kritiku interaktivnu s alatima</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentsko generiranje s dohvaćanjem i proširivanjem: pregled agentskog RAG-a</a>

## Brzo testiranje ovog agenta (neobavezno)

Nakon što naučite implementirati agente u [lekciji 16](../16-deploying-scalable-agents/README.md), možete brzo testirati `TravelRAGAgent` iz ove lekcije — provjeravajući ostaju li njegovi odgovori utemeljeni u bazi znanja — pomoću [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Pogledajte [`tests/README.md`](../tests/README.md) kako biste saznali kako ga pokrenuti.

## Prethodna lekcija

[Obrazac dizajna za upotrebu alata](../04-tool-use/README.md)

## Sljedeća lekcija

[Izgradnja pouzdanih AI agenata](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->