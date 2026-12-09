# Korištenje agentskih protokola (MCP, A2A i NLWeb)

[![Agentski protokoli](../../../translated_images/hr/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

Kako raste uporaba agenata umjetne inteligencije, tako raste i potreba za protokolima koji osiguravaju standardizaciju i sigurnost te podupiru otvorene inovacije. U ovoj ćemo lekciji obraditi 3 protokola koja nastoje zadovoljiti tu potrebu — Model Context Protocol (MCP), Agent to Agent (A2A) i Natural Language Web (NLWeb).

## Uvod

U ovoj ćemo lekciji obraditi:

• Kako **MCP** agentima umjetne inteligencije omogućuje pristup vanjskim alatima i podacima radi izvršavanja korisničkih zadataka.

• Kako **A2A** omogućuje komunikaciju i suradnju između različitih agenata umjetne inteligencije.

• Kako **NLWeb** donosi sučelja na prirodnom jeziku na bilo koju web-stranicu, omogućujući agentima umjetne inteligencije da otkrivaju sadržaj i stupaju s njim u interakciju.

## Ciljevi učenja

• **Prepoznati** osnovnu svrhu i prednosti protokola MCP, A2A i NLWeb u kontekstu agenata umjetne inteligencije.

• **Objasniti** kako svaki protokol olakšava komunikaciju i interakciju između LLM-ova, alata i drugih agenata.

• **Uočiti** različite uloge svakog protokola u izgradnji složenih agentskih sustava.

## Model Context Protocol

**Model Context Protocol (MCP)** otvoreni je standard koji aplikacijama pruža standardizirani način za davanje konteksta i alata LLM-ovima. Time se omogućuje „univerzalni prilagodnik” za različite izvore podataka i alate s kojima se agenti umjetne inteligencije mogu povezati na dosljedan način.

Pogledajmo komponente protokola MCP, njegove prednosti u odnosu na izravnu upotrebu API-ja i primjer načina na koji bi agenti umjetne inteligencije mogli upotrebljavati MCP poslužitelj.

### Osnovne komponente MCP-a

MCP funkcionira prema **arhitekturi klijent-poslužitelj**, a njegove su osnovne komponente:

• **Domaćini** su aplikacije s LLM-om (na primjer, uređivač koda kao što je VSCode) koje pokreću veze s MCP poslužiteljem.

• **Klijenti** su komponente unutar aplikacije domaćina koje održavaju veze jedan-na-jedan s poslužiteljima.

• **Poslužitelji** su jednostavni programi koji izlažu određene mogućnosti.

Protokol obuhvaća tri osnovne primitive, odnosno mogućnosti MCP poslužitelja:

• **Alati**: To su pojedinačne radnje ili funkcije koje agent umjetne inteligencije može pozvati radi izvršavanja neke radnje. Primjerice, vremenska služba može izložiti alat „dohvati vremensku prognozu”, a poslužitelj za e-trgovinu alat „kupi proizvod”. MCP poslužitelji u popisu svojih mogućnosti navode naziv i opis svakog alata te njegovu ulaznu/izlaznu shemu.

• **Resursi**: To su podaci ili dokumenti samo za čitanje koje MCP poslužitelj može pružiti, a klijenti ih mogu dohvatiti na zahtjev. Primjeri uključuju sadržaj datoteka, zapise u bazama podataka ili datoteke zapisnika. Resursi mogu biti tekstualni (poput koda ili JSON-a) ili binarni (poput slika ili PDF-ova).

• **Upiti**: To su unaprijed definirani predlošci koji nude predložene upite i omogućuju složenije tijekove rada.

### Prednosti MCP-a

MCP donosi značajne prednosti agentima umjetne inteligencije:

• **Dinamičko otkrivanje alata**: Agenti mogu dinamički primiti popis dostupnih alata s poslužitelja, zajedno s opisima njihovih funkcija. To se razlikuje od tradicionalnih API-ja, koji često zahtijevaju statičko programiranje integracija, pa svaka promjena API-ja iziskuje ažuriranje koda. MCP nudi pristup „integriraj jednom”, što omogućuje veću prilagodljivost.

• **Interoperabilnost među LLM-ovima**: MCP funkcionira s različitim LLM-ovima, što omogućuje zamjenu temeljnih modela radi procjene njihove bolje učinkovitosti.

• **Standardizirana sigurnost**: MCP uključuje standardnu metodu autentifikacije, što olakšava skaliranje pri dodavanju pristupa drugim MCP poslužiteljima. To je jednostavnije od upravljanja različitim ključevima i vrstama autentifikacije za razne tradicionalne API-je.

### Primjer MCP-a

![Dijagram MCP-a](../../../translated_images/hr/mcp-diagram.e4ca1cbd551444a1.webp)

Zamislite da korisnik želi rezervirati let pomoću pomoćnika umjetne inteligencije koji pokreće MCP.

1. **Povezivanje**: Pomoćnik umjetne inteligencije (MCP klijent) povezuje se s MCP poslužiteljem koji pruža zrakoplovna tvrtka.

2. **Otkrivanje alata**: Klijent pita MCP poslužitelj zrakoplovne tvrtke: „Koji su vam alati dostupni?” Poslužitelj odgovara alatima kao što su „pretraži letove” i „rezerviraj letove”.

3. **Pozivanje alata**: Zatim zamolite pomoćnika umjetne inteligencije: „Potraži let iz Portlanda za Honolulu.” Pomoćnik umjetne inteligencije, koristeći svoj LLM, prepoznaje da treba pozvati alat „pretraži letove” te MCP poslužitelju prosljeđuje relevantne parametre (polazište, odredište).

4. **Izvršavanje i odgovor**: MCP poslužitelj, koji služi kao omotač, upućuje stvarni poziv internom API-ju zrakoplovne tvrtke za rezervacije. Zatim prima podatke o letu (npr. podatke u formatu JSON) i šalje ih natrag pomoćniku umjetne inteligencije.

5. **Daljnja interakcija**: Pomoćnik umjetne inteligencije prikazuje opcije letova. Nakon što odaberete let, pomoćnik može pozvati alat „rezerviraj let” na istom MCP poslužitelju i dovršiti rezervaciju.

## Agent-to-Agent Protocol (A2A)

Dok je MCP usmjeren na povezivanje LLM-ova s alatima, **protokol Agent-to-Agent (A2A)** ide korak dalje i omogućuje komunikaciju i suradnju između različitih agenata umjetne inteligencije. A2A povezuje agente umjetne inteligencije iz različitih organizacija, okruženja i tehnoloških sklopova kako bi izvršili zajednički zadatak.

Razmotrit ćemo komponente i prednosti protokola A2A te primjer njegove primjene u našoj aplikaciji za putovanja.

Bilježnica [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) prosljeđuje poruke između agenata u jednom Python procesu. Upotrebljava [standardno postavljanje tečaja](../00-course-setup/README.md), a ne A2A klijent ili poslužitelj.

Da biste se umjesto toga povezali s udaljenim A2A agentom, instalirajte [neobavezne preduvjete za A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) u istom okruženju. U korijenskom direktoriju repozitorija pokrenite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Time se instalira Microsoftov prilagodnik za `agent-framework-a2a` u pretpregledu i kompatibilna biblioteka protokola `a2a-sdk`. Primjer klijenta potražite u odjeljku [Povezivanje s A2A agentom](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Osnovne komponente A2A-a

A2A je usmjeren na omogućivanje komunikacije između agenata i njihovu suradnju radi izvršavanja korisnikova podzadatka. Svaka komponenta protokola tome pridonosi:

#### Kartica agenta

Slično načinu na koji MCP poslužitelj dijeli popis alata, kartica agenta sadrži:
- Naziv agenta .
- **Opis općih zadataka** koje izvršava.
- **Popis određenih vještina** s opisima koji drugim agentima (pa čak i ljudskim korisnicima) pomažu da razumiju kada i zašto bi trebali pozvati tog agenta.
- **Trenutačni URL krajnje točke** agenta
- **Verziju** i **mogućnosti** agenta, kao što su strujanje odgovora i push obavijesti.

#### Izvršitelj agenta

Izvršitelj agenta odgovoran je za **prosljeđivanje konteksta korisnikova razgovora udaljenom agentu**; udaljenom agentu taj je kontekst potreban da bi razumio zadatak koji treba izvršiti. Na A2A poslužitelju agent upotrebljava vlastiti veliki jezični model (LLM) za raščlanjivanje dolaznih zahtjeva i izvršavanje zadataka pomoću vlastitih internih alata.

#### Artefakt

Nakon što udaljeni agent dovrši zatraženi zadatak, rezultat njegova rada stvara se kao artefakt. Artefakt **sadrži rezultat agentova rada**, **opis dovršenog zadatka** i **tekstualni kontekst** koji se šalje putem protokola. Nakon slanja artefakta veza s udaljenim agentom zatvara se sve dok ponovno ne bude potrebna.

#### Red događaja

Ova se komponenta upotrebljava za **obradu ažuriranja i prosljeđivanje poruka**. Posebno je važna u produkcijskim agentskim sustavima jer sprječava zatvaranje veze između agenata prije dovršetka zadatka, osobito kada njegovo izvršavanje može potrajati.

### Prednosti A2A-a

• **Unaprijeđena suradnja**: Omogućuje agentima različitih dobavljača i platformi da međusobno komuniciraju, dijele kontekst i surađuju, čime se olakšava besprijekorna automatizacija među sustavima koji su tradicionalno bili nepovezani.

• **Fleksibilnost u odabiru modela**: Svaki A2A agent može odlučiti koji će LLM upotrebljavati za obradu svojih zahtjeva, što omogućuje optimizaciju ili prilagodbu modela za svakog agenta, za razliku od veze s jednim LLM-om u nekim scenarijima MCP-a.

• **Ugrađena autentifikacija**: Autentifikacija je izravno integrirana u protokol A2A i pruža čvrst sigurnosni okvir za interakcije između agenata.

### Primjer A2A-a

![Dijagram A2A-a](../../../translated_images/hr/A2A-Diagram.8666928d648acc26.webp)

Proširimo naš scenarij rezervacije putovanja, ali ovoga puta uz A2A.

1. **Korisnički zahtjev za više agenata**: Korisnik komunicira s A2A klijentom/agentom „Putnički agent”, primjerice tako što kaže: „Rezerviraj mi cijelo putovanje u Honolulu za sljedeći tjedan, uključujući letove, hotel i unajmljeni automobil.”

2. **Koordinacija putničkog agenta**: Putnički agent prima taj složeni zahtjev. Pomoću svojeg LLM-a razmatra zadatak i utvrđuje da treba komunicirati s drugim specijaliziranim agentima.

3. **Komunikacija među agentima**: Putnički agent zatim upotrebljava protokol A2A za povezivanje s nizvodnim agentima, kao što su „Agent zrakoplovne tvrtke”, „Hotelski agent” i „Agent za najam automobila”, koje su izradile različite tvrtke.

4. **Delegirano izvršavanje zadataka**: Putnički agent šalje određene zadatke tim specijaliziranim agentima (npr. „Pronađi letove za Honolulu”, „Rezerviraj hotel”, „Unajmi automobil”). Svaki od tih specijaliziranih agenata, koji pokreće vlastite LLM-ove i upotrebljava vlastite alate (koji bi i sami mogli biti MCP poslužitelji), izvršava svoj dio rezervacije.

5. **Objedinjeni odgovor**: Nakon što svi nizvodni agenti dovrše svoje zadatke, Putnički agent objedinjuje rezultate (podatke o letu, potvrdu hotela i rezervaciju automobila) te korisniku šalje sveobuhvatan odgovor u obliku razgovora.

## Web prirodnog jezika (NLWeb)

Web-stranice već dugo predstavljaju glavni način na koji korisnici pristupaju informacijama i podacima na internetu.

Pogledajmo različite komponente NLWeba, njegove prednosti i primjer rada NLWeba kroz našu aplikaciju za putovanja.

### Komponente NLWeba

- **Aplikacija NLWeb (osnovni kod usluge)**: Sustav koji obrađuje pitanja na prirodnom jeziku. Povezuje različite dijelove platforme radi sastavljanja odgovora. Možete je zamisliti kao **motor koji pokreće značajke web-stranice na prirodnom jeziku**.

- **Protokol NLWeb**: To je **osnovni skup pravila za interakciju s web-stranicom na prirodnom jeziku**. Odgovore šalje u formatu JSON (često uz upotrebu Schema.org). Svrha mu je stvoriti jednostavan temelj za „web s umjetnom inteligencijom”, kao što je HTML omogućio dijeljenje dokumenata na internetu.

- **MCP poslužitelj (krajnja točka Model Context Protocola)**: Svaka konfiguracija NLWeba ujedno funkcionira kao **MCP poslužitelj**. To znači da može **dijeliti alate (poput metode „pitaj”) i podatke** s drugim sustavima umjetne inteligencije. U praksi to omogućuje agentima umjetne inteligencije upotrebu sadržaja i funkcija web-stranice, pa ona može postati dio šireg „agentskog ekosustava”.

- **Modeli za ugrađivanje**: Ti se modeli upotrebljavaju za **pretvaranje sadržaja web-stranice u numeričke prikaze koji se nazivaju vektori** (ugrađivanja). Ti vektori obuhvaćaju značenje na način koji računala mogu uspoređivati i pretraživati. Pohranjuju se u posebnoj bazi podataka, a korisnici mogu odabrati model za ugrađivanje koji žele upotrebljavati.

- **Vektorska baza podataka (mehanizam dohvaćanja)**: Ta baza podataka **pohranjuje ugrađivanja sadržaja web-stranice**. Kada netko postavi pitanje, NLWeb provjerava vektorsku bazu podataka kako bi brzo pronašao najrelevantnije informacije. Prikazuje brz popis mogućih odgovora, poredanih prema sličnosti. NLWeb funkcionira s različitim sustavima za pohranu vektora, kao što su Qdrant, Snowflake, Milvus, Azure AI Search i Elasticsearch.

### NLWeb na primjeru

![NLWeb](../../../translated_images/hr/nlweb-diagram.c1e2390b310e5fe4.webp)

Vratimo se na našu web-stranicu za rezervaciju putovanja, ali ovoga puta pokreće je NLWeb.

1. **Unos podataka**: Postojeći katalozi proizvoda na web-stranici za putovanja (npr. popisi letova, opisi hotela, turistički paketi) oblikovani su prema Schema.org ili učitani putem RSS sažetaka. Alati NLWeba unose te strukturirane podatke, stvaraju ugrađivanja i pohranjuju ih u lokalnu ili udaljenu vektorsku bazu podataka.

2. **Upit na prirodnom jeziku (čovjek)**: Korisnik posjećuje web-stranicu i umjesto pregledavanja izbornika upisuje u sučelje za razgovor: „Pronađi mi hotel u Honoluluu prikladan za obitelji, s bazenom, za sljedeći tjedan.”

3. **Obrada u NLWebu**: Aplikacija NLWeb prima taj upit. Šalje ga LLM-u radi razumijevanja, a istodobno pretražuje svoju vektorsku bazu podataka u potrazi za relevantnim hotelskim ponudama.

4. **Točni rezultati**: LLM pomaže protumačiti rezultate pretraživanja iz baze podataka, pronaći najbolje podudarnosti na temelju kriterija „prikladno za obitelji”, „bazen” i „Honolulu”, a zatim oblikovati odgovor na prirodnom jeziku. Što je najvažnije, odgovor se odnosi na stvarne hotele iz kataloga web-stranice, čime se izbjegavaju izmišljene informacije.

5. **Interakcija s agentom umjetne inteligencije**: Budući da NLWeb služi kao MCP poslužitelj, vanjski putnički agent umjetne inteligencije može se povezati i s instancom NLWeba na ovoj web-stranici. Agent umjetne inteligencije zatim može upotrijebiti MCP metodu `ask` za izravno slanje upita web-stranici: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instanca NLWeba obradila bi upit koristeći svoju bazu podataka s informacijama o restoranima (ako su učitane) i vratila strukturirani odgovor u formatu JSON.

### Imate još pitanja o MCP-u, A2A-u ili NLWebu?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, prisustvovali otvorenim satima i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Resursi

- [MCP za početnike](https://aka.ms/mcp-for-beginners)  
- [MCP alati za Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migracija na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitorij NLWeb](https://github.com/nlweb-ai/NLWeb)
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