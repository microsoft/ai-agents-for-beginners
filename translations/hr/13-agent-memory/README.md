# Memorija za AI agente 
[![Memorija agenta](../../../translated_images/hr/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Kad se govori o jedinstvenim prednostima stvaranja AI agenata, najčešće se spominju dvije stvari: mogućnost pozivanja alata za izvršavanje zadataka i mogućnost poboljšavanja tijekom vremena. Memorija je temelj stvaranja agenata koji se sami poboljšavaju i mogu našim korisnicima pružiti bolje iskustvo.

U ovoj ćemo lekciji razmotriti što memorija znači za AI agente, kako njome upravljati i kako je iskoristiti u svojim aplikacijama.

## Uvod

U ovoj ćemo lekciji obraditi sljedeće:

• **Razumijevanje memorije AI agenata**: Što je memorija i zašto je ključna za agente.

• **Implementacija i pohrana memorije**: Praktične metode dodavanja memorijskih mogućnosti AI agentima, s naglaskom na kratkoročnu i dugoročnu memoriju.

• **Stvaranje AI agenata koji se sami poboljšavaju**: Kako memorija agentima omogućuje učenje iz prošlih interakcija i poboljšavanje tijekom vremena.

## Dostupne implementacije

Ova lekcija obuhvaća dva sveobuhvatna vodiča u obliku bilježnica:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementira memoriju pomoću alata Mem0 i Azure AI Search s Microsoft Agent Frameworkom

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementira strukturiranu memoriju pomoću alata Cognee, automatski izrađuje graf znanja potkrijepljen ugradnjama, vizualizira graf i omogućuje inteligentno dohvaćanje

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete:

• **Razlikovati različite vrste memorije AI agenata**, uključujući radnu, kratkoročnu i dugoročnu memoriju te specijalizirane oblike poput memorije persone i epizodne memorije.

• **Implementirati kratkoročnu i dugoročnu memoriju za AI agente te njima upravljati** pomoću Microsoft Agent Frameworka, uz alate kao što su Mem0, Cognee i Whiteboard memory te integraciju s Azure AI Searchom.

• **Razumjeti načela na kojima se temelje AI agenti koji se sami poboljšavaju** i način na koji robusni sustavi za upravljanje memorijom omogućuju kontinuirano učenje i prilagodbu.

## Razumijevanje memorije AI agenata

U svojoj osnovi, **memorija AI agenata odnosi se na mehanizme koji im omogućuju zadržavanje i prisjećanje informacija**. Te informacije mogu biti konkretni detalji razgovora, korisničke postavke, prošle radnje ili čak naučeni obrasci.

Bez memorije, AI aplikacije često nemaju trajno stanje, što znači da svaka interakcija počinje iznova. Zbog toga je korisničko iskustvo ponavljajuće i frustrirajuće jer agent „zaboravlja” prethodni kontekst ili postavke.

### Zašto je memorija važna?

inteligencija agenta uvelike ovisi o njegovoj sposobnosti prisjećanja i korištenja prošlih informacija. Memorija agentima omogućuje da budu:

• **Promišljeni**: Uče iz prošlih radnji i njihovih ishoda.

• **Interaktivni**: Održavaju kontekst tijekom razgovora.

• **Proaktivni i reaktivni**: Predviđaju potrebe ili primjereno reagiraju na temelju povijesnih podataka.

• **Autonomni**: Djeluju samostalnije oslanjajući se na pohranjeno znanje.

Cilj je implementacije memorije učiniti agente **pouzdanijima i sposobnijima**.

### Vrste memorije

#### Radna memorija

Zamislite je kao komad papira za bilješke kojim se agent služi tijekom pojedinačnog zadatka ili misaonog procesa koji je u tijeku. U njoj se čuvaju neposredne informacije potrebne za izračun sljedećeg koraka.

Kod AI agenata radna memorija često bilježi najvažnije informacije iz razgovora, čak i ako je cijela povijest razgovora duga ili skraćena. Usredotočuje se na izdvajanje ključnih elemenata kao što su zahtjevi, prijedlozi, odluke i radnje.

**Primjer radne memorije**

Kod agenta za rezervaciju putovanja radna memorija može zabilježiti trenutačni korisnikov zahtjev, primjerice: „Želim rezervirati putovanje u Pariz.” Taj se konkretni zahtjev čuva u neposrednom kontekstu agenta kako bi usmjeravao trenutačnu interakciju.

#### Kratkoročna memorija

Ova vrsta memorije zadržava informacije tijekom jednog razgovora ili sesije. Ona predstavlja kontekst trenutačnog razgovora i agentu omogućuje da se poziva na prethodne dijelove dijaloga.

U [Microsoft Agent Frameworku](https://github.com/microsoft/agent-framework) uzorci za Python SDK odgovaraju objektu `AgentSession`, izrađenom pomoću `agent.create_session()`. Sesija je ugrađena kratkoročna memorija okvira: kontekst razgovora ostaje dostupan dok se ista sesija ponovno upotrebljava, no ne zadržava se nakon završetka sesije ili ponovnog pokretanja aplikacije. Za činjenice i postavke koje treba sačuvati između sesija upotrijebite dugoročnu memoriju, obično putem baze podataka, vektorskog indeksa ili druge trajne pohrane.

**Primjer kratkoročne memorije**

Ako korisnik pita: „Koliko bi koštao let do Pariza?”, a zatim nastavi s: „A koliko bi ondje koštao smještaj?”, kratkoročna memorija agentu omogućuje da zna kako se „ondje” odnosi na „Pariz” u okviru istog razgovora.

#### Dugoročna memorija

To su informacije koje se zadržavaju tijekom više razgovora ili sesija. Agentima omogućuje pamćenje korisničkih postavki, povijesti interakcija ili općeg znanja tijekom duljeg razdoblja. To je važno za personalizaciju.

**Primjer dugoročne memorije**

Dugoročna memorija može pohraniti da „Ben voli skijanje i aktivnosti na otvorenom, voli piti kavu s pogledom na planine i želi izbjegavati zahtjevne skijaške staze zbog prijašnje ozljede”. Te informacije, naučene iz prethodnih interakcija, utječu na preporuke u budućim sesijama planiranja putovanja i čine ih izrazito personaliziranima.

#### Memorija persone

Ova specijalizirana vrsta memorije pomaže agentu razviti dosljednu „osobnost” ili „personu”. Agentu omogućuje pamćenje pojedinosti o sebi ili svojoj namijenjenoj ulozi, čime interakcije postaju prirodnije i usmjerenije.

**Primjer memorije persone**
Ako je agent za putovanja osmišljen kao „stručnjak za planiranje skijanja”, memorija persone može učvrstiti tu ulogu i usmjeravati njegove odgovore tako da odgovaraju tonu i znanju stručnjaka.

#### Tijek rada// epizodna memorija

Ova memorija pohranjuje slijed koraka koje agent poduzima tijekom složenog zadatka, uključujući uspjehe i neuspjehe. Slično je pamćenju konkretnih „epizoda” ili prošlih iskustava iz kojih agent može učiti.

**Primjer epizodne memorije**

Ako je agent pokušao rezervirati određeni let, ali nije uspio jer nije bilo mjesta, epizodna memorija može zabilježiti taj neuspjeh. Pri sljedećem pokušaju agent tako može odabrati drugi let ili korisniku bolje objasniti problem.

#### Memorija entiteta

To obuhvaća izdvajanje i pamćenje konkretnih entiteta (kao što su ljudi, mjesta ili stvari) i događaja iz razgovora. Agentu omogućuje stvaranje strukturiranog razumijevanja ključnih elemenata o kojima se govorilo.

**Primjer memorije entiteta**

Iz razgovora o prošlom putovanju agent može izdvojiti „Pariz”, „Eiffelov toranj” i „večeru u restoranu Le Chat Noir” kao entitete. U budućoj interakciji agent se može prisjetiti restorana „Le Chat Noir” i ponuditi novu rezervaciju ondje.

#### Strukturirani RAG (Generiranje prošireno dohvaćanjem)

Iako je RAG šira tehnika, „strukturirani RAG” ističe se kao moćna tehnologija za memoriju. Izdvaja guste, strukturirane informacije iz različitih izvora (poput razgovora, e-poruka i slika) te ih koristi za povećanje preciznosti, odziva i brzine odgovora. Za razliku od klasičnog RAG-a, koji se oslanja isključivo na semantičku sličnost, strukturirani RAG koristi inherentnu strukturu informacija.

**Primjer strukturiranog RAG-a**

Umjesto da samo podudara ključne riječi, strukturirani RAG može izdvojiti pojedinosti o letu (odredište, datum, vrijeme, zrakoplovnu tvrtku) iz e-poruke i pohraniti ih na strukturiran način. To omogućuje precizne upite poput: „Koji sam let za Pariz rezervirao u utorak?”

## Implementacija i pohrana memorije

Implementacija memorije za AI agente obuhvaća sustavan proces **upravljanja memorijom**, koji uključuje generiranje, pohranu, dohvaćanje, integraciju, ažuriranje, pa čak i „zaboravljanje” (odnosno brisanje) informacija. Dohvaćanje je osobito važan aspekt.

### Specijalizirani alati za memoriju

#### Mem0

Jedan od načina pohrane memorije agenta i upravljanja njome jest korištenje specijaliziranih alata kao što je Mem0. Mem0 funkcionira kao trajni memorijski sloj koji agentima omogućuje prisjećanje relevantnih interakcija, pohranu korisničkih postavki i činjeničnog konteksta te učenje iz uspjeha i neuspjeha tijekom vremena. Ideja je da agenti bez trajnog stanja postanu agenti s trajnim stanjem.

Funkcionira putem **memorijskog procesa u dvije faze: izdvajanja i ažuriranja**. Najprije se poruke dodane u nit agenta šalju usluzi Mem0, koja koristi veliki jezični model (LLM) za sažimanje povijesti razgovora i izdvajanje novih memorija. Zatim faza ažuriranja koju vodi LLM određuje treba li te memorije dodati, izmijeniti ili izbrisati te ih pohranjuje u hibridnu pohranu podataka koja može obuhvaćati vektorske baze podataka, baze grafova i baze ključ-vrijednost. Ovaj sustav podržava i različite vrste memorije te može uključivati memoriju grafova za upravljanje odnosima među entitetima.

#### Cognee

Drugi moćan pristup jest korištenje alata **Cognee**, — otvorenog semantičkog memorijskog sustava za AI agente koji strukturirane i nestrukturirane podatke pretvara u grafe znanja koji se mogu pretraživati i koji su potkrijepljeni ugradnjama. Cognee nudi **arhitekturu s dvostrukom pohranom** koja objedinjuje vektorsko pretraživanje sličnosti i odnose u grafu te agentima omogućuje razumijevanje ne samo toga koje su informacije slične nego i načina na koji su pojmovi međusobno povezani.

Posebno je dobar u **hibridnom dohvaćanju** koje objedinjuje vektorsku sličnost, strukturu grafa i zaključivanje LLM-a — od izravnog dohvaćanja sirovih segmenata do odgovaranja na pitanja uz uvažavanje grafa. Sustav održava **živu memoriju** koja se razvija i raste, a pritom ostaje pretraživa kao jedan povezani graf te podržava i kratkoročni kontekst sesije i dugoročnu trajnu memoriju.

Vodič za bilježnicu Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) prikazuje izradu ovog objedinjenog memorijskog sloja i donosi praktične primjere unosa različitih izvora podataka, vizualizacije grafa znanja i slanja upita pomoću različitih strategija pretraživanja prilagođenih potrebama pojedinih agenata.

### Pohrana memorije pomoću RAG-a

Osim specijaliziranih alata za memoriju poput Mem0, možete iskoristiti robusne usluge pretraživanja kao što je **Azure AI Search kao pozadinski sustav za pohranu i dohvaćanje memorija**, osobito za strukturirani RAG.

Tako možete utemeljiti odgovore agenta na vlastitim podacima te osigurati relevantnije i točnije odgovore. Azure AI Search može se koristiti za pohranu memorija o putovanjima pojedinih korisnika, kataloga proizvoda ili bilo kojeg drugog znanja specifičnog za određenu domenu.

Azure AI Search podržava mogućnosti kao što je **strukturirani RAG**, koji je iznimno učinkovit u izdvajanju i dohvaćanju gustih, strukturiranih informacija iz velikih skupova podataka, kao što su povijesti razgovora, e-poruke ili čak slike. U usporedbi s tradicionalnim pristupima dijeljenja teksta na segmente i izrade ugradnji, omogućuje „nadljudsku preciznost i odziv”.

## Stvaranje AI agenata koji se sami poboljšavaju

Uobičajeni obrazac za agente koji se sami poboljšavaju uključuje uvođenje **"agenta znanja"**. Taj zasebni agent nadzire glavni razgovor između korisnika i primarnog agenta. Njegova je uloga:

1. **Prepoznati vrijedne informacije**: Odrediti vrijedi li neki dio razgovora pohraniti kao opće znanje ili određenu korisničku postavku.

2. **Izdvojiti i sažeti**: Izdvojiti najvažnije naučene informacije ili postavke iz razgovora.

3. **Pohraniti u bazu znanja**: Trajno pohraniti izdvojene informacije, često u vektorsku bazu podataka, kako bi se poslije mogle dohvatiti.

4. **Proširiti buduće upite**: Kad korisnik pokrene novi upit, agent znanja dohvaća relevantne pohranjene informacije i dodaje ih korisničkom upitu, pružajući primarnom agentu ključan kontekst (slično kao kod RAG-a).

### Optimizacija memorije

• **Upravljanje latencijom**: Kako se interakcije s korisnicima ne bi usporavale, isprva se može upotrijebiti jeftiniji i brži model za brzu procjenu isplati li se neku informaciju pohraniti ili dohvatiti, a složeniji postupak izdvajanja pozvati tek/kad je potrebno dohvaćanje.

• **Održavanje baze znanja**: Kako bi se upravljalo troškovima baze znanja koja raste, rjeđe korištene informacije mogu se premjestiti u „hladnu pohranu”.

## Imate još pitanja o memoriji agenata?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.
## Prethodna lekcija

[Inženjerstvo konteksta za AI agente](../12-context-engineering/README.md)

## Sljedeća lekcija

[Istraživanje Microsoft Agent Frameworka](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->