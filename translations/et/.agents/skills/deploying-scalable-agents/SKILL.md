---
name: deploying-scalable-agents
license: MIT
---
# Skaleeritavate agentide juurutamine Microsoft Foundry abil

> Täiendav oskus õppetunni jaoks [Õppetund 16 – skaleeritavate agentide juurutamine](../../../16-deploying-scalable-agents/README.md).
> Kasuta seda õppija aitamiseks agendi prototüübist skaleeritava ja jälgitava
> tootmiskeskkonna juurutuseni viimisel. Põhjenda kõiki soovitusi õppetunni sisu ja
> käivitatava märkmikuga; ära mõtle Foundry API-sid välja.

## Käivitajad

Aktiveeri see oskus, kui õppija soovib:
- Juurutada agendi Microsoft Foundrysse kui **majutatud agent** ning muuta see versioonituks ja/jälgitavaks.
- Valida järgmiste juurutusmustrite vahel: **kliendi majutatud, majutatud agent ja agendi töövoog** .
- Lisada **mudelite marsruutimine**, **vastuste vahemällu salvestamine**, või **piiratud samaaegsus** latentsuse ja kulude ohjamiseks.
- Lisada **hindamisvärav** et kehv agendi versioon ei jõuaks väljalaskeni.
- Lisada **inimese kinnituse samm** suure riskiga toimingute jaoks.
- Varustada agent **OpenTelemetry** jälitusega tootmiskeskkonna jälgitavuse tagamiseks.
- **Teha suitsutest** juurutatud agendile kiireks juurutamisjärgseks kontrolliks.

## Põhiline mõttemudel

Tootmisagendi põhiosa on töökorralduslik karkass, mis ümbritseb *mudelit* ennast, mitte mudel ise. (~80%),
Seo iga soovitus ühega järgmistest teemadest:

| Teema | Prototüübist tootmiskeskkonda |
|---------|------------------------|
| Majutus | märkmik → versioonitud majutatud teenus |
| Identiteet | sinu `az login` → hallatav identiteet + piiratud ulatusega RBAC |
| Olek | mälusisene olek → väline lõime/mäluhoidla |
| Tõrked | tagasijälg → korduskatsed, varuvariandid, hoiatused |
| Kulu | „mõni sent” → jälgitud, marsruuditud, vahemällu salvestatud, eelarvestatud |
| Kvaliteet | silma järgi hindamine → automaatne hindamisvärav |
| Usaldus | sina kinnitad → eeskirjad + inimese kaasamine |

## Juurutusmustrid (vali üks või kombineeri neid)

1. **Kliendi majutatud** — arutlusahel töötab sinu protsessis. Maksimaalne kontroll; skaleerimise ja oleku/eest vastutad ise.
2. **Majutatud agent (Foundry Agent Service)** — Foundry majutab arutlusahelat, salvestab lõimi, rakendab RBAC-i ja/sisuturvet ning kuvab agendi portaalis. Vähem kontrolli, palju väiksem töökorralduslik koormus.
3. **Agendi töövoog** — mitu agenti/ja tööriista on ühendatud graafiks, mis sisaldab hargnemisi, kinnitussõlmi ja püsivaid kontrollpunkte.

## Elutsükkel (agendi väljalaskmise tsükkel)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Võrguühenduseta hindamine on värav, mitte järelmõte** — versiooni ei lasta välja,
kui see ei ületa lävendit. Võrgus jälgitavus suunab tegelikud tõrked tagasi
võrguühenduseta testikomplekti.

## Skaleerimise ja kulude ohjeldamise hoovad (tähtsuse järjekorras)

1. **Vali mudeli suurus vastavalt vajadusele** — kasuta väikseimat mudelit, mis läbib hindamisvärava.
2. **Suuna päringud keerukuse järgi** — väike/ja kiire mudel lihtsate päringute jaoks, suur mudel tegelikuks arutluseks (ise tehtud klassifikaator või Foundry Model Router).
3. **Vahemälu** — vasta peaaegu korduvatele päringutele ilma mudelit käivitamata.
4. **Olekuta ülesehitus + piiratud samaaegsus** — vii olek väliseks; korda päringut viivitusega.

## Olulised mustrid, mida järgida

Suuna õppija märkmikus nende näidete juurde
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Päringukäitleja**: vahemälu → marsruudi keerukuse järgi → jälitusulatus → käivita → vahemälu.
- **Hindamisvärav**: hinda võrguühenduseta testikomplekti; tagasta `pass_rate >= threshold` ja juuruta ainult siis, kui väärtus on tõene.
- **Inimese kinnitus**: `@tool(approval_mode="always_require")` näiteks suurte tagasimaksete korral.
- **Jälitus**: ümbritse iga päring `tracer.start_as_current_span(...)` ja määra atribuudid, näiteks `routed.model`, `customer.id`.

## Juurutatud agendi suitsutestimine

Pärast juurutamist kontrolli, kas lõpp-punkt tegelikult vastab (edukas juurutus võib siiski olla
vaikne). Kasuta [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
toimingut läbi [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
kataloogiga [`tests/`](../../../tests/README.md). Käivitaja saadab iga
viiba aadressile `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ja kontrollib vastuse teksti. Kasuta **Foundry Agent Consumerit** agendis või
projekti puhul, kui agente on mitu. Küsi Foundry sihtrühma jaoks luba.

Rakenda kontrolle kihtidena: **suitsutest** (kättesaadav,/vastab; iga juurutus) → **võrguühenduseta
hindamine** (on väljalaskmiseks piisavalt hea, enne edutamist) → **võrgus hindamine** (kuidas
see päriselus toimib; pidev hindamine).

## Ettevõtte juhtelemendid

- **RBAC**: anna igale majutatud agendile vähimate õigustega hallatav identiteet.
- **MCP tootmiskeskkonnas**: käsitle iga MCP-serverit ebausaldusväärse piirina — kinnita versioon, piira identiteedi õigusi, valideeri väljundid, piira päringusagedust ja ära kunagi avalda saladusi.

## Assistendi kaitsepiirded

- Eelista kanoonilist `FoundryChatClient(...)` + `provider.as_agent(...)` mustrit, mida kasutatakse kogu kursuse vältel.
- Ära luba kontrollimata Azure'i reaalajas tulemusi; soovita juurutuse kinnitamiseks suitsutesti töövoogu.
- Seo hindamise ja kulude soovitused omavahel: hindamine määrab kvaliteedi alampiiri, marsruutimine/ja vahemällu salvestamine hoiavad kulu selle alampiiri lähedal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->