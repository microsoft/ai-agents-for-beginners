[![Uvod v agente UI](../../../translated_images/sl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite zgornjo sliko in si oglejte videoposnetek te lekcije)_

# Uvod v agente UI in primere njihove uporabe

Dobrodošli v tečaju **Agenti UI za začetnike**! Ta tečaj vam ponuja temeljno znanje — in delujočo kodo — za začetek gradnje agentov UI od začetka.

Pridite nas pozdravit v <a href="https://discord.gg/kzRShWzttr" target="_blank">skupnosti Azure AI Discord</a> — polna je udeležencev tečaja in ustvarjalcev UI, ki z veseljem odgovarjajo na vprašanja.

Preden se lotimo gradnje, se prepričajmo, da zares razumemo, kaj *je* agent UI in kdaj ga je smiselno uporabiti.

---

## Uvod

Ta lekcija obravnava:

- Kaj so agenti UI in katere različne vrste obstajajo
- Za katere vrste opravil so agenti UI najprimernejši
- Osnovne gradnike, ki jih boste uporabljali pri načrtovanju agentne rešitve

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti, kaj je agent UI in kako se razlikuje od običajne rešitve UI
- Vedeti, kdaj uporabiti agenta UI (in kdaj ne)
- Pripraviti osnutek osnovne zasnove agentne rešitve za problem iz resničnega sveta

---

## Opredelitev agentov UI in vrste agentov UI

### Kaj so agenti UI?

Takole si lahko to preprosto predstavljate:

> **Agenti UI so sistemi, ki velikim jezikovnim modelom (LLM) omogočajo, da dejansko *nekaj počnejo* — tako da jim dajo orodja in znanje za delovanje v svetu, namesto da zgolj odgovarjajo na pozive.**

Razčlenimo to nekoliko podrobneje:

- **Sistem** — Agent UI ni le ena stvar. Je skupek delov, ki delujejo skupaj. V svojem jedru ima vsak agent tri sestavne dele:
  - **Okolje** — Prostor, v katerem agent deluje. Pri agentu za rezervacijo potovanj je to sama platforma za rezervacije.
  - **Senzorji** — Način, kako agent bere trenutno stanje svojega okolja. Naš potovalni agent lahko preveri razpoložljivost hotelov ali cene letov.
  - **Aktuatorji** — Način, kako agent izvede dejanje. Potovalni agent lahko rezervira sobo, pošlje potrditev ali prekliče rezervacijo.

![Kaj so agenti UI?](../../../translated_images/sl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezikovni modeli** — Agenti so obstajali že pred LLM, vendar so prav LLM tisti, zaradi katerih so sodobni agenti tako zmogljivi. Razumejo naravni jezik, sklepajo o kontekstu in nejasno uporabniško zahtevo spremenijo v konkreten akcijski načrt.

- **Izvajanje dejanj** — Brez agentnega sistema LLM zgolj ustvarja besedilo. Znotraj agentnega sistema lahko LLM dejansko *izvaja* korake — išče po zbirki podatkov, kliče API ali pošilja sporočilo.

- **Dostop do orodij** — Katera orodja lahko agent uporablja, je odvisno od (1) okolja, v katerem deluje, in (2) tega, katera orodja mu je razvijalec dodelil. Potovalni agent lahko išče lete, ne more pa urejati zapisov strank — vse je odvisno od tega, kaj mu omogočite.

- **Pomnilnik + znanje** — Agenti imajo lahko kratkoročni pomnilnik (trenutni pogovor) in dolgoročni pomnilnik (zbirka podatkov o strankah, pretekle interakcije). Potovalni agent si lahko »zapomni«, da imate raje sedeže ob oknu.

---

### Različne vrste agentov UI

Vsi agenti niso zgrajeni enako. Tukaj je pregled glavnih vrst, pri čemer bomo za primer ves čas uporabljali agenta za rezervacijo potovanj:

| **Vrsta agenta** | **Kaj počne** | **Primer potovalnega agenta** |
|---|---|---|
| **Preprosti refleksni agenti** | Sledijo trdo kodiranim pravilom — brez pomnilnika in načrtovanja. | Zaznajo e-poštno sporočilo s pritožbo → posredujejo ga službi za pomoč strankam. To je vse. |
| **Refleksni agenti, ki temeljijo na modelu** | Ohranjajo notranji model sveta in ga posodabljajo, ko se stvari spreminjajo. | Spremljajo pretekle cene letov in označijo proge, na katerih so cene nenadoma visoke. |
| **Ciljno usmerjeni agenti** | Imajo cilj in ugotavljajo, kako ga doseči korak za korakom. | Rezervirajo celotno potovanje (lete, avto, hotel) od vaše trenutne lokacije do cilja. |
| **Agenti, ki temeljijo na uporabnosti** | Ne najdejo zgolj *neke* rešitve — z upoštevanjem kompromisov najdejo *najboljšo*. | Uravnotežijo stroške in priročnost ter poiščejo potovanje z najvišjo oceno glede na vaše preference. |
| **Učeči se agenti** | Sčasoma se izboljšujejo z učenjem iz povratnih informacij. | Prilagajajo prihodnja priporočila za rezervacije na podlagi rezultatov anket po potovanju. |
| **Hierarhični agenti** | Agent na visoki ravni razdeli delo na podopravila in jih dodeli agentom na nižji ravni. | Zahteva za »preklic potovanja« se razdeli na preklic leta, hotela in najema avtomobila — vsako opravilo obravnava podagent. |
| **Večagentski sistemi (MAS)** | Več neodvisnih agentov deluje skupaj (ali tekmuje). | Sodelovalno: ločeni agenti obravnavajo hotele, lete in zabavo. Tekmovalno: več agentov tekmuje, da bi po najboljši ceni zapolnili hotelske sobe. |

Platforme Microsoft razvrščajo agente tudi glede na to, kdo izvaja orkestracijo — logiko, ki določa, kateri korak sledi. Te izbire platform so ločene od zgoraj opisanih vrst glede na vedenje: vaš potovalni pomočnik bi lahko uporabljal Microsoftovo orkestracijo ali vašo lastno kodo. Primerjajte možnosti v [Kratek pregled Microsoftovih vrst agentov v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kdaj uporabljati agente UI

To, da *lahko* uporabite agenta UI, še ne pomeni, da bi ga morali vedno *uporabiti*. Tukaj so situacije, v katerih se agenti zares izkažejo:

![Kdaj uporabljati agente UI?](../../../translated_images/sl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Odprti problemi** — Ko korakov za rešitev problema ni mogoče vnaprej sprogramirati. LLM mora dinamično določiti pot do rešitve.
- **Večstopenjski procesi** — Opravila, pri katerih je treba v več zaporednih korakih uporabljati orodja, ne zgolj enkratno poiskati ali ustvariti nekaj.
- **Postopno izboljševanje** — Ko želite, da sistem postaja pametnejši na podlagi uporabniških povratnih informacij ali signalov iz okolja.

V lekciji **Gradnja zaupanja vrednih agentov UI** pozneje v tečaju bomo podrobneje obravnavali, kdaj (in kdaj *ne*) uporabljati agente UI.

---

## Osnove agentnih rešitev

### Razvoj agentov

Pri gradnji agenta najprej določite, *kaj lahko počne* — njegova orodja, dejanja in vedenje.

V tem tečaju kot glavno platformo uporabljamo **Microsoft Foundry Agent Service**. Podpira:

- Modele ponudnikov, kot so OpenAI, Mistral in Meta (Llama)
- Licencirane podatke ponudnikov, kot je Tripadvisor
- Standardizirane definicije orodij OpenAPI 3.0

### Agentni vzorci

Z LLM komunicirate prek pozivov. Pri agentih ne morete vedno ročno sestaviti vsakega poziva — agent mora ukrepati v več korakih. Tu nastopijo **agentni vzorci**. To so strategije za ponovno uporabo pri pozivanju in orkestraciji LLM, ki omogočajo bolj razširljiv in zanesljiv pristop.

Tečaj je zasnovan na najpogostejših in najuporabnejših agentnih vzorcih.

### Agentna ogrodja

Agentna ogrodja razvijalcem ponujajo že pripravljene predloge, orodja in infrastrukturo za gradnjo agentov. Z njimi lažje:

- Povežete orodja in zmogljivosti
- Opazujete, kaj agent počne (in razhroščujete, ko gre kaj narobe)
- Sodelujete z več agenti

V tem tečaju se osredotočamo na **Microsoft Agent Framework (MAF)** za gradnjo agentov, pripravljenih za produkcijsko okolje.

---

## Vzorci kode

Pred zagonom beležnice Python dokončajte [nastavitev tečaja in preverjanja prijave](../00-course-setup/README.md#verify-your-setup). Zadostuje osebni Microsoftov račun z dostopom do projekta Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate vprašanja?

Pridružite se [strežniku Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), da se povežete z drugimi udeleženci tečaja, udeležite ur za vprašanja in odgovore ter dobite odgovore skupnosti na vprašanja o agentih UI.


---

## Preizkus delovanja tega agenta (izbirno)

Ko se v [lekciji 16](../16-deploying-scalable-agents/README.md) naučite uvajati agente, lahko za `TravelAgent` v tej lekciji dodate hiter zdravstveni pregled po uvajanju s pripravljenim katalogom [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Navodila za uporabo najdete v [`tests/README.md`](../tests/README.md).

---

## Prejšnja lekcija

[Nastavitev tečaja](../00-course-setup/README.md)

## Naslednja lekcija

[Raziskovanje agentnih ogrodij](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->