# AI agenti u produkciji: observabilnost i evaluacija

[![AI agenti u produkciji](../../../translated_images/hr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kako AI agenti prelaze iz eksperimentalnih prototipova u primjene u stvarnom svijetu, sposobnost razumijevanja njihova ponašanja, praćenja njihove uspješnosti i sustavne evaluacije njihovih rezultata postaje važna.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako/razumjeti:
- Osnovne koncepte observabilnosti i evaluacije agenata
- Tehnike za poboljšanje uspješnosti, troškova i učinkovitosti agenata
- Što i kako sustavno evaluirati kod svojih AI agenata
- Kako kontrolirati troškove pri uvođenju AI agenata u produkciju
- Kako instrumentirati agente izrađene pomoću Microsoft Agent Frameworka

Cilj je pružiti vam znanje potrebno da svoje agente „crne kutije” pretvorite u transparentne sustave kojima se može upravljati i na koje se možete osloniti.

_**Napomena:** Važno je u produkciju uvesti sigurne i pouzdane AI agente. Pogledajte i lekciju [Izrada pouzdanih AI agenata](../06-building-trustworthy-agents/README.md) .._

## Tragovi i odsječci

Alati za observabilnost kao što su [Langfuse](https://langfuse.com/) ili [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) obično prikazuju izvođenja agenata kao tragove i odsječke.

- **Trag** predstavlja cijeli zadatak agenta, od početka do kraja (primjerice obradu korisničkog upita).
- **Odsječci** pojedinačni su koraci unutar traga (primjerice poziv jezičnog modela ili dohvaćanje podataka).

![Stablo tragova u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observabilnosti, AI agent može djelovati kao „crna kutija” – njegovo unutarnje stanje i zaključivanje nisu vidljivi, pa je teško dijagnosticirati probleme ili optimizirati uspješnost. Uz observabilnost, agenti postaju „staklene kutije” koje pružaju transparentnost ključnu za izgradnju povjerenja i osiguravanje njihova rada prema očekivanjima. 

## Zašto je observabilnost važna u produkcijskim okruženjima

Uvođenje AI agenata u produkcijska okruženja donosi nove izazove i zahtjeve. Observabilnost više nije nešto što je „lijepo imati”, već ključna mogućnost:

*   **Otklanjanje pogrešaka i analiza uzroka**: Kada agent zakaže ili proizvede neočekivan rezultat, alati za observabilnost pružaju tragove potrebne za utvrđivanje izvora pogreške. To je osobito važno kod složenih agenata koji mogu uključivati više poziva LLM-u, interakcije s alatima i uvjetnu logiku.
*   **Upravljanje latencijom i troškovima**: AI agenti često se oslanjaju na LLM-ove i druge vanjske API-je čija se upotreba naplaćuje po tokenu ili pozivu. Observabilnost omogućuje precizno praćenje tih poziva i pomaže u prepoznavanju operacija koje su prespore ili preskupe. Timovi tako mogu optimizirati upite, odabrati učinkovitije modele ili redizajnirati tijekove rada kako bi upravljali operativnim troškovima i osigurali dobro korisničko iskustvo.
*   **Povjerenje, sigurnost i usklađenost**: U mnogim je primjenama važno osigurati da se agenti ponašaju sigurno i etično. Observabilnost pruža revizijski trag radnji i odluka agenta. Njime se mogu otkriti i ublažiti problemi poput ubrizgavanja upita, generiranja štetnog sadržaja ili neprimjerenog rukovanja osobnim podacima (PII). Primjerice, možete pregledati tragove kako biste razumjeli zašto je agent dao određeni odgovor ili upotrijebio određeni alat.
*   **Kontinuirani ciklusi poboljšanja**: Podaci o observabilnosti temelj su iterativnog procesa razvoja. Praćenjem rada agenata u stvarnom svijetu timovi mogu utvrditi što treba poboljšati, prikupiti podatke za fino ugađanje modela i provjeriti učinak promjena. Tako nastaje povratna sprega u kojoj uvidi iz produkcije, dobiveni mrežnom evaluacijom, usmjeravaju izvanmrežno eksperimentiranje i doradu, što postupno poboljšava uspješnost agenata.

## Ključne metrike za praćenje

Za praćenje i razumijevanje ponašanja agenata potrebno je pratiti niz metrika i signala. Konkretne metrike mogu se razlikovati ovisno o namjeni agenta, no neke su važne u svim slučajevima.

U nastavku su neke od najčešćih metrika koje prate alati za observabilnost:

**Latencija:** Koliko brzo agent odgovara? Dugo čekanje negativno utječe na korisničko iskustvo. Latenciju zadataka i pojedinačnih koraka trebali biste mjeriti praćenjem izvođenja agenata. Primjerice, ako agentu treba 20 sekundi za sve pozive modelu, možete ga ubrzati upotrebom bržeg modela ili paralelnim pokretanjem poziva modelu.

**Troškovi:** Koliki je trošak po izvođenju agenta? Pozivi LLM-ovima koje agenti upotrebljavaju naplaćuju se po tokenu, a naplaćuje se i upotreba vanjskih API-ja. Česta upotreba alata ili višestruki upiti mogu brzo povećati troškove. Primjerice, ako agent pet puta pozove LLM radi neznatnog poboljšanja kvalitete, trebali biste procijeniti je li taj trošak opravdan ili možete smanjiti broj poziva odnosno upotrijebiti jeftiniji model. Praćenje u stvarnom vremenu može pomoći i u otkrivanju neočekivanih skokova (npr. pogrešaka koje uzrokuju prekomjerno ponavljanje API poziva).

**Pogreške zahtjeva:** Koliko zahtjeva agent nije uspio obraditi? To može obuhvaćati pogreške API-ja ili neuspjele pozive alata. Kako biste agenta učinili otpornijim na takve pogreške u produkciji, možete postaviti zamjenske mogućnosti ili ponovne pokušaje. Primjerice, ako pružatelj LLM-a A nije dostupan, kao zamjenu upotrijebite pružatelja LLM-a B.

**Povratne informacije korisnika:** Izravne korisničke evaluacije pružaju vrijedne uvide. One mogu obuhvaćati izričite ocjene (👍palac gore/👎palac dolje, ⭐ocjene od 1 do 5 zvjezdica) ili tekstualne komentare. Dosljedno negativne povratne informacije trebale bi vas upozoriti jer su znak da agent ne radi prema očekivanjima. 

**Neizravne povratne informacije korisnika:** Ponašanje korisnika pruža neizravne povratne informacije čak i bez izričitih ocjena. To može uključivati trenutačno preoblikovanje pitanja, ponovljene upite ili klik na gumb za ponovni pokušaj. Primjerice, ako primijetite da korisnici opetovano postavljaju isto pitanje, to je znak da agent ne radi prema očekivanjima.

**Točnost:** Koliko često agent daje točne ili poželjne rezultate? Definicije točnosti razlikuju se (npr. točnost rješavanja problema, točnost dohvaćanja informacija, zadovoljstvo korisnika). Prvi je korak definirati kako izgleda uspjeh vašeg agenta. Točnost možete pratiti automatiziranim provjerama, evaluacijskim ocjenama ili oznakama dovršenosti zadatka. Primjerice, tragove možete označiti kao „uspješne” ili „neuspješne”. 

**Automatizirane evaluacijske metrike:** Možete postaviti i automatizirane evaluacije. Primjerice, LLM-om možete ocijeniti rezultat agenta, npr. je li koristan i točan. Postoji i nekoliko biblioteka otvorenog koda koje pomažu u ocjenjivanju različitih aspekata agenta. Npr. [RAGAS](https://docs.ragas.io/) za RAG agente ili [LLM Guard](https://github.com/protectai/llm-guard) za otkrivanje štetnog jezika ili ubrizgavanja upita. 

U praksi se kombinacijom ovih metrika najbolje procjenjuje stanje AI agenta. U ovom poglavlju [primjeru bilježnice](./code_samples/10-expense_claim-demo.ipynb), pokazat ćemo kako te metrike izgledaju na konkretnim primjerima, no najprije ćemo naučiti kako izgleda tipičan evaluacijski tijek rada.

## Instrumentiranje agenta

Za prikupljanje podataka o praćenju morat ćete instrumentirati svoj kod. Cilj je instrumentirati kod agenta tako da generira tragove i metrike koje platforma za observabilnost može prikupiti, obraditi i vizualizirati.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) postao je industrijski standard za observabilnost LLM-ova. Pruža skup API-ja, SDK-ova i alata za generiranje, prikupljanje i izvoz telemetrijskih podataka. 

Postoje brojne biblioteke za instrumentiranje koje obuhvaćaju postojeće okvire za agente i olakšavaju izvoz odsječaka OpenTelemetryja u alat za observabilnost. Microsoft Agent Framework izvorno je integriran s OpenTelemetryjem. U nastavku je primjer instrumentiranja agenta MAF-a:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

U [primjeru bilježnice](./code_samples/10-expense_claim-demo.ipynb) u ovom poglavlju pokazat ćemo kako instrumentirati agenta MAF-a.

**Ručno stvaranje odsječaka:** Biblioteke za instrumentiranje pružaju dobru osnovu, no često su potrebne detaljnije ili prilagođene informacije. Odsječke možete stvarati ručno kako biste dodali prilagođenu logiku aplikacije. Što je još važnije, automatski ili ručno stvorenim odsječcima možete dodati prilagođene atribute (poznate i kao oznake ili metapodaci). Ti atributi mogu obuhvaćati podatke specifične za poslovanje, međurezultate izračuna ili kontekst koji bi mogao biti koristan za otklanjanje pogrešaka ili analizu, kao što su `user_id`, `session_id`, ili `model_version`.

Primjer ručnog stvaranja tragova i odsječaka pomoću [Langfuse Python SDK-a](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluacija agenata

Observabilnost nam daje metrike, a evaluacija je postupak analize tih podataka (i provođenja testova) kako bi se utvrdilo koliko dobro AI agent radi i kako ga se može poboljšati. Drugim riječima, nakon što prikupite tragove i metrike, kako ih upotrebljavate za procjenu agenta i donošenje odluka? 

Redovita je evaluacija važna jer AI agenti često nisu deterministički i mogu se mijenjati (zbog ažuriranja ili promjena u ponašanju modela) – bez evaluacije ne biste znali obavlja li vaš „pametni agent” doista dobro svoj posao ili mu se uspješnost pogoršala.

Postoje dvije kategorije evaluacije AI agenata: **mrežna evaluacija** i **izvanmrežna evaluacija**. Obje su korisne i međusobno se nadopunjuju. Obično počinjemo izvanmrežnom evaluacijom jer je to nužan minimum prije uvođenja bilo kojeg agenta.

### Izvanmrežna evaluacija

![Stavke skupa podataka u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ona obuhvaća evaluaciju agenta u kontroliranom okruženju, obično pomoću testnih skupova podataka, a ne stvarnih korisničkih upita. Upotrebljavate pomno odabrane skupove podataka za koje znate očekivani rezultat ili ispravno ponašanje, a zatim na njima pokrećete agenta. 

Primjerice, ako ste izradili agenta za matematičke tekstualne zadatke, mogli biste imati [testni skup podataka](https://huggingface.co/datasets/openai/gsm8k) sa 100 zadataka s poznatim odgovorima. Izvanmrežna evaluacija često se provodi tijekom razvoja (i može biti dio/CI/CD cjevovoda) za provjeru poboljšanja ili sprječavanje regresija. Prednost je u tome što je **ponovljiva te omogućuje dobivanje jasnih metrika točnosti jer su poznate točne vrijednosti**. Možete i simulirati korisničke upite te usporediti odgovore agenta s idealnim odgovorima ili upotrijebiti gore opisane automatizirane metrike. 

Glavni je izazov izvanmrežne evaluacije osigurati da je testni skup podataka sveobuhvatan i da ostane relevantan – agent može dobro raditi na fiksnom testnom skupu, ali u produkciji naići na sasvim drukčije upite. Zato biste testne skupove trebali redovito ažurirati novim rubnim slučajevima i primjerima koji odražavaju situacije iz stvarnog svijeta. Korisna je kombinacija malih skupova za „brze provjere” i većih evaluacijskih skupova: manji skupovi za brze provjere, a veći za širu procjenu uspješnosti.

### Mrežna evaluacija 

![Pregled metrika observabilnosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Odnosi se na evaluaciju agenta u aktivnom okruženju iz stvarnog svijeta, odnosno tijekom njegove stvarne upotrebe u produkciji. Mrežna evaluacija uključuje praćenje uspješnosti agenta u stvarnim interakcijama s korisnicima i neprekidnu analizu rezultata. 

Primjerice, možete pratiti stope uspješnosti, ocjene zadovoljstva korisnika ili druge metrike na stvarnom prometu. Prednost je mrežne evaluacije u tome što **obuhvaća i ono što možda ne biste predvidjeli u laboratorijskom okruženju** – možete uočiti kako se model s vremenom mijenja (ako se učinkovitost agenta pogorša zbog promjena u obrascima ulaznih podataka) i otkriti neočekivane upite ili situacije koje nisu bile obuhvaćene testnim podacima. Tako dobivate stvarnu sliku ponašanja agenta u praksi. 

Mrežna evaluacija često uključuje prikupljanje neizravnih i izričitih povratnih informacija korisnika, kao što je prethodno opisano, a možda i provođenje testiranja u sjeni ili A/B testiranja (u kojima se nova verzija agenta pokreće usporedno sa starom). Izazov je u tome što može biti teško dobiti pouzdane oznake ili ocjene za interakcije uživo – možda ćete se morati osloniti na povratne informacije korisnika ili metrike daljnjih koraka (primjerice, je li korisnik kliknuo rezultat). 

### Kombiniranje obaju pristupa

Mrežne i izvanmrežne evaluacije nisu međusobno isključive; one se uvelike nadopunjuju. Uvidi dobiveni mrežnim praćenjem (npr. nove vrste korisničkih upita na koje agent loše odgovara) mogu se upotrijebiti za proširenje i poboljšanje izvanmrežnih testnih skupova podataka. S druge strane, agente koji dobro prolaze izvanmrežne testove možemo s više pouzdanja uvesti u produkciju i pratiti na mreži. 

Zapravo, mnogi timovi primjenjuju ciklus: 

_izvanmrežna evaluacija –> uvođenje –> mrežno praćenje –> prikupljanje novih slučajeva neuspjeha –> dodavanje u izvanmrežni skup podataka –> dorada agenta –> ponavljanje_.

## Česti problemi

Pri uvođenju AI agenata u produkciju možete naići na razne izazove. U nastavku su navedeni neki česti problemi i moguća rješenja:

| **Problem**    | **Moguće rješenje**   |
| ------------- | ------------------ |
| AI agent ne obavlja zadatke dosljedno | - Doradite upit zadan AI agentu; jasno navedite ciljeve.<br>- Utvrdite može li podjela zadataka na podzadatke i njihova raspodjela među više agenata biti od pomoći. |
| AI agent ulazi u neprekidne petlje  | - Jasno odredite uvjete završetka kako bi agent znao kada treba zaustaviti proces.<br>- Za složene zadatke koji zahtijevaju zaključivanje i planiranje upotrijebite veći model specijaliziran za zadatke zaključivanja. |
| Pozivi alata AI agenta ne rade dobro   | - Testirajte i provjerite izlaz alata izvan sustava agenta.<br>- Doradite definirane parametre, upite i nazive alata.  |
| Sustav s više agenata ne radi dosljedno | - Doradite upite zadane svakom agentu kako bi bili specifični i međusobno različiti.<br>- Izgradite hijerarhijski sustav s agentom za usmjeravanje ili upravljanje koji određuje koji je agent pravi izbor. |

Mnoge od ovih problema lakše je prepoznati kada je uspostavljena observabilnost. Tragovi i metrike o kojima smo ranije govorili pomažu precizno utvrditi gdje u tijeku rada agenta nastaju problemi, čime se otklanjanje pogrešaka i optimizacija znatno pojednostavljuju.

## Upravljanje troškovima

Evo nekoliko strategija za upravljanje troškovima uvođenja AI agenata u produkciju:

**Korištenje manjih modela:** Mali jezični modeli (SLM-ovi) mogu dobro funkcionirati u određenim agentnim slučajevima upotrebe i znatno smanjiti troškove. Kao što je ranije spomenuto, izrada sustava za evaluaciju kojim se utvrđuju i uspoređuju rezultati s većim modelima najbolji je način da shvatite koliko će se dobro SLM pokazati u vašem slučaju upotrebe. Razmislite o korištenju SLM-ova za jednostavnije zadatke poput klasifikacije namjera ili izdvajanja parametara, a veće modele sačuvajte za složeno zaključivanje.

**Korištenje modela usmjerivača:** Slična je strategija koristiti razne modele i veličine. Možete upotrijebiti LLM/SLM ili funkciju bez poslužitelja za usmjeravanje zahtjeva prema složenosti do najprikladnijih modela. To će također pomoći u smanjenju troškova, a pritom osigurati dobre rezultate za odgovarajuće zadatke. Primjerice, jednostavne upite usmjerite manjim i bržim modelima, a skupe velike modele koristite samo za složene zadatke zaključivanja.

**Predmemoriranje odgovora:** Prepoznavanje čestih zahtjeva i zadataka te pružanje odgovora prije nego što prođu kroz vaš agentni sustav dobar je način za smanjenje broja sličnih zahtjeva. Možete čak implementirati tijek rada za utvrđivanje sličnosti zahtjeva s onima u predmemoriji, koristeći jednostavnije modele umjetne inteligencije. Ova strategija može znatno smanjiti troškove za često postavljana pitanja ili uobičajene tijekove rada.

## Pogledajmo kako to funkcionira u praksi

Da biste pokrenuli [bilježnicu za evaluaciju Foundry](./code_samples/10-python-agent-framework.ipynb), dovršite [postavljanje tečaja](../00-course-setup/README.md#verify-your-setup). Evaluator koristi istu implementaciju modela i ne zahtijeva vanjsku uslugu telemetrije.

U [primjeru bilježnice u ovom odjeljku](./code_samples/10-expense_claim-demo.ipynb), vidjet ćemo primjere korištenja alata za opažljivost za praćenje i evaluaciju našeg agenta.


### Imate još pitanja o agentima umjetne inteligencije u produkciji?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Spremni za isporuku?

Sada znate kako opažati agenta pomoću tragova, raspona i metrika te kako ga evaluirati izvanmrežno i na mreži. Te se ideje nadovezuju jedna na drugu u kasnijim lekcijama, uključujući 16. lekciju o implementaciji u velikom opsegu. Za zaseban cjelovit tečaj koji objedinjuje produkcijske prakse na jednom agentu istražite:

**[Izrada agenata umjetne inteligencije od nule do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** osmišljen je tako da se prati redom, koristeći jedan primjer: agenta za **uvođenje razvojnih programera**. Taj agent prolazi kroz cijeli životni ciklus:

- **Dizajn**, zatim **izrada** pomoću Microsoft Agent Frameworka.
- **Evaluacija** u Microsoft Foundryju, uz primjenu ideja o izvanmrežnoj i mrežnoj evaluaciji iz ove lekcije.
- **Implementacija** kao hostiranog agenta i priprema za produkciju: upravljanje, memorija, skup alata putem MCP-a i A2A.

Ovaj tečaj predstavlja produkcijske koncepte kroz više lekcija, a tečaj Od nule do produkcije objedinjuje ih u cjelovito putovanje s jednim agentom.

## Prethodna lekcija

[Obrazac dizajna metakognicije](../09-metacognition/README.md)

## Sljedeća lekcija

[Agentni protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->