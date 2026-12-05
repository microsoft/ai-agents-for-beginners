[![Intro to AI Agents](../../../translated_images/et/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Vajuta ülalolevale pildile, et vaadata selle õppetunni videot)_

# Sissejuhatus AI agentidesse ja agentide kasutusjuhtudesse

Tere tulemast kursusele **AI Agents for Beginners**! See kursus annab sulle põhiteadmised — ja toimivad koodinäited — AI agentide ehitamiseks algusest peale.

Tule tere ütlema <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord kogukonda</a> — see on täis õppijaid ja AI arendajaid, kes vastavad rõõmuga küsimustele.

Enne kui hakkame ehitama, veendume, et mõistame tegelikult, mis on AI agent ja millal on mõistlik seda kasutada.

---

## Sissejuhatus

See õppetund käsitleb:

- Mis on AI agentid ja millised erinevad tüübid eksisteerivad
- Milliste ülesannete jaoks AI agentid kõige paremini sobivad
- Peamised ehitusplokid, mida kasutad agentpõhise lahenduse kavandamisel

## Õpiväljundid

Selle õppetunni lõpuks peaksid suutma:

- Selgitada, mis on AI agent ja kuidas see erineb tavalisest AI lahendusest
- Teada, millal AI agenti kasutada (ja millal mitte)
- Kavandada lihtne agentpõhine lahendus reaalsele probleemile

---

## AI agentide määratlemine ja tüübid

### Mis on AI agentid?

Lihtne viis sellele mõelda on:

> **AI agentid on süsteemid, mis võimaldavad suurekeelseid mudeleid (LLM) tegelikult *tegutseda* — andes neile tööriistad ja teadmised maailma mõjutamiseks, mitte ainult vastamiseks sisenditele.**

Selle lahti pakkimine:

- **Süsteem** — AI agent ei ole lihtsalt üks asi. See on erinevate osade kogum, mis töötavad koos. Igale agentile on omane kolm osa:
  - **Keskkond** — Ruumi, milles agent tegutseb. Reisibroneerimise agendi puhul oleks see broneerimisplatvorm ise.
  - **Sensorid** — Kuidas agent loeb oma keskkonna praegust olekut. Meie reisagent võib kontrollida hotellide saadavust või lennupileti hindu.
  - **Aktuaatorid** — Kuidas agent tegutseb. Reisagent võib broneerida toa, saata kinnitusmeili või tühistada broneeringu.

![What Are AI Agents?](../../../translated_images/et/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suurkeelsed mudelid** — Agendid eksisteerisid enne LLM-e, kuid LLM-id teevad moodsad agentid võimsaks. Nad mõistavad loomulikku keelt, oskavad konteksti analüüsida ja muuta ebamäärase kasutajasoovi konkreetseks tegevuskavaks.

- **Tegevuste täitmine** — Ilma agendita genereeriks LLM ainult teksti. Agendisüsteemis saab LLM tegelikult *läbi viia* erinevaid samme — otsida andmebaasist, kutsuda API-d, saata sõnumeid.

- **Ligipääs tööriistadele** — Milliseid tööriistu agent kasutab sõltub (1) keskkonnast, milles see töötab, ja (2) milliseid tööriistu arendaja on agenti andnud. Reisagent võib otsida lende, kuid mitte muuta kliendiandmeid — kõik sõltub ühendustest.

- **Mälu ja teadmised** — Agendil võib olla lühimälu (praegune vestlus) ja pikaajaline mälu (klientide andmebaas, varasemad suhtlused). Reisagent võib "mäletada", et eelistad aknaäärseid kohti.

---

### Erinevad AI agentide tüübid

Kõik agendid ei ole loodud ühtemoodi. Siin on põhitüübid reisibroneerimise näite abil:

| **Agendi tüüp** | **Mida ta teeb** | **Reisibroneerimise näide** |
|---|---|---|
| **Lihtsad refleksagentid** | Järgib rangelt kodeeritud reegleid — pole mälu, pole planeerimist. | Näeb kaebuskirja → saadab selle klienditeenindusele. See on kõik. |
| **Mudelpõhised refleksagentid** | Hoidab sisemist maailma mudelit ja uuendab seda muudatustega. | Jälgib ajaloolisi lennuhindu ja märgib marsruudid, mis on äkki kalliks läinud. |
| **Eesmärgipõhised agentid** | On eesmärk ja leiab samm-sammult tee selle saavutamiseks. | Broneerib kogu reisi (lennud, auto, hotell) sinu praegusest asukohast sihtkohta jõudmiseks. |
| **Tuluoptimeerivad agentid** | Ei leia lihtsalt *üht* lahendust — otsib *parimat* kaaludes kompromisse. | Tasakaalustab hinna ja mugavuse, et leida sulle sobivaim reis. |
| **Õppivad agentid** | Parandab ennast aja jooksul tagasiside põhjal. | Kohandab tulevasi broneerimissoovitusi pärast tagasiside küsitlusi. |
| **Hierarhilised agentid** | Ülemine agent jagab töö alamosadeks ja delegeerib madalama taseme agentidele. | "Tühista reis" taotlus jaotatakse: tühista lend, tühista hotell, tühista autorent — iga osa teeb eraldi alamagent. |
| **Mitmeagendilised süsteemid (MAS)** | Mitmed sõltumatud agendid töötavad koos (või konkureerivad). | Koostöö: eraldi agendid hoolitsevad hotellide, lendude ja meelelahutuse eest. Võistlus: mitmed agendid konkureerivad parima hinnaga hotellikohtade täitmiseks. |

Microsofti platvormid liigitavad agente ka selle järgi, kes juhib orkestreerimist — loogikat, mis otsustab, milline samm toimub järgmisena. Need platvormivalikud on eraldiseisvad käitumispõhistest tüüpidest eespool: sinu reisijas saab kasutada Microsofti orkestreerimist või sinu enda koodi. Võrdle valikuid [Microsofti agentide tüübid kiirelt ülevaates õppetunnis 02](../02-explore-agentic-frameworks/README.md#microsofti-agentide-tüübid-ülevaatlikult).

---

## Millal kasutada AI agente

See, et sa *saad* AI agenti kasutada, ei tähenda, et peaksid alati kasutama. Siin on olukorrad, kus agentid tõeliselt säravad:

![When to use AI Agents?](../../../translated_images/et/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avatud lõpptulemusteta probleemid** — Kui sammud probleemi lahendamiseks pole eelprogrammeeritavad. LLM peab leidma tee dünaamiliselt.
- **Mitme-sammulised protsessid** — Ülesanded, mis nõuavad tööriistade kasutamist mitmeastmeliselt, mitte ainult üht otsingut või genereerimist.
- **Paranemine aja jooksul** — Kui süsteem peab muutuma targemaks kasutajate tagasiside või keskkonnamõjude põhjal.

Lähemalt uurime, millal (ja millal *mitte*) kasutada AI agente õppetunnis **Usaldusväärsete AI Agentide loomine**, mis tuleb hiljem kursusel.

---

## Agentpõhiste lahenduste alused

### Agenadi arendus

Esimene asi, mida agenti ehitades teha tuleb, on määratleda *mida ta oskab teha* — tema tööriistad, tegevused ja käitumised.

Selles kursuses kasutame peamise platvormina **Microsoft Foundry Agent Service’i**. See toetab:

- Mudeleid pakkujatelt nagu OpenAI, Mistral ja Meta (Llama)
- Litsentseeritud andmeid pakkujatelt nagu Tripadvisor
- Standardiseeritud OpenAPI 3.0 tööriistade definitsioone

### Agentpõhised mustrid

Suhelda LLM-idega saab läbi promptide. Agentidega ei saa alati iga prompti käsitsi valmistada — agent peab tegutsema mitme sammuna. Siin tulevad mängu **Agentpõhised mustrid**. Need on korduskasutatavad strateegiad LLM-ide promptimiseks ja orkestreerimiseks skaleeritavalt ja usaldusväärselt.

See kursus on üles ehitatud kõige tavalisematele ja kasulikumatele agentmustritele.

### Agentraamistikud

Agentraamistikud annavad arendajatele valmis mallid, tööriistad ja infrastruktuuri agentide ehitamiseks. Need lihtsustavad:

- Tööriistade ja võimekuste ühendamist
- Agentide tegevuse jälgimist (ja veaotsingut, kui midagi läheb valesti)
- Koostööd mitme agendi vahel

Selles kursuses keskendume **Microsoft Agent Framework’ile (MAF)**, et ehitada tootmiskõlblikke agente.

---

## Koodinäited

Kas oled valmis tegutsema? Siin on selle õppetunni koodinäited:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Küsimused?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et suhelda teiste õppijatega, osaleda nõuannetundides ja saada AI agentide kohta vastuseid kogukonnalt.


---

## Selle agendi kiire testimine (valikuline)

Kui õpid agentide juurutamist [õppetunnis 16](../16-deploying-scalable-agents/README.md), saad lisada sellele õppetunnile `TravelAgent` kiire järelkontrolli valmis kataloogi [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) abil. Vaata, kuidas seda käivitada, aadressil [`tests/README.md`](../tests/README.md).

---

## Eelmine õppetund

[Kursuse seadistamine](../00-course-setup/README.md)

## Järgmine õppetund

[Agentraamistike uurimine](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->