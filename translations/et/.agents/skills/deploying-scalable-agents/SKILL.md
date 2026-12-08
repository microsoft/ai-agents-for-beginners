---
name: deploying-scalable-agents
license: MIT
description: 'Viige töötav agendi prototüüp Microsoft Foundry skaleeritavaks ja jälgitavaks
  tootmisjuurutuseks. Käsitleb juurutusmustreid (kliendi hostitud, hostitud agendid,
  agendi töövood), agendi elutsüklit, mudelite suunamist, vastuste vahemällu salvestamist,
  hindamisväravaid, inimese kinnitust töövoos, jälgitavust OpenTelemetry abil, kulude
  optimeerimist ning juurutatud agentide suitsutestimist AI Smoke Testi toiminguga.
  Põhineb AI Agents for Beginnersi 16. õppetunnil. KASUTAGE: agendi juurutamiseks
  tootmiskeskkonda, agendi skaleerimiseks, Microsoft Foundry hostitud agendi jaoks,
  Foundry Agent Service’i jaoks, mudelite suunamiseks, vastuste vahemällu salvestamiseks,
  hindamisvärava jaoks, väljalaskevärava jaoks, inimese kinnitusega töövoo jaoks,
  agendi jälgitavuse jaoks, agendi jälgede jaoks, agendi kulude optimeerimiseks, hostitud
  agendi suitsutestimiseks, tootmiskeskkonna klienditoe agendi jaoks. ÄRGE KASUTAGE:
  oma esimese agendi loomiseks (alustage 01. õppetunnist), agentide kohalikuks seadmes
  käitamiseks (kasutage local-ai-agentsi / 17. õppetundi), agentidega mitteseotud
  Azure’i taristu ettevalmistamiseks ega muude kui Foundry juurutuse sihtkohtade jaoks.'
---
# Skaleeritavate agentide juurutamine Microsoft Foundry abil

> Kaasnev oskus [Õppetund 16 – skaleeritavate agentide juurutamine](../../../16-deploying-scalable-agents/README.md) jaoks.
> Kasutage seda, et aidata õppijal viia agent prototüübist skaleeritava ja jälgitava
> tootmiskeskkonna juurutuseni. Põhjendage iga soovitust õppetunni sisu ja
> käivitatava märkmikuga; ärge mõelge Foundry API-sid välja.

## Käivitajad

Aktiveerige see oskus, kui õppija soovib:
- Juurutada agendi Microsoft Foundrysse **hostitud agendina** ning muuta see versioonitavaks ja jälgitavaks.
- Valida **kliendi hostitud, hostitud agendi ja agenditöövoo** juurutusmustrite vahel.
- Lisada latentsuse ja kulude ohjamiseks **mudelite marsruutimise**, **vastuste vahemällu salvestamise** või **piiratud samaaegsuse**.
- Lisada **hindamisvärava**, et halba agendiversiooni ei saaks välja anda.
- Lisada suure riskiga toimingute jaoks **inimese kinnituse** etapp.
- Lisada agendile tootmiskeskkonna jälgitavuse tagamiseks **OpenTelemetry** jälgimine.
- Teha juurutatud agendile kiire juurutamisjärgne **suitsutest**.

## Põhiline mõttemudel

Tootmisagendi moodustab enamjaolt mudeli *ümber* olev operatiivne karkass (~80%),
mitte mudel ise. Seostage iga soovitus ühega järgmistest teemadest:

| Teema | Prototüübist → tootmiskeskkonda |
|---------|------------------------|
| Majutus | märkmik → versioonitud hostitud teenus |
| Identiteet | teie `az login` → hallatav identiteet + piiratud RBAC |
| Olek | mälusisene → väline lõime-/mälusalv |
| Tõrked | tagasijälitus → korduskatsed, varuvariandid, hoiatused |
| Kulu | „mõni sent” → jälgitud, marsruuditud, vahemällu salvestatud, eelarvestatud |
| Kvaliteet | silmaga hindamine → automaatne hindamisvärav |
| Usaldus | teie kinnitate → poliitika + inimene protsessis |

## Juurutusmustrid (valige üks või kombineerige)

