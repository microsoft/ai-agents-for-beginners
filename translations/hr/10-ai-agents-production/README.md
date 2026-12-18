# AI agenti u produkciji: opažljivost i evaluacija

[![AI agenti u produkciji](../../../translated_images/hr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kako se AI agenti premještaju iz eksperimentalnih prototipova u primjene u stvarnom svijetu, sve je važnije moći razumjeti njihovo ponašanje, pratiti njihovu učinkovitost i sustavno procjenjivati njihove rezultate.

## Ciljevi učenja

Nakon dovršetka ove lekcije znat ćete kako/razumjeti:
- Osnovne koncepte opažljivosti i evaluacije agenata
- Tehnike za poboljšanje učinkovitosti, troškova i djelotvornosti agenata
- Što i kako sustavno evaluirati kod svojih AI agenata
- Kako kontrolirati troškove pri uvođenju AI agenata u produkciju
- Kako instrumentirati agente izrađene pomoću Microsoft Agent Frameworka

Cilj je opremiti vas znanjem koje će vam omogućiti da svoje agente „crne kutije” pretvorite u transparentne sustave kojima se može upravljati i na koje se možete osloniti.

_**Napomena:** Važno je uvesti sigurne i pouzdane AI agente. Pogledajte i lekciju [Izrada pouzdanih AI agenata](../06-building-trustworthy-agents/README.md) kao i._

## Tragovi i rasponi

Alati za opažljivost kao što su [Langfuse](https://langfuse.com/) ili [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) obično prikazuju izvođenja agenata kao tragove i raspone.

- **Trag** predstavlja cjelokupan zadatak agenta, od početka do kraja (primjerice obradu korisničkog upita).
- **Rasponi** pojedinačni su koraci unutar traga (primjerice pozivanje jezičnog modela ili dohvaćanje podataka).

![Stablo tragova u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez opažljivosti AI agent može djelovati poput „crne kutije” – njegovo unutarnje stanje i zaključivanje nisu vidljivi, pa je teško dijagnosticirati probleme ili optimizirati učinkovitost. Uz opažljivost agenti postaju „staklene kutije” koje pružaju transparentnost ključnu za izgradnju povjerenja i osiguravanje da rade kako je predviđeno. 

## Zašto je opažljivost važna u produkcijskim okruženjima

Uvođenje AI agenata u produkcijska okruženja donosi nov skup izazova i zahtjeva. Opažljivost više nije samo „poželjna”, već je ključna mogućnost:

*   **Otklanjanje pogrešaka i analiza temeljnog uzroka**: Kada agent zakaže ili proizvede neočekivan rezultat, alati za opažljivost pružaju tragove potrebne za utvrđivanje izvora pogreške. To je osobito važno kod složenih agenata koji mogu obuhvaćati više poziva LLM-u, interakcije s alatima i uvjetnu logiku.
*   **Upravljanje latencijom i troškovima**: AI agenti često se oslanjaju na LLM-ove i druge vanjske API-je koji se naplaćuju po tokenu ili pozivu. Opažljivost omogućuje precizno praćenje tih poziva i pomaže u prepoznavanju operacija koje su pretjerano spore ili skupe. To timovima omogućuje optimizaciju upita, odabir učinkovitijih modela ili redizajn tijekova rada radi upravljanja operativnim troškovima i osiguravanja dobrog korisničkog iskustva.
*   **Povjerenje, sigurnost i usklađenost**: U mnogim je primjenama važno osigurati da se agenti ponašaju sigurno i etično. Opažljivost pruža revizijski trag postupaka i odluka agenta. Može se upotrijebiti za otkrivanje i ublažavanje problema kao što su ubrizgavanje upita, generiranje štetnog sadržaja ili neprimjereno rukovanje osobnim podacima (PII). Primjerice, možete pregledati tragove da biste razumjeli zašto je agent dao određeni odgovor ili upotrijebio određeni alat.
*   **Petlje kontinuiranog poboljšavanja**: Podaci o opažljivosti temelj su iterativnog procesa razvoja. Praćenjem rada agenata u stvarnom svijetu timovi mogu prepoznati područja za poboljšanje, prikupiti podatke za fino ugađanje modela i provjeriti učinak promjena. Tako nastaje povratna petlja u kojoj uvidi iz produkcije dobiveni mrežnom evaluacijom usmjeravaju izvanmrežno eksperimentiranje i doradu, što postupno poboljšava učinkovitost agenta.

## Ključne metrike za praćenje

Za praćenje i razumijevanje ponašanja agenta potrebno je pratiti različite metrike i signale. Konkretne metrike mogu se razlikovati ovisno o namjeni agenta, no neke su važne u svim slučajevima.

Ovo su neke od najčešćih metrika koje prate alati za opažljivost:

**Latencija:** Koliko brzo agent odgovara? Duga čekanja negativno utječu na korisničko iskustvo. Latenciju zadataka i pojedinačnih koraka trebali biste mjeriti praćenjem izvođenja agenta. Primjerice, agenta kojem je potrebno 20 sekundi za sve pozive modela možete ubrzati upotrebom bržeg modela ili paralelnim izvođenjem poziva modela.

**Troškovi:** Koliki je trošak po izvođenju agenta? AI agenti oslanjaju se na pozive LLM-u koji se naplaćuju po tokenu ili na vanjske API-je. Česta upotreba alata ili višestruki upiti mogu brzo povećati troškove. Primjerice, ako agent pet puta pozove LLM radi tek neznatnog poboljšanja kvalitete, morate procijeniti je li taj trošak opravdan ili biste mogli smanjiti broj poziva ili upotrijebiti jeftiniji model. Praćenje u stvarnom vremenu može pomoći i u prepoznavanju neočekivanih porasta (npr. pogrešaka koje uzrokuju prekomjerne petlje API poziva).

**Pogreške zahtjeva:** Koliko zahtjeva agent nije uspio obraditi? To može uključivati pogreške API-ja ili neuspješne pozive alata. Da biste agent u produkciji učinili otpornijim na takve probleme, možete postaviti rezervne mogućnosti ili ponovne pokušaje. Npr. ako pružatelj LLM-a A nije dostupan, prebacite se na pružatelja LLM-a B kao pričuvnog.

**Povratne informacije korisnika:** Izravne korisničke evaluacije pružaju vrijedne uvide. One mogu uključivati izričite ocjene (👍pozitivna ocjena/👎negativna ocjena, ⭐ocjene od 1 do 5 zvjezdica) ili tekstualne komentare. Stalno negativne povratne informacije trebale bi vas upozoriti jer upućuju na to da agent ne radi kako se očekuje. 

**Neizravne povratne informacije korisnika:** Ponašanje korisnika pruža neizravne povratne informacije čak i bez izričitih ocjena. To može uključivati trenutačno preoblikovanje pitanja, ponovljene upite ili klik na gumb za ponovni pokušaj. Npr. ako primijetite da korisnici opetovano postavljaju isto pitanje, to je znak da agent ne radi kako se očekuje.

**Točnost:** Koliko često agent daje točne ili poželjne rezultate? Definicije točnosti razlikuju se (npr. točnost rješavanja problema, točnost dohvaćanja informacija, zadovoljstvo korisnika). Prvi je korak definirati kako izgleda uspjeh vašeg agenta. Točnost možete pratiti automatiziranim provjerama, rezultatima evaluacije ili oznakama dovršetka zadatka. Primjerice, označavanjem tragova kao „uspješno” ili „neuspješno”. 

**Automatizirane metrike evaluacije:** Možete postaviti i automatizirane evaluacije. Primjerice, možete upotrijebiti LLM za ocjenjivanje rezultata agenta, npr. je li koristan, točan ili nije. Postoji i nekoliko biblioteka otvorenog koda koje pomažu ocijeniti različite aspekte agenta. Npr. [RAGAS](https://docs.ragas.io/) za RAG agente ili [LLM Guard](https://github.com/protectai/llm-guard) za otkrivanje štetnog jezika ili ubrizgavanja upita. 

U praksi kombinacija ovih metrika daje najbolji uvid u stanje AI agenta. U ovom poglavlju [primjeru bilježnice](./code_samples/10-expense_claim-demo.ipynb)pokazat ćemo kako te metrike izgledaju na stvarnim primjerima, no najprije ćemo naučiti kako izgleda uobičajeni tijek evaluacije.

## Instrumentirajte agenta

Za prikupljanje podataka praćenja potrebno je instrumentirati kod. Cilj je instrumentirati kod agenta tako da emitira tragove i metrike koje platforma za opažljivost može prikupiti, obraditi i vizualizirati.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) postao je industrijski standard za opažljivost LLM-ova. Pruža skup API-ja, SDK-ova i alata za generiranje, prikupljanje i izvoz telemetrijskih podataka. 

Postoje brojne biblioteke za instrumentaciju koje obuhvaćaju postojeće okvire za agente i olakšavaju izvoz raspona OpenTelemetryja u alat za opažljivost. Microsoft Agent Framework izvorno se integrira s OpenTelemetryjem. U nastavku je primjer instrumentiranja agenta MAF-a:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ova [primjerna bilježnica](./code_samples/10-expense_claim-demo.ipynb) u ovom će poglavlju pokazati kako instrumentirati agenta MAF-a.

**Ručno stvaranje raspona:** Iako biblioteke za instrumentaciju pružaju dobru osnovu, često su potrebne detaljnije ili prilagođene informacije. Možete ručno stvarati raspone i dodavati prilagođenu logiku aplikacije. Još je važnije to što se automatski ili ručno stvorenim rasponima mogu dodati prilagođeni atributi (poznati i kao oznake ili metapodaci). Ti atributi mogu obuhvaćati podatke specifične za poslovanje, međurezultate izračuna ili kontekst koji bi mogao biti koristan za otklanjanje pogrešaka ili analizu, kao što su `user_id`, `session_id`, ili `model_version`.

Primjer ručnog stvaranja tragova i raspona pomoću [Langfuse Python SDK-a](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluacija agenata

Opažljivost nam pruža metrike, no evaluacija je postupak analize tih podataka (i provođenja testova) kako bi se utvrdilo koliko dobro AI agent radi i kako ga se može poboljšati. Drugim riječima, kada imate te tragove i metrike, kako ih upotrijebiti za procjenu agenta i donošenje odluka? 

Redovita je evaluacija važna jer su AI agenti često nedeterministični i mogu se mijenjati (zbog ažuriranja ili promjena u ponašanju modela) – bez evaluacije ne biste znali obavlja li vaš „pametni agent” doista dobro svoj posao ili mu se učinkovitost pogoršala.

Postoje dvije kategorije evaluacije AI agenata: **mrežna evaluacija** i **izvanmrežna evaluacija**. Obje su vrijedne i nadopunjuju se. Obično započinjemo izvanmrežnom evaluacijom jer je to nužan minimum prije uvođenja bilo kojeg agenta.

### Izvanmrežna evaluacija

![Stavke skupa podataka u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

To podrazumijeva evaluaciju agenta u kontroliranom okruženju, obično pomoću testnih skupova podataka, a ne upita stvarnih korisnika. Upotrebljavate odabrane skupove podataka za koje znate očekivani rezultat ili ispravno ponašanje, a zatim na njima pokrećete agenta. 

Primjerice, ako ste izradili agenta za tekstualne matematičke zadatke, mogli biste imati [testni skup podataka](https://huggingface.co/datasets/openai/gsm8k) sa 100 zadataka s poznatim odgovorima. Izvanmrežna se evaluacija često provodi tijekom razvoja (i može biti dio CI/CD cjevovoda) radi provjere poboljšanja ili sprječavanja regresija. Prednost je u tome što je **ponovljiva i omogućuje dobivanje jasnih metrika točnosti jer imate referentne točne odgovore**. Možete i simulirati korisničke upite te usporediti odgovore agenta s idealnim odgovorima ili upotrijebiti automatizirane metrike opisane iznad. 

Ključni je izazov izvanmrežne evaluacije osigurati da je testni skup podataka sveobuhvatan i relevantan – agent može dobro raditi na fiksnom testnom skupu, ali se u produkciji susresti s posve drukčijim upitima. Stoga biste testne skupove trebali redovito ažurirati novim rubnim slučajevima i primjerima koji odražavaju stvarne scenarije. Korisna je kombinacija malih skupova za „brze provjere” i većih evaluacijskih skupova: mali skupovi za brze provjere, a veći za šire metrike učinkovitosti.

### Mrežna evaluacija 

![Pregled metrika opažljivosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

To se odnosi na evaluaciju agenta u stvarnom okruženju, odnosno tijekom stvarne upotrebe u produkciji. Mrežna evaluacija obuhvaća praćenje učinkovitosti agenta u stvarnim interakcijama s korisnicima i kontinuiranu analizu ishoda. 

Primjerice, mogli biste pratiti stope uspjeha, ocjene zadovoljstva korisnika ili druge metrike u prometu uživo. Prednost je mrežne evaluacije u tome što **obuhvaća i ono što možda ne biste predvidjeli u laboratorijskim uvjetima** – s vremenom možete uočiti promjenu ponašanja modela (ako se učinkovitost agenta smanjuje zbog promjena obrazaca ulaznih podataka) i otkriti neočekivane upite ili situacije kojih nije bilo u testnim podacima. Tako dobivate stvarnu sliku ponašanja agenta u praksi. 

Mrežna evaluacija često uključuje prikupljanje neizravnih i izričitih povratnih informacija korisnika, kao što je opisano, a moguće je i provoditi testove u sjeni ili A/B testove (u kojima se nova verzija agenta izvodi usporedno sa starom). Izazov je u tome što može biti teško dobiti pouzdane oznake ili ocjene za interakcije uživo – možda ćete se morati osloniti na povratne informacije korisnika ili nizvodne metrike (primjerice je li korisnik kliknuo rezultat). 

### Kombiniranje obaju pristupa

Mrežna i izvanmrežna evaluacija međusobno se ne isključuju; one se izvrsno nadopunjuju. Uvidi iz mrežnog praćenja (npr. nove vrste korisničkih upita na koje agent loše odgovara) mogu se upotrijebiti za proširivanje i poboljšanje izvanmrežnih testnih skupova podataka. S druge strane, agente koji dobro prolaze izvanmrežne testove možete s većim pouzdanjem uvesti u produkciju i pratiti na mreži. 

Zapravo, mnogi timovi primjenjuju petlju: 

_izvanmrežna evaluacija –> uvođenje –> mrežno praćenje –> prikupljanje novih slučajeva neuspjeha –> dodavanje u izvanmrežni skup podataka –> dorada agenta –> ponavljanje_.

## Uobičajeni problemi

Pri uvođenju AI agenata u produkciju možete naići na razne izazove. U nastavku su navedeni neki uobičajeni problemi i moguća rješenja:

| **Problem**    | **Moguće rješenje**   |
| ------------- | ------------------ |
| AI agent ne izvršava zadatke dosljedno | - Doradite upit zadan AI agentu; jasno navedite ciljeve.<br>- Utvrdite mogu li podjela zadataka na podzadatke i njihova obrada pomoću više agenata pomoći. |
| AI agent upada u beskonačne petlje  | - Jasno definirajte uvjete zaustavljanja kako bi agent znao kada prekinuti postupak.<br>- Za složene zadatke koji zahtijevaju zaključivanje i planiranje upotrijebite veći model specijaliziran za zadatke zaključivanja. |
| Pozivi alata AI agenta ne rade dobro   | - Ispitajte i provjerite izlaz alata izvan sustava agenta.<br>- Doradite definirane parametre, upite i nazive alata.  |
| Sustav s više agenata ne radi dosljedno | - Doradite upite za svakog agenta kako bi bili specifični i međusobno različiti.<br>- Izradite hijerarhijski sustav s agentom za „usmjeravanje” ili upravljačkim agentom koji određuje koji je agent prikladan. |

Mnogi od tih problema mogu se učinkovitije prepoznati uz primjenu opažljivosti. Traces i metrike o kojima smo govorili pomažu precizno odrediti gdje se u tijeku rada agenta pojavljuju problemi, čime se otklanjanje pogrešaka i optimizacija znatno olakšavaju.

## Upravljanje troškovima

Evo nekoliko strategija za upravljanje troškovima uvođenja AI agenata u produkciju:

**Korištenje manjih modela:** Mali jezični modeli (SLMs) mogu dobro funkcionirati u određenim slučajevima upotrebe agentskih sustava i znatno smanjiti troškove. Kao što je ranije spomenuto, izrada sustava za evaluaciju radi određivanja i usporedbe performansi s većim modelima najbolji je način da se utvrdi koliko će se SLM dobro pokazati u vašem slučaju upotrebe. Razmotrite korištenje SLM-ova za jednostavnije zadatke kao što su klasifikacija namjere ili izdvajanje parametara, a veće modele ostavite za složeno zaključivanje.

**Korištenje modela usmjerivača:** Slična je strategija koristiti raznolik skup modela različitih veličina. Možete koristiti LLM/SLM ili funkciju bez poslužitelja za usmjeravanje zahtjeva prema njihovoj složenosti do najprikladnijih modela. To će također pomoći u smanjenju troškova uz očuvanje performansi za odgovarajuće zadatke. Primjerice, jednostavne upite usmjerite manjim i bržim modelima, a skupe velike modele koristite samo za zadatke složenog zaključivanja.

**Predmemoriranje odgovora:** Prepoznavanje čestih zahtjeva i zadataka te davanje odgovora prije nego što prođu kroz vaš agentski sustav dobar je način za smanjenje broja sličnih zahtjeva. Možete čak implementirati tijek rada za prepoznavanje sličnosti zahtjeva s onima u predmemoriji pomoću jednostavnijih modela umjetne inteligencije. Ta strategija može znatno smanjiti troškove za često postavljana pitanja ili uobičajene tijekove rada.

## Pogledajmo kako to funkcionira u praksi

Da biste pokrenuli [bilježnicu za evaluaciju u Foundryju](./code_samples/10-python-agent-framework.ipynb), dovršite [postavljanje tečaja](../00-course-setup/README.md#verify-your-setup). Njezin evaluator koristi istu implementaciju modela i ne zahtijeva vanjsku uslugu telemetrije.

U [primjeru bilježnice u ovom odjeljku](./code_samples/10-expense_claim-demo.ipynb)vidjet ćemo primjere upotrebe alata za observabilnost za praćenje i evaluaciju našeg agenta.


### Imate još pitanja o AI agentima u produkciji?

Pridružite se [poslužitelju Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Spremni za isporuku?

Sada znate kako pratiti agenta pomoću tragova, raspona i metrika te kako ga evaluirati izvanmrežno i na mreži. Te se ideje nadograđuju u kasnijim lekcijama, uključujući 16. lekciju o implementaciji u velikom opsegu. Za zaseban cjelovit tečaj koji objedinjuje prakse za produkciju na jednom agentu istražite:

**[Izrada AI agenata od nule do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** osmišljen je tako da ga prolazite redom, koristeći jedan primjer: agenta **za uvođenje razvojnih programera**. Taj agent prolazi cijeli životni ciklus:

- **Dizajnirajte**, zatim **izradite** uz Microsoft Agent Framework.
- **Evaluirajte** u Microsoft Foundryju, primjenjujući ideje iz ove lekcije o izvanmrežnoj evaluaciji i evaluaciji na mreži.
- **Implementirajte** ga kao hostiranog agenta i pripremite za produkciju: upravljanje, memorija, skup alata putem MCP-a i A2A.

Iako ovaj tečaj uvodi koncepte produkcije kroz više lekcija, Zero To Production objedinjuje ih u cjelovito putovanje s jednim agentom.

## Prethodna lekcija

[Obrazac dizajna metakognicije](../09-metacognition/README.md)

## Sljedeća lekcija

[Agentski protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->