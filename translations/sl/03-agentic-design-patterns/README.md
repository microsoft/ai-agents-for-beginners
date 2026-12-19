[![Kako oblikovati dobre agente UI](../../../translated_images/sl/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_
# Načela agentskega oblikovanja

## Uvod

Obstaja veliko načinov razmišljanja o gradnji agentskih sistemov UI. Ker je dvoumnost pri zasnovi generativne UI značilnost in ne napaka, inženirji včasih težko ugotovijo, kje sploh začeti. Ustvarili smo nabor načel oblikovanja UX, osredotočenih na človeka, ki razvijalcem omogočajo gradnjo agentskih sistemov, osredotočenih na stranke, za reševanje njihovih poslovnih potreb. Ta načela oblikovanja ne predpisujejo arhitekture, temveč so izhodišče za ekipe, ki opredeljujejo in razvijajo izkušnje z agenti.

Na splošno bi morali agenti:

- Razširjati in krepiti človeške zmožnosti (na primer pri nevihti idej, reševanju težav, avtomatizaciji itd.)
- Zapolnjevati vrzeli v znanju (pomagati mi hitro osvojiti znanje z različnih področij, prevajati itd.)
- Omogočati in podpirati sodelovanje na načine, ki nam kot posameznikom ustrezajo pri delu z drugimi
- Nam pomagati postati boljše različice samih sebe (na primer kot življenjski trener/vodja nalog, ki nam pomaga razvijati spretnosti uravnavanja čustev in čuječnosti, krepiti odpornost itd.)

## V tej lekciji boste spoznali

- kaj so načela agentskega oblikovanja
- katere smernice upoštevati pri uveljavljanju teh načel oblikovanja
- nekaj primerov uporabe načel oblikovanja

## Cilji učenja

Po zaključku te lekcije boste znali:

1. Pojasniti, kaj so načela agentskega oblikovanja
2. Pojasniti smernice za uporabo načel agentskega oblikovanja
3. Razumeti, kako z uporabo načel agentskega oblikovanja zgraditi agenta

## Načela agentskega oblikovanja

![Načela agentskega oblikovanja](../../../translated_images/sl/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Prostor)

To je okolje, v katerem deluje agent. Ta načela usmerjajo oblikovanje agentov za delovanje v fizičnem in digitalnem svetu.

- **Povezovanje, ne nadomeščanje** – pomagajo povezovati ljudi z drugimi ljudmi, dogodki in uporabnim znanjem ter tako omogočajo sodelovanje in povezovanje.
- Agenti pomagajo povezovati dogodke, znanje in ljudi.
- Agenti zbližujejo ljudi. Niso zasnovani tako, da bi ljudi nadomestili ali omalovaževali.
- **Zlahka dostopen, a občasno neviden** – agent večinoma deluje v ozadju in nas opozori le, kadar je to ustrezno in primerno.
  - Pooblaščeni uporabniki lahko agenta zlahka najdejo in uporabljajo v kateri koli napravi ali na kateri koli platformi.
  - Agent podpira večmodalne vhode in izhode (zvok, govor, besedilo itd.).
  - Agent lahko nemoteno prehaja med ospredjem in ozadjem ter med proaktivnim in odzivnim delovanjem, odvisno od zaznanih potreb uporabnika.
  - Agent lahko deluje nevidno, vendar sta potek njegovih procesov v ozadju in sodelovanje z drugimi agenti uporabniku pregledna in pod njegovim nadzorom.

### Agent (Čas)

To opisuje, kako agent deluje skozi čas. Ta načela usmerjajo oblikovanje agentov, ki delujejo v preteklosti, sedanjosti in prihodnosti.

- **Preteklost**: Upoštevanje zgodovine, ki zajema tako stanje kot kontekst.
  - Agent na podlagi analize bogatejših zgodovinskih podatkov zagotavlja ustreznejše rezultate, ki ne temeljijo zgolj na dogodku, ljudeh ali stanjih.
  - Agent vzpostavlja povezave med preteklimi dogodki in dejavno uporablja spomin za odzivanje na trenutne okoliščine.
- **Sedanjost**: Več usmerjanja kot obveščanja.
  - Agent omogoča celovit pristop k interakciji z ljudmi. Ko se zgodi dogodek, agent preseže statično obvestilo ali drugo formalno, nespremenljivo obliko. Poenostavi lahko poteke dela ali dinamično ustvari namige, ki uporabnikovo pozornost usmerijo ob pravem trenutku.
  - Agent posreduje informacije glede na kontekst okolja ter družbene in kulturne spremembe, pri čemer jih prilagodi namenu uporabnika.
  - Interakcija z agentom je lahko postopna in se razvija/ter dolgoročno postaja kompleksnejša, da bi uporabnikom omogočila večje zmožnosti.
- **Prihodnost**: Prilagajanje in razvoj.
  - Agent se prilagaja različnim napravam, platformam in načinom interakcije.
  - Agent se prilagaja vedenju uporabnika in njegovim potrebam glede dostopnosti ter omogoča prosto prilagajanje.
  - Agenta oblikujejo in razvijajo nenehne interakcije z uporabnikom.

### Agent (Jedro)

To so ključni elementi, ki tvorijo jedro zasnove agenta.

- **Sprejmite negotovost, a vzpostavite zaupanje**.
  - Pri agentu je pričakovana določena stopnja negotovosti. Negotovost je ključni element zasnove agenta.
  - Zaupanje in preglednost sta temeljna elementa zasnove agenta.
  - Ljudje nadzorujejo, kdaj je agent vklopljen/in izklopljen, stanje agenta pa je vedno jasno vidno.

## Smernice za uveljavljanje teh načel

Pri uporabi zgornjih načel oblikovanja upoštevajte naslednje smernice:

1. **Preglednost**: Uporabnika obvestite o vključenosti UI in njenem delovanju (vključno s preteklimi dejanji), pa tudi o tem, kako lahko poda povratne informacije in prilagodi sistem.
2. **Nadzor**: Uporabniku omogočite prilagajanje sistema, določanje nastavitev in personalizacijo ter nadzor nad sistemom in njegovimi lastnostmi (vključno z možnostjo pozabe).
3. **Doslednost**: Prizadevajte si za dosledno večmodalno izkušnjo v različnih napravah in končnih točkah. Kjer je mogoče, uporabite znane elemente uporabniškega vmesnika/in uporabniške izkušnje (na primer ikono mikrofona za glasovno interakcijo) ter čim bolj zmanjšajte kognitivno obremenitev strank (na primer s kratkimi odgovori, vizualnimi pripomočki in vsebino »Več o tem«).

## Kako oblikovati potovalnega agenta z uporabo teh načel in smernic

Predstavljajte si, da oblikujete potovalnega agenta. Takole lahko razmislite o uporabi načel in smernic oblikovanja:

1. **Preglednost** – Uporabnika obvestite, da je potovalni agent agent, ki ga poganja UI. Podajte nekaj osnovnih navodil za začetek (na primer sporočilo »Pozdravljeni« in vzorčne pozive). To jasno opišite na strani izdelka. Prikažite seznam pozivov, ki jih je uporabnik uporabil v preteklosti. Jasno pojasnite, kako lahko poda povratne informacije (na primer z gumboma za pozitivno in negativno oceno, gumbom »Pošlji povratne informacije« itd.). Jasno navedite, ali za agenta veljajo omejitve uporabe ali tematske omejitve.
2. **Nadzor** – Poskrbite, da bo jasno, kako lahko uporabnik po ustvarjanju agenta spremeni njegove nastavitve, na primer sistemski poziv. Uporabniku omogočite izbiro obširnosti odgovorov agenta, njegovega sloga pisanja in morebitnih omejitev glede tem, o katerih naj agent ne govori. Uporabnik naj si lahko ogleda in izbriše povezane datoteke ali podatke, pozive ter pretekle pogovore.
3. **Doslednost** – Poskrbite, da bodo ikone za skupno rabo poziva, dodajanje datoteke ali fotografije ter označevanje osebe ali predmeta standardne in prepoznavne. Za označevanje nalaganja datotek uporabite ikono sponke/za skupno rabo z agentom, za nalaganje grafik pa ikono slike.

## Primeri kode

Uporabite isto prijavo CLI, projekt Foundry in uvajanje modela kot v lekcijah 01 in 02. Če pride do napake pri poverilnicah, preverite [najemnika, naročnino in vlogo v projektu](../00-course-setup/README.md#verify-your-setup) pred zamenjavo računov.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Imate še kakšno vprašanje o vzorcih agentskega oblikovanja UI?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge udeležence, udeležite se uradnih ur ter poiščite odgovore na vprašanja o svojih agentih UI.

## Dodatni viri

- <a href="https://openai.com" target="_blank">Prakse za upravljanje agentskih sistemov UI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Zbirka orodij za odgovorno UI</a>

## Prejšnja lekcija

[Raziskovanje agentskih ogrodij](../02-explore-agentic-frameworks/README.md)

## Naslednja lekcija

[Vzorec uporabe orodij](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->