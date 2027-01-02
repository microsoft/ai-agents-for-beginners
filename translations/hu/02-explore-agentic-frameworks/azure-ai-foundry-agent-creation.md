# Ügynök létrehozása a Microsoft Foundryban

Ebben a gyakorlatban létrehoz egy promptügynököt egy Microsoft Foundry-projektben, majd fiktív repülési információkkal teszteli. A Foundry tárolja a modell, az utasítások és az eszközök egy verzióját, majd a promptügynök ciklusát futtatja, amikor meghívja. Ez a gyakorlat nem kapcsolódik valódi légitársasághoz, és nem foglal repülőjegyet.

## Előfeltételek

- Azure-előfizetés és Microsoft Foundry-projekt üzembe helyezett csevegőmodellel.
- A **Foundry User** szerepkör a projekten. Kövesse a [Kurzus beállítása](../00-course-setup/README.md) útmutatót a bejelentkezéshez és a hozzáférés ellenőrzéséhez.
- A projekt régiójában elérhető modellüzembe helyezés. A modellhívások díjkötelesek lehetnek.

## Promptügynök létrehozása

1. Nyissa meg a [Microsoft Foundry](https://ai.azure.com) felületét, és válassza ki a projektjét.
2. A projekt kezdőlapján, a **Ügynök létrehozása**, menüpontban válassza a **Ügynök létrehozása**.
3. lehetőséget, és adjon meg egy egyedi ügynöknevet, például ezt: `flight-assistant-demo`.
4. Válasszon egy üzembe helyezett modellt.
5. Adjon hozzá például ilyen utasításokat:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Válassza a **Létrehozás** lehetőséget az ügynök játszóterének megnyitásához. Ha a rendszer kéri, tekintse át és mentse az ügynök definícióját.

## Többfordulós beszélgetés tesztelése

1. Kérdezze meg: `What time does Northstar 204 depart?`
2. Tegyen fel egy követő kérdést: `Which cities does it connect?`
3. Ellenőrizze, hogy az ügynök a fiktív utasítások alapján válaszol-e, és érti-e a követő kérdést ugyanabban a beszélgetésben.

Az ügynök nem rendelkezik valós idejű repülési adatokkal. A válaszai azt szemléltetik, hogyan működik egy utasításokon alapuló promptügynök; nem minősülnek utazási információnak.

## Próbálja ki a Microsoft Copilot harness előzetes verzióját

A Microsoft Copilot harness egy opcionális futtatókörnyezet egy **új promptügynök**, számára, nem pedig külön ügynöktípus. A portálon való kipróbálásához hozzon létre egy másik promptügynököt, és létrehozáskor válassza a **Microsoft Copilot harness használata** lehetőséget. Az előzetes verzió jelenlegi állapotában meglévő ügynököt nem lehet erre a futtatókörnyezetre váltani.

A projektnek egy támogatott régióban kell lennie, és olyan modellel kell rendelkeznie, amely támogatja a következtetést és az eszközhívást. Az előzetes verzió alapértelmezés szerint engedélyezi az elkülönített munkaterületi eszközöket, a szolgáltatási és szervezeti szabályzatok függvényében. Teszteljen fiktív adatokkal, tekintse át az előzetes verzió korlátozásait a [Copilot harness útmutatóban](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), és ne használja ezt az előzetes verziót éles környezetben.

Az SDK-val megvalósítható módszerről a futtatható [promptügynök-harness mintában](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)olvashat. A minta egyedi nevű ügynököt hoz létre, egy ügynökhöz kötött Responses-végponton keresztül hívja meg, majd eltávolítja a beszélgetést és az ügynököt.

## Válasszon hosztolt ügynököt, ha saját kódra van szüksége

A hosztolt ügynök más üzembe helyezési módszert jelent: Ön biztosítja az alkalmazáskódot és a keretrendszert, a Foundry pedig futtatja az így létrejövő szolgáltatást. Az üzembe helyezéshez további projektengedélyek és szolgáltatásbeállítás szükséges; egy promptügynök-definíció vagy egy helyi `ResponsesHostServer` önmagában nem telepít kódot.

Kövesse az aktuális [hosztoltügynök-gyorsútmutatót](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) és az abban található [Microsoft Agent Framework Responses-mintát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). A dokumentáció ismerteti a projektengedélyeket, a modellel és a nyomkövetéssel kapcsolatos előfeltételeket, az üzembe helyezést, a meghívást és a törlést. A helyi keretrendszer-ügynökök és az üzembe helyezett ügynökök közötti különbségről a [16. leckében](../16-deploying-scalable-agents/README.md).

## Takarítás

Ha már nincs rá szüksége, csak az Ön által létrehozott bemutatóügynököt törölje. A megosztott projektet és a modellüzembe helyezést hagyja meg, ha más leckék vagy tanulók is használják őket. Az SDK-harness-minta automatikusan eltávolítja az általa létrehozott verziót és beszélgetést.

## További olvasnivaló

- [Promptügynök létrehozása](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptügynökök a Microsoft Foundryban](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [A Microsoft Copilot harness használata promptügynökökkel (előzetes verzió)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Hosztolt ügynök üzembe helyezése](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry szerepköralapú hozzáférés-vezérlés](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->