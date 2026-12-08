# Sukurkite agentą „Microsoft Foundry“

Šiame pratime sukursite raginimų agentą „Microsoft Foundry“ projekte ir išbandysite jį naudodami fiktyvią skrydžių informaciją. „Foundry“ išsaugo modelio versiją, instrukcijas ir įrankius, tada, jums iškvietus agentą, vykdo raginimų agento ciklą. Šis pratimas neprisijungia prie tikros oro linijų bendrovės ir neužsako skrydžių.

## Būtinosios sąlygos

- „Azure“ prenumerata ir „Microsoft Foundry“ projektas su įdiegtu pokalbių modeliu.
- Projekto vaidmuo **Foundry User**. Vadovaukitės [Kurso sąrankos instrukcijomis](../00-course-setup/README.md), kad prisijungtumėte ir patikrintumėte prieigą.
- Modelio diegimas, pasiekiamas jūsų projekto regione. Už modelio iškvietimus gali būti taikomi mokesčiai.

## Sukurkite raginimų agentą

1. Atidarykite [„Microsoft Foundry“](https://ai.azure.com) ir pasirinkite savo projektą.
2. Projekto pradžios puslapyje, dalyje **Sukurti agentą**, pasirinkite **Sukurti agentą**.
3. Įveskite unikalų agento pavadinimą, pvz., `flight-assistant-demo`.
4. Pasirinkite įdiegtą modelį.
5. Pridėkite instrukcijas, pavyzdžiui:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Pasirinkite **Sukurti**, kad atidarytumėte agento bandymų aplinką. Peržiūrėkite ir, jei būsite paraginti, įrašykite agento apibrėžtį.

## Išbandykite kelių ėjimų pokalbį

1. Paklauskite: `What time does Northstar 204 depart?`
2. Užduokite papildomą klausimą: `Which cities does it connect?`
3. Patikrinkite, ar agentas atsako remdamasis fiktyviomis instrukcijomis ir supranta papildomą klausimą tame pačiame pokalbyje.

Agentas neturi skrydžių duomenų realiuoju laiku. Jo atsakymai parodo, kaip veikia instrukcijomis pagrįstas raginimų agentas; tai nėra kelionių informacija.

## Išbandykite „Microsoft Copilot“ vykdymo aplinkos peržiūrą

„Microsoft Copilot“ vykdymo aplinka yra pasirenkama **naujo raginimų agento** vykdymo aplinka, o ne atskiras agento tipas. Norėdami ją išbandyti portale, sukurkite kitą raginimų agentą ir kurdami jį pasirinkite **Naudoti „Microsoft Copilot“ vykdymo aplinką**. Dabartinės peržiūros versijoje negalite perjungti esamo agento į šią vykdymo aplinką.

Projektas turi būti palaikomame regione ir jame turi būti modelis, palaikantis samprotavimą ir įrankių iškvietimą. Peržiūros versijoje izoliuotos darbo srities priemonės įjungiamos pagal numatytuosius nustatymus, atsižvelgiant į paslaugos ir organizacijos strategiją. Bandymams naudokite fiktyvius duomenis, susipažinkite su peržiūros versijos apribojimais [„Copilot“ vykdymo aplinkos vadove](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) ir nenaudokite šios peržiūros versijos gamybinėms apkrovoms.

Norėdami naudoti SDK, žr. vykdomąjį [raginimų agento vykdymo aplinkos pavyzdį](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Jis sukuria unikaliu pavadinimu pažymėtą agentą, iškviečia jį per agento apimties „Responses“ galinį punktą ir pašalina pokalbį bei agentą.

## Rinkitės priglobtą agentą, kai jums reikia savo kodo

Priglobtas agentas yra kitas diegimo būdas: pateikiate programos kodą ir sistemą, o „Foundry“ paleidžia gautą paslaugą. Diegimui reikalingi papildomi projekto leidimai ir paslaugos sąranka; vien raginimų agento apibrėžtis arba vietinis `ResponsesHostServer` kodo neįdiegia.

Vadovaukitės naujausiomis [priglobto agento greitojo darbo pradžios instrukcijomis](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ir jų [„Microsoft Agent Framework Responses“ pavyzdžiu](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Čia aprašomi projekto leidimai, modelio ir sekimo būtinieji reikalavimai, diegimas, iškvietimas ir išvalymas. Skirtumą tarp vietinių sistemos agentų ir įdiegtų agentų rasite [16 pamokoje](../16-deploying-scalable-agents/README.md).

## Išvalymas

Jei demonstracinio agento, kurį sukūrėte, nebereikia, panaikinkite tik jį. Bendrinamą projektą ir modelio diegimą palikite, jei jais naudojasi kitos pamokos ar besimokantieji. SDK vykdymo aplinkos pavyzdys automatiškai pašalina sukurtą versiją ir pokalbį.

## Papildoma informacija

- [Sukurkite raginimų agentą](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Raginimų agentai „Microsoft Foundry“](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Naudokite „Microsoft Copilot“ vykdymo aplinką su raginimų agentais (peržiūra)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Įdiekite priglobtą agentą](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [„Foundry“ vaidmenimis pagrįsta prieigos kontrolė](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->