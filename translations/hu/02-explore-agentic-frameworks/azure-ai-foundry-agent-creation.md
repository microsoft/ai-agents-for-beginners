# Ügynök létrehozása a Microsoft Foundryban

Ebben a gyakorlatban promptügynököt hoz létre egy Microsoft Foundry-projektben, majd kitalált repülési információkkal teszteli. A Foundry tárolja a modell egy verzióját, az utasításokat és az eszközöket, majd futtatja a promptügynök ciklusát, amikor meghívja. Ez a gyakorlat nem csatlakozik valódi légitársasághoz, és nem foglal repülőjegyet.

## Előfeltételek

- Azure-előfizetés és egy üzembe helyezett csevegési modellel rendelkező Microsoft Foundry-projekt.
- **Foundry User** szerepkör a projekten. A bejelentkezéshez és a hozzáférés ellenőrzéséhez kövesse a [Kurzus beállítása](../00-course-setup/README.md) útmutatót.
- A projekt régiójában elérhető modelltelepítés. A modellhívások költségekkel járhatnak.

## Promptügynök létrehozása

1. Nyissa meg a [Microsoft Foundryt](https://ai.azure.com), és válassza ki a projektet.
2. A projekt kezdőlapján, az **Ügynök létrehozása** alatt válassza az **Ügynök létrehozása** lehetőséget.
3. Adjon meg egy egyedi ügynöknevet, például `flight-assistant-demo`.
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
2. Tegyen fel egy kiegészítő kérdést: `Which cities does it connect?`
3. Ellenőrizze, hogy az ügynök a kitalált utasítások alapján válaszol-e, és érti-e az ugyanabban a beszélgetésben feltett kiegészítő kérdést.

Az ügynök nem fér hozzá valós idejű repülési adatokhoz. Válaszai azt mutatják be, hogyan működik egy utasításokra épülő promptügynök; nem minősülnek utazási információnak.

## A Microsoft Copilot harness előzetes verziójának kipróbálása

A Microsoft Copilot harness egy opcionális futtatókörnyezet **új promptügynökökhöz**, nem pedig külön ügynöktípus. A portálon való kipróbálásához hozzon létre egy másik promptügynököt, és a létrehozás során válassza a **Microsoft Copilot harness használata** lehetőséget. A jelenlegi előzetes verzióban egy meglévő ügynököt nem válthat át erre a futtatókörnyezetre.

A projektnek egy támogatott régióban kell lennie, és olyan modellel kell rendelkeznie, amely támogatja a gondolkodást és az eszközhívást. Az előzetes verzió alapértelmezés szerint engedélyezi az elkülönített munkaterületi eszközöket, a szolgáltatási és szervezeti szabályzatok függvényében. Teszteljen kitalált adatokkal, ellenőrizze az előzetes verzió korlátozásait a [Copilot harness útmutatójában](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), és ne használja ezt az előzetes verziót éles számítási feladatokhoz.

Az SDK használatához tekintse meg a futtatható [promptügynök-harness mintát](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). A minta egyedi nevű ügynököt hoz létre, egy ügynökre vonatkozó Responses-végponton keresztül hívja meg, majd eltávolítja a beszélgetést és az ügynököt.

## Válasszon üzemeltetett ügynököt, ha saját kódra van szüksége

Az üzemeltetett ügynök másik üzembe helyezési módot jelent: Ön biztosítja az alkalmazáskódot és a keretrendszert, a Foundry pedig futtatja az így létrejövő szolgáltatást. Az üzembe helyezéshez további projektengedélyekre és szolgáltatásbeállításra van szükség; egy promptügynök-definíció vagy önmagában egy helyi `ResponsesHostServer` nem telepít kódot.

Kövesse az aktuális [üzemeltetett ügynökökhöz készült rövid útmutatót](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) és annak [Microsoft Agent Framework Responses-mintáját](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Ismerteti a projektengedélyeket, a modellel és a nyomkövetéssel kapcsolatos előfeltételeket, az üzembe helyezést, a meghívást és a törlést. A helyi keretrendszerügynökök és az üzembe helyezett ügynökök közötti különbségről lásd a [16. leckét](../16-deploying-scalable-agents/README.md).

## Tisztítás

Ha már nincs rá szüksége, csak az Ön által létrehozott bemutatóügynököt törölje. A megosztott projektet és a modelltelepítést hagyja meg, ha más leckék vagy tanulók is használják őket. Az SDK harness-minta automatikusan eltávolítja az általa létrehozott verziót és beszélgetést.

## További olvasnivaló

- [Promptügynök létrehozása](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptügynökök a Microsoft Foundryban](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [A Microsoft Copilot harness használata promptügynökökkel (előzetes verzió)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Üzemeltetett ügynök üzembe helyezése](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry szerepköralapú hozzáférés-vezérlés](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->