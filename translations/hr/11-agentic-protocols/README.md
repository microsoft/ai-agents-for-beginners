# Upotreba agentskih protokola (MCP, A2A i NLWeb)

[![Agentski protokoli](../../../translated_images/hr/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

Kako se upotreba AI agenata povećava, tako raste i potreba za protokolima koji osiguravaju standardizaciju i sigurnost te podupiru otvorene inovacije. U ovoj ćemo lekciji obraditi 3 protokola koja nastoje zadovoljiti tu potrebu – Model Context Protocol (MCP), Agent to Agent (A2A) i Natural Language Web (NLWeb).

## Uvod

U ovoj ćemo lekciji obraditi:

• Kako **MCP** omogućuje AI agentima pristup vanjskim alatima i podacima za izvršavanje korisničkih zadataka.

• Kako **A2A** omogućuje komunikaciju i suradnju između različitih AI agenata.

• Kako **NLWeb** donosi sučelja na prirodnom jeziku na bilo koje web-mjesto, omogućujući AI agentima da otkrivaju sadržaj i komuniciraju s njim.

## Ciljevi učenja

• **Prepoznati** osnovnu svrhu i prednosti protokola MCP, A2A i NLWeb u kontekstu AI agenata.

• **Objasniti** kako svaki protokol omogućuje komunikaciju i interakciju između LLM-ova, alata i drugih agenata.

• **Uočiti** različite uloge svakog protokola u izgradnji složenih agentskih sustava.

## Model Context Protocol

Protokol **Model Context Protocol (MCP)** otvoreni je standard koji aplikacijama pruža standardiziran način za davanje konteksta i alata LLM-ovima. Tako se omogućuje „univerzalni prilagodnik” za različite izvore podataka i alate s kojima se AI agenti mogu povezivati na dosljedan način.

Pogledajmo komponente protokola MCP, njegove prednosti u usporedbi s izravnom upotrebom API-ja i primjer upotrebe MCP poslužitelja od strane AI agenata.

### Osnovne komponente MCP-a

MCP funkcionira prema **arhitekturi klijent-poslužitelj** i sastoji se od sljedećih osnovnih komponenti:

• **Domaćini** su LLM aplikacije (na primjer, uređivač koda kao što je VSCode) koje pokreću veze s MCP poslužiteljem.

• **Klijenti** su komponente unutar aplikacije domaćina koje održavaju veze jedan-na-jedan s poslužiteljima.

• **Poslužitelji** su lagani programi koji izlažu određene mogućnosti.

Protokol uključuje tri osnovna primitiva, odnosno mogućnosti MCP poslužitelja:

• **Alati**: To su pojedinačne radnje ili funkcije koje AI agent može pozvati da bi nešto učinio. Na primjer, vremenska usluga može izložiti alat „dohvati vremensku prognozu”, a poslužitelj za e-trgovinu alat „kupi proizvod”. MCP poslužitelji oglašavaju naziv i opis svakog alata te njegovu ulaznu/i izlaznu shemu u popisu mogućnosti.

• **Resursi**: To su stavke podataka ili dokumenti samo za čitanje koje MCP poslužitelj može pružiti, a klijenti ih mogu dohvatiti prema potrebi. Primjeri obuhvaćaju sadržaj datoteka, zapise u bazama podataka i datoteke zapisnika. Resursi mogu biti tekstualni (poput koda ili JSON-a) ili binarni (poput slika ili PDF-ova).

• **Upute**: To su unaprijed definirani predlošci s predloženim upitima koji omogućuju složenije tijekove rada.

### Prednosti MCP-a

MCP donosi znatne prednosti AI agentima:

• **Dinamičko otkrivanje alata**: Agenti mogu dinamički primiti popis dostupnih alata s poslužitelja, zajedno s opisima njihove namjene. To se razlikuje od tradicionalnih API-ja, koji često zahtijevaju statičko programiranje integracija, pa svaka promjena API-ja podrazumijeva i ažuriranje koda. MCP omogućuje pristup „integriraj jednom”, što donosi veću prilagodljivost.

• **Interoperabilnost između LLM-ova**: MCP funkcionira s različitim LLM-ovima, pa se temeljni modeli mogu zamijeniti radi procjene i postizanja boljih performansi.

• **Standardizirana sigurnost**: MCP uključuje standardnu metodu provjere autentičnosti, što olakšava skaliranje pri dodavanju pristupa drugim MCP poslužiteljima. To je jednostavnije od upravljanja različitim ključevima i vrstama provjere autentičnosti za razne tradicionalne API-je.

### Primjer MCP-a

![Dijagram MCP-a](../../../translated_images/hr/mcp-diagram.e4ca1cbd551444a1.webp)

Zamislite da korisnik želi rezervirati let pomoću AI asistenta koji se temelji na MCP-u.

1. **Povezivanje**: AI asistent (MCP klijent) povezuje se s MCP poslužiteljem koji pruža zrakoplovna kompanija.

2. **Otkrivanje alata**: Klijent pita MCP poslužitelj zrakoplovne kompanije: „Koji su vam alati dostupni?” Poslužitelj odgovara alatima kao što su „pretraži letove” i „rezerviraj letove”.

3. **Pozivanje alata**: Zatim od AI asistenta zatražite: „Pronađi mi let iz Portlanda za Honolulu.” AI asistent pomoću svojeg LLM-a utvrđuje da treba pozvati alat „pretraži letove” i prosljeđuje mu odgovarajuće parametre (polazište, odredište) MCP poslužitelju.

4. **Izvršavanje i odgovor**: MCP poslužitelj, djelujući kao omotač, upućuje stvarni poziv internom API-ju zrakoplovne kompanije za rezervacije. Zatim prima podatke o letu (npr. JSON podatke) i šalje ih natrag AI asistentu.

5. **Daljnja interakcija**: AI asistent prikazuje mogućnosti letova. Nakon što odaberete let, asistent može pozvati alat „rezerviraj let” na istom MCP poslužitelju i dovršiti rezervaciju.

## Protokol agent-agent (A2A)

Dok se MCP usredotočuje na povezivanje LLM-ova s alatima, protokol **agent-agent (A2A) ide korak dalje i** omogućuje komunikaciju i suradnju između različitih AI agenata. A2A povezuje AI agente iz različitih organizacija, okruženja i tehnoloških platformi kako bi zajednički izvršili zadatak.

Proučit ćemo komponente i prednosti protokola A2A te primjer njegove primjene u našoj aplikaciji za putovanja.

Bilježnica [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) prosljeđuje poruke između agenata unutar jednog procesa Pythona. Koristi [standardno postavljanje kolegija](../00-course-setup/README.md), a ne A2A klijent ili poslužitelj.

Da biste se umjesto toga povezali s udaljenim A2A agentom, instalirajte [neobavezne A2A preduvjete](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) u istom okruženju. U korijenu spremišta pokrenite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Time se instalira Microsoftov pretpregledni `agent-framework-a2a` prilagodnik i kompatibilna `a2a-sdk` biblioteka protokola. Primjer klijenta potražite u odjeljku [Povezivanje s A2A agentom](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) .

### Osnovne komponente A2A-a

A2A je usmjeren na omogućivanje komunikacije između agenata i njihove suradnje na izvršavanju korisničkog podzadatka. Svaka komponenta protokola tome pridonosi:

#### Kartica agenta

Slično kao što MCP poslužitelj dijeli popis alata, kartica agenta sadrži:
- naziv agenta.
- opći opis **zadataka** koje izvršava.
- popis **određenih vještina** s opisima koji drugim agentima (pa čak i ljudskim korisnicima) pomažu razumjeti kada i zašto bi pozvali taj agent.
- trenutačni **URL krajnje točke** agenta
- verziju **i** mogućnosti **agenta, kao što su strujanje odgovora i push obavijesti.** agenta.

#### Izvršitelj agenta

Izvršitelj agenta odgovoran je za **prosljeđivanje konteksta korisničkog razgovora udaljenom agentu**, Udaljenom agentu taj kontekst treba kako bi razumio zadatak koji treba izvršiti. Na A2A poslužitelju agent koristi vlastiti veliki jezični model (LLM) za tumačenje dolaznih zahtjeva i izvršavanje zadataka pomoću vlastitih internih alata.

#### Artefakt

Nakon što udaljeni agent izvrši zatraženi zadatak, rezultat njegova rada stvara se kao artefakt. Artefakt **sadrži rezultat agentova rada**, opis **dovršenog zadatka**, i **tekstualni kontekst** koji se šalje putem protokola. Nakon slanja artefakta veza s udaljenim agentom zatvara se dok ponovno ne zatreba.

#### Red čekanja događaja

Ova se komponenta upotrebljava za **obradu ažuriranja i prosljeđivanje poruka**. Posebno je važna u produkcijskim agentskim sustavima kako bi se spriječilo zatvaranje veze između agenata prije dovršetka zadatka, osobito kada njegovo izvršavanje može potrajati.

### Prednosti A2A-a

• **Bolja suradnja**: Omogućuje agentima različitih dobavljača i platformi da međusobno komuniciraju, dijele kontekst i surađuju, čime se olakšava neometana automatizacija među sustavima koji su tradicionalno bili nepovezani.

• **Fleksibilnost odabira modela**: Svaki A2A agent može sam odabrati LLM koji će upotrebljavati za obradu zahtjeva, što omogućuje optimizaciju ili fino podešavanje modela za pojedinog agenta, za razliku od nekih scenarija MCP-a s jednom vezom na LLM.

• **Ugrađena provjera autentičnosti**: Provjera autentičnosti izravno je integrirana u protokol A2A, čime se pruža robustan sigurnosni okvir za interakcije među agentima.

### Primjer A2A-a

![Dijagram A2A-a](../../../translated_images/hr/A2A-Diagram.8666928d648acc26.webp)

Proširimo scenarij rezervacije putovanja, ali ovaj put uz upotrebu A2A-a.

1. **Korisnički zahtjev za više agenata**: Korisnik komunicira s A2A klijentom „Travel Agent”/agentom, primjerice tako što kaže: „Rezerviraj mi cijelo putovanje u Honolulu za sljedeći tjedan, uključujući letove, hotel i automobil za najam.”

2. **Upravljanje tijekovima rada putem agenta Travel Agent**: Agent Travel Agent prima ovaj složeni zahtjev. Pomoću svojeg LLM-a razmatra zadatak i utvrđuje da treba komunicirati s drugim specijaliziranim agentima.

3. **Komunikacija između agenata**: Agent Travel Agent zatim se protokolom A2A povezuje s nizvodnim agentima, kao što su „Airline Agent”, „Hotel Agent” i „Car Rental Agent”, koje su izradile različite tvrtke.

4. **Izvršavanje delegiranih zadataka**: Agent Travel Agent šalje određene zadatke tim specijaliziranim agentima (npr. „Pronađi letove za Honolulu”, „Rezerviraj hotel”, „Unajmi automobil”). Svaki od tih specijaliziranih agenata, koji pokreće vlastiti LLM i upotrebljava vlastite alate (koji i sami mogu biti MCP poslužitelji), izvršava svoj dio rezervacije.

5. **Objedinjeni odgovor**: Nakon što svi nizvodni agenti dovrše svoje zadatke, agent Travel Agent objedinjuje rezultate (podatke o letovima, potvrdu rezervacije hotela i rezervaciju automobila) te korisniku šalje sveobuhvatan odgovor u stilu razgovora.

## Web na prirodnom jeziku (NLWeb)

Web-mjesta već dugo služe kao glavni način na koji korisnici pristupaju informacijama i podacima na internetu.

Pogledajmo različite komponente NLWeba i njegove prednosti te primjer rada NLWeba u našoj aplikaciji za putovanja.

### Komponente NLWeba

- **Aplikacija NLWeb (osnovni kod usluge)**: Sustav koji obrađuje pitanja na prirodnom jeziku. Povezuje različite dijelove platforme kako bi sastavio odgovore. Možete ga zamisliti kao **mehanizam koji pokreće značajke prirodnog jezika** na web-mjestu.

- **Protokol NLWeb**: To je **osnovni skup pravila za interakciju prirodnim jezikom** s web-mjestom. Vraća odgovore u JSON formatu (često koristeći Schema.org). Svrha mu je stvoriti jednostavne temelje za „web temeljen na AI-ju”, baš kao što je HTML omogućio dijeljenje dokumenata na internetu.

- **MCP poslužitelj (krajnja točka protokola Model Context Protocol)**: Svaka postavka NLWeba ujedno funkcionira i kao **MCP poslužitelj**. To znači da može **dijeliti alate (poput metode „ask”) i podatke** s drugim AI sustavima. U praksi to AI agentima omogućuje upotrebu sadržaja i mogućnosti web-mjesta te uključivanje web-mjesta u širi „agentski ekosustav”.

- **Modeli za ugradnje**: Ti se modeli upotrebljavaju za **pretvaranje sadržaja web-mjesta u brojčane prikaze koji se nazivaju vektori** (ugradnje). Ti vektori bilježe značenje na način koji računala mogu uspoređivati i pretraživati. Pohranjuju se u posebnu bazu podataka, a korisnici mogu odabrati model za ugradnje koji žele upotrebljavati.

- **Vektorska baza podataka (mehanizam za dohvaćanje)**: Ova baza podataka **pohranjuje ugradnje sadržaja web-mjesta**. Kada netko postavi pitanje, NLWeb provjerava vektorsku bazu podataka kako bi brzo pronašao najrelevantnije informacije. Prikazuje brz popis mogućih odgovora, poredanih prema sličnosti. NLWeb podržava različite sustave za pohranu vektora, primjerice Qdrant, Snowflake, Milvus, Azure AI Search i Elasticsearch.

### Primjer upotrebe NLWeba

![NLWeb](../../../translated_images/hr/nlweb-diagram.c1e2390b310e5fe4.webp)

Razmotrimo ponovno naše web-mjesto za rezervacije putovanja, ali ovaj put pokretano NLWebom.

1. **Unos podataka**: Postojeći katalozi proizvoda web-mjesta za putovanja (npr. ponude letova, opisi hotela, turistički paketi) formatiraju se pomoću Schema.org ili učitavaju putem RSS izvora. Alati NLWeba unose te strukturirane podatke, stvaraju ugradnje i pohranjuju ih u lokalnu ili udaljenu vektorsku bazu podataka.

2. **Upit na prirodnom jeziku (čovjek)**: Korisnik posjeti web-mjesto i umjesto kretanja kroz izbornike upiše u sučelje za razgovor: „Pronađi mi obiteljski hotel u Honoluluu s bazenom za sljedeći tjedan.”

3. **Obrada u NLWebu**: Aplikacija NLWeb prima taj upit. Šalje ga LLM-u radi razumijevanja i istodobno pretražuje svoju vektorsku bazu podataka kako bi pronašla odgovarajuće ponude hotela.

4. **Točni rezultati**: LLM pomaže protumačiti rezultate pretraživanja baze podataka, pronaći najbolje podudarnosti prema kriterijima „prikladan za obitelji”, „bazen” i „Honolulu” te sastaviti odgovor na prirodnom jeziku. Važno je da se odgovor odnosi na stvarne hotele iz kataloga web-mjesta, čime se izbjegavaju izmišljene informacije.

5. **Interakcija s AI agentom**: Budući da NLWeb funkcionira kao MCP poslužitelj, vanjski AI agent za putovanja može se povezati i s instancom NLWeba na ovom web-mjestu. AI agent tada može upotrijebiti `ask` MCP metodu za izravno postavljanje upita web-mjestu: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instanca NLWeba obradila bi upit koristeći svoju bazu podataka s informacijama o restoranima (ako su učitane), i vratila strukturirani JSON odgovor.

### Imate još pitanja o MCP-u/A2A/ili NLWebu?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u konzultacijama i dobili odgovore na pitanja o AI agentima.

## Resursi

- [MCP za početnike](https://aka.ms/mcp-for-beginners)  
- [MCP alati okvira agenta](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migracija na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb repozitorij](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Prethodna lekcija

[AI agenti u produkciji](../10-ai-agents-production/README.md)

## Sljedeća lekcija

[Inženjerstvo konteksta za AI agente](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->