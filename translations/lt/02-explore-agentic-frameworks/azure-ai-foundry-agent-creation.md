# „Microsoft Foundry“ agento kūrimas

Šioje užduotyje „Microsoft Foundry“ projekte sukursite raginimo agentą ir išbandysite jį su išgalvota skrydžių informacija. „Foundry“ išsaugo modelio versiją, instrukcijas ir įrankius, o jums jį iškvietus paleidžia raginimo agento ciklą. Ši užduotis nesusijungia su tikra oro linijų bendrove ir neužsako skrydžių.

## Būtinosios sąlygos

- „Azure“ prenumerata ir „Microsoft Foundry“ projektas su įdiegtu pokalbių modeliu.
- Projektui priskirtas **Foundry User** vaidmuo. Vadovaukitės [Kurso sąrankos](../00-course-setup/README.md) instrukcijomis, kad prisijungtumėte ir patikrintumėte prieigą.
- Jūsų projekto regione pasiekiamas modelio diegimas. Už modelio iškvietimus gali būti taikomi mokesčiai.

## Raginimo agento kūrimas

1. Atidarykite [Microsoft Foundry](https://ai.azure.com) ir pasirinkite savo projektą.
2. Projekto pagrindiniame puslapyje, skiltyje **Kurti agentą**, pasirinkite **Kurti agentą**.
3. Įveskite unikalų agento pavadinimą, pvz., `flight-assistant-demo`.
4. Pasirinkite įdiegtą modelį.
5. Pridėkite instrukcijų, pvz.:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Pasirinkite **Kurti** kad atidarytumėte agento smėliadėžę. Jei būsite paraginti, peržiūrėkite ir išsaugokite agento apibrėžtį.

## Kelių ėjimų pokalbio testavimas

1. Paklauskite: `What time does Northstar 204 depart?`
2. Užduokite papildomą klausimą: `Which cities does it connect?`
3. Įsitikinkite, kad agentas atsako remdamasis išgalvotomis instrukcijomis ir supranta papildomą klausimą tame pačiame pokalbyje.

Agentas neturi skrydžių duomenų realiuoju laiku. Jo atsakymai parodo, kaip veikia instrukcijomis pagrįstas raginimo agentas; tai nėra informacija apie keliones.

## Išbandykite „Microsoft Copilot harness“ peržiūros versiją

„Microsoft Copilot harness“ yra pasirenkama vykdymo aplinka, skirta **naujam raginimo agentui,**, o ne atskiram agento tipui. Norėdami išbandyti ją portale, sukurkite kitą raginimo agentą ir kurdami pasirinkite **Naudoti „Microsoft Copilot harness“** Šioje peržiūros versijoje esamo agento perjungti į šią vykdymo aplinką negalima.

Projektas turi būti palaikomame regione, o jo modelis turi palaikyti samprotavimą ir įrankių iškvietimą. Pagal numatytuosius nustatymus peržiūros versijoje įjungiami izoliuoti darbo srities įrankiai, atsižvelgiant į paslaugos ir organizacijos strategijas. Bandykite naudodami išgalvotus duomenis, peržiūrėkite peržiūros versijos apribojimus, aprašytus [„Copilot harness“ vadove](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), ir nenaudokite šios peržiūros versijos gamybinėms apkrovoms.

Norėdami naudoti SDK, peržiūrėkite veikiantį [raginimo agento „harness“ pavyzdį](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Jis sukuria unikalaus pavadinimo agentą, iškviečia jį per agentui skirtą „Responses“ galinį punktą ir pašalina pokalbį bei agentą.

## Pasirinkite talpinamą agentą, jei jums reikia savo kodo

Talpinamas agentas yra kitoks diegimo būdas: pateikiate programos kodą ir karkasą, o „Foundry“ paleidžia gautą paslaugą. Diegimui reikia papildomų projekto teisių ir paslaugos sąrankos; vien raginimo agento apibrėžtis arba vietinis `ResponsesHostServer` pats savaime kodo neįdiegia.

Vadovaukitės naujausiomis [talpinamo agento greitojo paleidimo instrukcijomis](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ir jo [„Microsoft Agent Framework Responses“ pavyzdžiu](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Jame aprašomos projekto teisės, modelio ir sekimo būtinosios sąlygos, diegimas, iškvietimas ir išvalymas. Apie skirtumą tarp vietinių karkaso agentų ir įdiegtų agentų skaitykite [16 pamokoje](../16-deploying-scalable-agents/README.md).

## Išvalymas

Jei demonstracinio agento nebereikia, panaikinkite tik jį. Palikite bendrinamą projektą ir modelio diegimą, jei jais naudojasi kitos pamokos ar besimokantieji. SDK „harness“ pavyzdys automatiškai pašalina jo sukurtą versiją ir pokalbį.

## Papildoma informacija

- [Raginimo agento kūrimas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Raginimo agentai „Microsoft Foundry“](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [„Microsoft Copilot harness“ naudojimas su raginimo agentais (peržiūros versija)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Talpinamo agento diegimas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [„Foundry“ vaidmenimis pagrįsta prieigos kontrolė](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->