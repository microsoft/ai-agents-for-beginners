---
name: deploying-scalable-agents
license: MIT
description: 'Převeďte funkční prototyp agenta na škálovatelné a monitorovatelné produkční
  nasazení v Microsoft Foundry. Pokrývá vzory nasazení (hostované na straně klienta,
  hostovaní agenti, pracovní postupy agentů), životní cyklus agenta, směrování modelů,
  ukládání odpovědí do mezipaměti, evaluační brány, schvalování člověkem v procesu,
  monitorovatelnost pomocí OpenTelemetry, optimalizaci nákladů a testování nasazených
  agentů kouřovým testem pomocí akce AI Smoke Test. Vychází z lekce 16 kurzu AI Agents
  for Beginners. POUŽIJTE PRO: nasazení agenta do produkce, škálování agenta, hostovaný
  agent Microsoft Foundry, Foundry Agent Service, směrování modelů, ukládání odpovědí
  do mezipaměti, evaluační bránu, bránu pro vydání, pracovní postup se schválením
  člověkem, monitorovatelnost agenta, trasování agenta, optimalizaci nákladů agenta,
  kouřový test hostovaného agenta, produkčního agenta zákaznické podpory. NEPOUŽÍVEJTE
  PRO: vytvoření prvního agenta (začněte lekcí 01), spouštění agentů lokálně na zařízení
  (použijte local-ai-agents / lekci 17), zřizování infrastruktury Azure nesouvisející
  s agenty, cílová prostředí nasazení mimo Foundry.'
---
# Nasazování škálovatelných agentů pomocí Microsoft Foundry

> Doprovodná dovednost k [Lekci 16 – Nasazování škálovatelných agentů](../../../16-deploying-scalable-agents/README.md).
> Pomozte s ní studentovi převést agenta z prototypu na škálovatelné a pozorovatelné
> produkční nasazení. Každé doporučení opřete o obsah lekce a
> spustitelný notebook; nevymýšlejte rozhraní API Foundry.

## Spouštěče

Aktivujte tuto dovednost, když chce student:
- Nasadit agenta do Microsoft Foundry jako **hostovaného agenta** a zajistit jeho verzování a pozorovatelnost.
- Vybrat si mezi vzory nasazení **hostovaného klientem, hostovaného agenta a pracovního postupu agenta**.
- Přidat **směrování modelů**, **ukládání odpovědí do mezipaměti** nebo **omezenou souběžnost** pro řízení latence a nákladů.
- Přidat **bránu vyhodnocení**, aby se nemohla nasadit špatná verze agenta.
- Přidat krok **schválení člověkem** pro vysoce rizikové akce.
- Instrumentovat agenta pomocí trasování **OpenTelemetry** pro pozorovatelnost v produkci.
- **Otestovat nasazení** agenta rychlým testem po nasazení.

## Základní mentální model

Produkční agent tvoří převážně provozní kostra *kolem* modelu (~80 %),
nikoli samotný model. Každé doporučení zařaďte k jedné z těchto oblastí:

| Oblast | Prototyp → produkce |
|---------|------------------------|
| Hostování | notebook → verzovaná hostovaná služba |
| Identita | vaše `az login` → spravovaná identita + RBAC s omezeným rozsahem |
| Stav | v paměti → externí úložiště vláken/paměti |
| Selhání | trasování zásobníku volání → opakování, záložní řešení, upozornění |
| Náklady | „pár centů“ → sledované, směrované, ukládané do mezipaměti, rozpočtované |
| Kvalita | posuzování od oka → automatizovaná brána vyhodnocení |
| Důvěra | schvalujete vy → zásady + zapojení člověka do procesu |

## Vzory nasazení (vyberte jeden nebo je kombinujte)

1. **Hostovaný klientem** — smyčka uvažování běží ve vašem procesu. Maximální kontrola; za škálování a stav odpovídáte vy.
2. **Hostovaný agent (Foundry Agent Service)** — Foundry hostuje smyčku, ukládá vlákna, vynucuje RBAC/bezpečnost obsahu a zobrazuje agenta na portálu. Menší kontrola, ale mnohem menší provozní zátěž.
3. **Pracovní postup agenta** — několik agentů/nástrojů je složeno do grafu s větvením, uzly schválení a trvalými kontrolními body.

## Životní cyklus (smyčka, která dovede agenta až k nasazení)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline vyhodnocení je brána, nikoli dodatečný krok** — verze se nenasadí,
dokud nepřekročí stanovený práh. Online pozorovatelnost vrací skutečná selhání
zpět do offline testovací sady.

## Nástroje pro škálování a řízení nákladů (v pořadí důležitosti)

1. **Zvolte vhodnou velikost modelu** — použijte nejmenší model, který projde branou vyhodnocení.
2. **Směrujte podle složitosti** — pro jednoduché požadavky použijte malý/rychlý model, pro skutečné uvažování velký model (vlastní klasifikátor nebo Foundry Model Router).
3. **Ukládejte do mezipaměti** — obsluhujte téměř duplicitní požadavky bez volání modelu.
4. **Bezstavový návrh + omezená souběžnost** — přesuňte stav do externího úložiště; opakujte pokus se zpožděním.

## Klíčové vzory k opětovnému použití

Ukažte studentovi tyto části z notebooku
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Zpracování požadavku**: mezipaměť → směrování podle složitosti → rozsah trasování → spuštění → mezipaměť.
- **Brána vyhodnocení**: ohodnoťte offline testovací sadu; vraťte `pass_rate >= threshold` a nasazujte pouze v případě, že je hodnota true.
- **Schválení člověkem**: `@tool(approval_mode="always_require")` pro akce, jako jsou vysoké refundace.
- **Trasování**: zabalte každý požadavek do `tracer.start_as_current_span(...)` a nastavte atributy, například `routed.model`, `customer.id`.

## Testování nasazeného agenta

Po nasazení ověřte, že koncový bod skutečně odpovídá (nasazení může být úspěšné, ale agent přesto
nemusí reagovat). Použijte akci [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
prostřednictvím [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalogem v [`tests/`](../../../tests/README.md). Spouštěč odešle POST pro každý
prompt do `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
a ověří text odpovědi. U agenta použijte **Foundry Agent Consumer**, nebo
u projektu, pokud máte více agentů. Vyžádejte si token pro cílovou skupinu Foundry.

Vrstvěte brány: **test nasazení** (dosažitelný/odpovídá, při každém nasazení) → **offline
vyhodnocení** (dostatečně dobrý pro nasazení, před povýšením) → **online vyhodnocení** (jak
si vede v reálném provozu, průběžně).

## Podnikové řízení

- **RBAC**: každému hostovanému agentovi přidělte spravovanou identitu s minimálními oprávněními.
- **MCP v produkci**: s každým serverem MCP zacházejte jako s nedůvěryhodnou hranicí — připněte verzi, omezte rozsah jeho identity, ověřujte výstupy, omezujte frekvenci požadavků a nikdy nevystavujte tajné údaje.

## Ochranná pravidla pro asistenta

- Upřednostňujte kanonický vzor `FoundryChatClient(...)` + `provider.as_agent(...)` používaný v celém kurzu.
- Neslibujte výsledky z Azure v reálném čase, které jste neověřili; doporučte pracovní postup testování nasazení k potvrzení nasazení.
- Doporučení ohledně vyhodnocování a nákladů vždy propojujte: vyhodnocení stanovuje minimální úroveň kvality, směrování a ukládání do mezipaměti pomáhají udržet náklady blízko této úrovně.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->