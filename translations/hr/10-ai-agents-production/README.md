# AI agenti u produkciji: vidljivost i evaluacija

[![AI agenti u produkciji](../../../translated_images/hr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kako se AI agenti razvijaju od eksperimentalnih prototipova do aplikacija u stvarnom svijetu, važno je moći razumjeti njihovo ponašanje, pratiti njihovu učinkovitost i sustavno procjenjivati njihove rezultate.

## Ciljevi učenja

Nakon što završite ovu lekciju, znat ćete kako/razumjeti:
- Osnovne koncepte vidljivosti i evaluacije agenata
- Tehnike za poboljšanje učinkovitosti, troškova i djelotvornosti agenata
- Što i kako sustavno procjenjivati kod AI agenata
- Kako kontrolirati troškove pri uvođenju AI agenata u produkciju
- Kako instrumentirati agente izrađene pomoću Microsoft Agent Frameworka

Cilj je opremiti vas znanjem potrebnim da svoje agente „crne kutije” pretvorite u transparentne, upravljive i pouzdane sustave.

_**Napomena:** Važno je uvesti sigurne i pouzdane AI agente. Pogledajte i lekciju [Izrada pouzdanih AI agenata](../06-building-trustworthy-agents/README.md)._

## Tragovi i rasponi

Alati za vidljivost, kao što su [Langfuse](https://langfuse.com/) ili [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), obično prikazuju izvođenja agenata kao tragove i raspone.

- **Trag** predstavlja cjelokupni zadatak agenta od početka do kraja (kao što je obrada korisničkog upita).
- **Rasponi** su pojedinačni koraci unutar traga (kao što je pozivanje jezičnog modela ili dohvaćanje podataka).

![Stablo tragova u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez vidljivosti AI agent može djelovati kao „crna kutija” – njegovo unutarnje stanje i zaključivanje nisu transparentni, što otežava dijagnosticiranje problema ili optimizaciju učinkovitosti. Uz vidljivost, agenti postaju „staklene kutije” koje pružaju transparentnost ključnu za izgradnju povjerenja i osiguravanje da rade kako je predviđeno. 

## Zašto je vidljivost važna u produkcijskim okruženjima

Uvođenje AI agenata u produkcijska okruženja donosi novi skup izazova i zahtjeva. Vidljivost više nije nešto što je „lijepo imati”, već ključna mogućnost:

*   **Otklanjanje pogrešaka i analiza temeljnog uzroka**: Ako agent zakaže ili proizvede neočekivani rezultat, alati za vidljivost pružaju tragove potrebne za utvrđivanje izvora pogreške. To je posebno važno kod složenih agenata koji mogu uključivati višestruke pozive LLM-ova, interakcije s alatima i uvjetnu logiku.
*   **Upravljanje latencijom i troškovima**: AI agenti često se oslanjaju na LLM-ove i druge vanjske API-je koji se naplaćuju po tokenu ili pozivu. Vidljivost omogućuje precizno praćenje tih poziva, što pomaže u prepoznavanju operacija koje su prespore ili preskupe. To timovima omogućuje optimizaciju upita, odabir učinkovitijih modela ili redizajn tijekova rada radi upravljanja operativnim troškovima i osiguravanja dobrog korisničkog iskustva.
*   **Povjerenje, sigurnost i usklađenost**: U mnogim je aplikacijama važno osigurati da se agenti ponašaju sigurno i etično. Vidljivost pruža revizijski trag radnji i odluka agenta. To se može koristiti za otkrivanje i ublažavanje problema kao što su ubrizgavanje upita, generiranje štetnog sadržaja ili nepropisno rukovanje osobnim podacima koji otkrivaju identitet (PII). Primjerice, možete pregledati tragove da biste razumjeli zašto je agent dao određeni odgovor ili upotrijebio određeni alat.
*   **Kontinuirani ciklusi poboljšanja**: Podaci o vidljivosti temelj su iterativnog razvojnog procesa. Praćenjem rada agenata u stvarnom svijetu timovi mogu prepoznati područja za poboljšanje, prikupiti podatke za fino podešavanje modela i potvrditi učinak promjena. Time se stvara povratna petlja u kojoj uvidi iz produkcije dobiveni mrežnom evaluacijom usmjeravaju eksperimentiranje i doradu izvan mreže, što postupno poboljšava rad agenata.

## Ključne metrike koje treba pratiti

Da biste pratili i razumjeli ponašanje agenata, trebali biste pratiti niz metrika i signala. Konkretne metrike mogu se razlikovati ovisno o namjeni agenta, no neke su univerzalno važne.

Evo nekih od najčešćih metrika koje prate alati za vidljivost:

**Latencija:** Koliko brzo agent odgovara? Duga čekanja negativno utječu na korisničko iskustvo. Trebali biste mjeriti latenciju zadataka i pojedinačnih koraka praćenjem izvođenja agenata. Primjerice, agent koji za sve pozive modela treba 20 sekundi mogao bi se ubrzati upotrebom bržeg modela ili paralelnim izvođenjem poziva modela.

**Troškovi:** Koliki je trošak jednog izvođenja agenta? AI agenti se oslanjaju na pozive LLM-ova koji se naplaćuju po tokenu ili na vanjske API-je. Česta upotreba alata ili višestruki upiti mogu brzo povećati troškove. Primjerice, ako agent pet puta pozove LLM radi tek neznatnog poboljšanja kvalitete, morate procijeniti je li trošak opravdan ili biste mogli smanjiti broj poziva ili upotrijebiti jeftiniji model. Praćenje u stvarnom vremenu može pomoći i u prepoznavanju neočekivanih porasta (npr. pogrešaka koje uzrokuju prekomjerne petlje API poziva).

**Pogreške zahtjeva:** Koliko je zahtjeva agentu neuspješno obradio? To može uključivati pogreške API-ja ili neuspjele pozive alata. Da biste agenta u produkciji učinili otpornijim na njih, možete postaviti zamjenske mogućnosti ili ponovne pokušaje. Npr. ako pružatelj LLM-a A ne radi, kao zamjenu možete upotrijebiti pružatelja LLM-a B.

**Povratne informacije korisnika:** Izravne evaluacije korisnika pružaju vrijedne uvide. To može uključivati izričite ocjene (👍palac gore/👎dolje, ⭐1–5 zvjezdica) ili tekstualne komentare. Dosljedne negativne povratne informacije trebale bi vas upozoriti jer su znak da agent ne radi kako se očekuje. 

**Implicitne povratne informacije korisnika:** Ponašanje korisnika pruža neizravne povratne informacije čak i bez izričitih ocjena. To može uključivati trenutačno preoblikovanje pitanja, ponavljanje upita ili klik na gumb za ponovni pokušaj. Npr. ako primijetite da korisnici opetovano postavljaju isto pitanje, to je znak da agent ne radi kako se očekuje.

**Točnost:** Koliko često agent daje točne ili poželjne rezultate? Definicije točnosti razlikuju se (npr. točnost rješavanja problema, točnost dohvaćanja informacija, zadovoljstvo korisnika). Prvi je korak definirati kako izgleda uspjeh za vašeg agenta. Točnost možete pratiti automatskim provjerama, rezultatima evaluacije ili oznakama dovršetka zadatka. Primjerice, označavanjem tragova kao „uspjelo” ili „nije uspjelo”. 

**Automatizirane metrike evaluacije:** Možete postaviti i automatizirane evaluacije. Primjerice, možete upotrijebiti LLM za ocjenjivanje izlaza agenta, npr. je li koristan, točan ili nije. Postoji i nekoliko biblioteka otvorenog koda koje pomažu u ocjenjivanju različitih aspekata agenta. Npr. [RAGAS](https://docs.ragas.io/) za RAG agente ili [LLM Guard](https://github.com/protectai/llm-guard) za otkrivanje štetnog jezika ili ubrizgavanja upita. 

U praksi, kombinacija tih metrika najbolje obuhvaća stanje AI agenta. U [primjeru bilježnice](./code_samples/10-expense_claim-demo.ipynb) iz ovog poglavlja pokazat ćemo vam kako te metrike izgledaju na stvarnim primjerima, no najprije ćemo naučiti kako izgleda uobičajeni tijek evaluacije.

## Instrumentirajte svojeg agenta

Da biste prikupili podatke za praćenje, morat ćete instrumentirati svoj kod. Cilj je instrumentirati kod agenta tako da emitira tragove i metrike koje platforma za vidljivost može prikupiti, obraditi i vizualizirati.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) postao je industrijski standard za vidljivost LLM-ova. Nudi skup API-ja, SDK-ova i alata za generiranje, prikupljanje i izvoz telemetrijskih podataka. 

Postoji mnogo biblioteka za instrumentaciju koje obuhvaćaju postojeće okvire za agente i olakšavaju izvoz raspona OpenTelemetryja u alat za vidljivost. Microsoft Agent Framework izvorno se integrira s OpenTelemetryjem. U nastavku je primjer instrumentiranja agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Primjer bilježnice](./code_samples/10-expense_claim-demo.ipynb) u ovom poglavlju prikazat će kako instrumentirati agenta MAF.

**Ručno stvaranje raspona:** Iako biblioteke za instrumentaciju pružaju dobru osnovu, često su potrebne detaljnije ili prilagođene informacije. Možete ručno stvoriti raspone i dodati prilagođenu logiku aplikacije. Što je još važnije, njima možete obogatiti automatski ili ručno stvorene raspone prilagođenim atributima (poznatima i kao oznake ili metapodaci). Ti atributi mogu uključivati podatke specifične za poslovanje, posredne izračune ili bilo kakav kontekst koristan za otklanjanje pogrešaka ili analizu, kao što su `user_id`, `session_id` ili `model_version`.

Primjer ručnog stvaranja tragova i raspona pomoću [Langfuse Python SDK-a](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluacija agenta

Vidljivost nam daje metrike, a evaluacija je postupak analize tih podataka (i provođenja testova) kako bi se utvrdila uspješnost AI agenta i načini na koje se može poboljšati. Drugim riječima, kad imate te tragove i metrike, kako ćete ih upotrijebiti za procjenu agenta i donošenje odluka? 

Redovita je evaluacija važna jer AI agenti često nisu deterministički i mogu se mijenjati (zbog ažuriranja ili promjene ponašanja modela) – bez evaluacije ne biste znali obavlja li vaš „pametni agent” zaista dobro svoj posao ili mu se učinkovitost pogoršala.

Postoje dvije kategorije evaluacije AI agenata: **mrežna evaluacija** i **evaluacija izvan mreže**. Obje su korisne i međusobno se nadopunjuju. Obično započinjemo evaluacijom izvan mreže jer je to najmanji nužni korak prije uvođenja bilo kojeg agenta.

### Evaluacija izvan mreže

![Stavke skupa podataka u Langfuseu](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

To uključuje evaluaciju agenta u kontroliranim uvjetima, obično pomoću skupova podataka za testiranje, a ne upita stvarnih korisnika. Koristite odabrane skupove podataka za koje znate koji se rezultat očekuje ili kakvo je ispravno ponašanje, a zatim na njima pokrenete agenta. 

Primjerice, ako ste izradili agenta za matematičke tekstualne zadatke, mogli biste imati [skup podataka za testiranje](https://huggingface.co/datasets/openai/gsm8k) sa 100 zadataka s poznatim odgovorima. Evaluacija izvan mreže često se provodi tijekom razvoja (i može biti dio cjevovoda CI/CD) radi provjere poboljšanja ili zaštite od regresija. Prednost je u tome što je **ponovljiva i omogućuje dobivanje jasnih metrika točnosti jer imate osnovne istinite vrijednosti**. Možete i simulirati korisničke upite te usporediti odgovore agenta s idealnim odgovorima ili koristiti automatizirane metrike opisane ranije. 

Ključni je izazov evaluacije izvan mreže osigurati da je skup podataka za testiranje sveobuhvatan i da ostane relevantan – agent može dobro raditi na fiksnom skupu za testiranje, ali u produkciji dobivati vrlo različite upite. Stoga biste trebali ažurirati skupove za testiranje novim rubnim slučajevima i primjerima koji odražavaju scenarije iz stvarnog svijeta​. Korisna je kombinacija malih skupova „testova dima” i većih skupova za evaluaciju: mali skupovi za brze provjere, a veći za šire metrike učinkovitosti​.

### Mrežna evaluacija 

![Pregled metrika vidljivosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

To se odnosi na evaluaciju agenta u aktivnom okruženju iz stvarnog svijeta, odnosno tijekom stvarne upotrebe u produkciji. Mrežna evaluacija uključuje praćenje rada agenta tijekom stvarnih interakcija s korisnicima i kontinuiranu analizu ishoda. 

Primjerice, možete pratiti stope uspjeha, ocjene zadovoljstva korisnika ili druge metrike na stvarnom prometu. Prednost mrežne evaluacije jest u tome što **obuhvaća stvari koje možda ne biste predvidjeli u laboratorijskim uvjetima** – možete uočiti promjenu ponašanja modela tijekom vremena (ako se učinkovitost agenta smanjuje kako se obrasci unosa mijenjaju) te otkriti neočekivane upite ili situacije kojih nije bilo u vašim podacima za testiranje​. Ona pruža stvarnu sliku ponašanja agenta u stvarnom svijetu. 

Mrežna evaluacija često uključuje prikupljanje implicitnih i izričitih povratnih informacija korisnika, kao što je spomenuto, a moguće i provođenje testova u sjeni ili A/B testova (pri čemu nova verzija agenta radi paralelno kako bi se usporedila sa starom). Izazov je u tome što može biti teško dobiti pouzdane oznake ili ocjene za interakcije uživo – možda ćete se oslanjati na povratne informacije korisnika ili daljnje metrike (primjerice, je li korisnik kliknuo rezultat). 

### Kombiniranje obaju pristupa

Mrežne evaluacije i evaluacije izvan mreže međusobno se ne isključuju; one se uvelike nadopunjuju. Uvidi iz mrežnog praćenja (npr. nove vrste korisničkih upita kod kojih agent radi loše) mogu se iskoristiti za proširenje i poboljšanje skupova podataka za testiranje izvan mreže. S druge strane, agente koji dobro prolaze testiranja izvan mreže možete s više pouzdanja uvesti u produkciju i pratiti na mreži. 

Mnogi timovi zapravo usvajaju ovaj ciklus: 

_evaluacija izvan mreže -> uvođenje -> mrežno praćenje -> prikupljanje novih slučajeva neuspjeha -> dodavanje u skup podataka izvan mreže -> dorada agenta -> ponavljanje_.

## Uobičajeni problemi

Pri uvođenju AI agenata u produkciju možete naići na razne izazove. Evo nekih uobičajenih problema i mogućih rješenja:

| **Problem**    | **Moguće rješenje**   |
| ------------- | ------------------ |
| AI agent ne izvršava zadatke dosljedno | - Doradite upit zadan AI agentu; jasno odredite ciljeve.<br>- Utvrdite može li podjela zadataka na podzadatke i njihova obrada pomoću više agenata pomoći. |
| AI agent upada u beskonačne petlje  | - Jasno odredite uvjete i pravila zaustavljanja kako bi agent znao kada prekinuti postupak.<br>- Za složene zadatke koji zahtijevaju zaključivanje i planiranje upotrijebite veći model specijaliziran za zadatke zaključivanja. |
| Pozivi alata AI agenta ne rade dobro   | - Testirajte i provjerite izlaz alata izvan sustava agenta.<br>- Doradite definirane parametre, upite i nazive alata.  |
| Sustav s više agenata ne radi dosljedno | - Doradite upite zadane svakom agentu kako biste osigurali da budu specifični i međusobno različiti.<br>- Izgradite hijerarhijski sustav pomoću agenta „usmjerivača” ili kontrolera koji određuje koji je agent odgovarajući. |

Mnoge od tih problema možete učinkovitije prepoznati ako imate uspostavljenu vidljivost. Tragovi i metrike o kojima smo ranije govorili pomažu u preciznom utvrđivanju mjesta pojave problema u tijeku rada agenta, što znatno olakšava i ubrzava otklanjanje pogrešaka i optimizaciju.

## Upravljanje troškovima

Evo nekoliko strategija za upravljanje troškovima uvođenja AI agenata u produkciju:

**Korištenje manjih modela:** Mali jezični modeli (SLM-ovi) mogu dobro obavljati određene agentne zadatke i znatno smanjiti troškove. Kao što je ranije spomenuto, izrada sustava za evaluaciju kojim se određuju i uspoređuju performanse s većim modelima najbolji je način da razumijete koliko će se dobro SLM pokazati u vašem slučaju upotrebe. Razmislite o korištenju SLM-ova za jednostavnije zadatke, poput klasifikacije namjere ili izdvajanja parametara, dok veće modele čuvate za složeno zaključivanje.

**Korištenje modela usmjerivača:** Slična je strategija korištenje raznolikih modela i veličina. Možete koristiti LLM/SLM ili funkciju bez poslužitelja za usmjeravanje zahtjeva prema složenosti do najprikladnijih modela. To će također pomoći u smanjenju troškova i istodobno osigurati dobre performanse na odgovarajućim zadacima. Primjerice, jednostavne upite usmjerite manjim i bržim modelima, a skupe velike modele koristite samo za zadatke složenog zaključivanja.

**Predmemoriranje odgovora:** Prepoznavanje čestih zahtjeva i zadataka te pružanje odgovora prije nego što prođu kroz vaš agentni sustav dobar je način za smanjenje broja sličnih zahtjeva. Možete čak implementirati tijek rada za prepoznavanje sličnosti zahtjeva s onima u predmemoriji pomoću jednostavnijih modela umjetne inteligencije. Ova strategija može znatno smanjiti troškove za često postavljana pitanja ili uobičajene tijekove rada.

## Pogledajmo kako to funkcionira u praksi

Da biste pokrenuli [Foundry bilježnicu za evaluaciju](./code_samples/10-python-agent-framework.ipynb), dovršite [postavljanje tečaja](../00-course-setup/README.md#verify-your-setup). Njezin evaluator koristi istu implementaciju modela i ne zahtijeva vanjsku uslugu telemetrije.

U [primjeru bilježnice za ovaj odjeljak](./code_samples/10-expense_claim-demo.ipynb) vidjet ćemo primjere kako pomoću alata za opažljivost možemo nadzirati i evaluirati svoj agent.


### Imate još pitanja o AI agentima u produkciji?

Pridružite se [Discord poslužitelju Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Prethodna lekcija

[Metakognitivni obrazac dizajna](../09-metacognition/README.md)

## Sljedeća lekcija

[Agentni protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->