1. **Kliendi hostitud** — arutluskäik käib teie protsessis. Maksimaalne kontroll; vastutate ise skaleerimise ja oleku eest.
2. **Hostitud agent (Foundry Agent Service)** — Foundry majutab arutluskäiku, salvestab lõimed, jõustab RBAC-i ja sisuturvalisuse ning kuvab agendi portaalis. Vähem kontrolli, palju väiksem operatiivne koormus.
3. **Agenditöövoog** — mitu agenti/tööriista ühendatakse graafiks, milles on hargnemised, kinnitussõlmed ja püsivad kontrollpunktid.

## Elutsükkel (agendi väljalaskmise tsükkel)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Võrguühenduseta hindamine on värav, mitte järelmõte** — versiooni ei anta välja,
kui see pole lävendit ületanud. Võrgus jälgitavus toob tegelikud tõrked tagasi
võrguühenduseta testkogumisse.

## Skaleerimise ja kulude juhtimise võimalused (tähtsuse järjekorras)

1. **Valige sobiva suurusega mudel** — kasutage väikseimat mudelit, mis läbib hindamisvärava.
2. **Marsruutige keerukuse alusel** — lihtsate päringute jaoks väike/kiire mudel, päris arutluskäigu jaoks suur mudel (ise loodud klassifikaator või Foundry Model Router).
3. **Salvestage vahemällu** — vastake peaaegu identsetele päringutele mudelit käivitamata.
4. **Olekuta disain + piiratud samaaegsus** — viige olek välisesse salve; proovige uuesti viivitusega.

## Olulised taasesitatavad mustrid

Suunake õppija märkmikus nende juurde
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Päringukäsitleja**: vahemälu → marsruutimine keerukuse alusel → jälgimisspann → käivitamine → vahemälu.
- **Hindamisvärav**: hinnake võrguühenduseta testkogumit; tagastage `pass_rate >= threshold` ja juurutage ainult siis, kui väärtus on tõene.
- **Inimese kinnitus**: `@tool(approval_mode="always_require")` selliste toimingute puhul nagu suurte tagasimaksete tegemine.
- **Jälgimine**: mähkige iga päring `tracer.start_as_current_span(...)` sisse ja määrake atribuudid, näiteks `routed.model`, `customer.id`.

## Juurutatud agendi suitsutestimine

Pärast juurutamist kontrollige, kas lõpp-punkt tegelikult vastab (edukas juurutus võib endiselt
vaikida). Kasutage toimingut [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
valiku [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml) kaudu,
kasutades kataloogi asukohas [`tests/`](../../../tests/README.md). Käitaja saadab iga
viiba POST-päringuga aadressile `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ja kontrollib vastuse teksti. Kasutage agendi või mitme agendi korral projekti juures **Foundry Agent Consumerit**. Taotlege Foundry sihtrühma jaoks tunnust.


Rakendage väravaid järjestikku: **suitsutest** (kättesaadav/vastab, iga juurutuse korral) → **võrguühenduseta
hindamine** (piisavalt hea väljalaskmiseks, enne edutamist) → **võrgus hindamine** (kuidas
see päriselus toimib, pidevalt).

## Ettevõtte taseme kontrollmeetmed

- **RBAC**: andke igale hostitud agendile vähimate õigustega hallatav identiteet.
- **MCP tootmiskeskkonnas**: käsitlege iga MCP-serverit ebausaldusväärse piirina — fikseerige versioon, piirake selle identiteedi õigusi, valideerige väljundid, piirake päringute sagedust ja ärge kunagi avaldage saladusi.

## Assistendi kaitsepiirded

- Eelistage kogu kursusel kasutatavat kanoonilist mustrit `FoundryChatClient(...)` + `provider.as_agent(...)`.
- Ärge lubage kontrollimata reaalajas Azure’i tulemusi; soovitage juurutuse kinnitamiseks suitsutesti töövoogu.
- Siduge hindamis- ja kulunõuanded: hindamine määrab kvaliteedi alampiiri ning marsruutimine/vahemällu salvestamine aitab hoida kulud selle piiri lähedal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->