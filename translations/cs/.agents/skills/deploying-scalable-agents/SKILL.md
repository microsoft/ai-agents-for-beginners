---
name: deploying-scalable-agents
license: MIT
---
# Nasazení škálovatelných agentů pomocí Microsoft Foundry

> Doplňková dovednost k lekci [Lekce 16 – Nasazení škálovatelných agentů](../../../16-deploying-scalable-agents/README.md).
> Použijte ji, abyste studentovi pomohli převést agenta z prototypu na škálovatelné a dobře monitorovatelné
> produkční nasazení. Každé doporučení opřete o obsah lekce a
> spustitelný notebook; nevymýšlejte rozhraní API Foundry.

## Spouštěče

Tuto dovednost aktivujte, když chce student:
- Nasadit agenta do Microsoft Foundry jako **hostovaného agenta** a opatřit ho verzemi a/monitorovatelností.
- Zvolit mezi vzory nasazení **hostovaného klientem, hostovaného agenta a pracovního postupu agenta** .
- Přidat **směrování modelů**, **ukládání odpovědí do mezipaměti**, nebo **omezenou souběžnost** pro řízení latence a nákladů.
- Přidat **kontrolní bránu vyhodnocení** aby nebylo možné nasadit nekvalitní verzi agenta.
- Přidat krok **schvalování člověkem** pro vysoce rizikové akce.
- Instrumentovat agenta pomocí trasování **OpenTelemetry** pro produkční monitorovatelnost.
- **Otestovat** nasazeného agenta rychlým testem po nasazení.

## Základní mentální model

Produkční agent tvoří z velké části provozní kostra *kolem* modelu (~80%),
nikoli samotný model. Každé doporučení přiřaďte k jedné z těchto oblastí:

| Oblast | Prototyp → Produkce |
|---------|------------------------|
| Hostování | notebook → verzovaná hostovaná služba |
| Identita | vaše `az login` → spravovaná identita + vymezené RBAC |
| Stav | v paměti → externí úložiště vláken/paměti |
| Selhání | trasování zásobníku → opakování pokusů, záložní řešení, upozornění |
| Náklady | „pár centů“ → sledované, směrované, ukládané do mezipaměti, rozpočtované |
| Kvalita | odhad od oka → automatizovaná kontrolní brána vyhodnocení |
| Důvěra | schvalujete vy → zásady + zapojení člověka |

## Vzory nasazení (vyberte jeden nebo je kombinujte)

1. **Hostovaný klientem** — smyčka uvažování běží ve vašem procesu. Maximální kontrola; škálování spravujete sami/a stav.
2. **Hostovaný agent (Foundry Agent Service)** — Foundry hostuje smyčku, ukládá vlákna, vynucuje RBAC/a zabezpečení obsahu a zobrazuje agenta na portálu. Menší kontrola, ale mnohem menší provozní zátěž.
3. **Pracovní postup agenta** — více agentů/a nástrojů je složeno do grafu s větvením, uzly pro schvalování a trvalými kontrolními body.

## Životní cyklus (smyčka, která uvádí agenta do provozu)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline vyhodnocení je kontrolní brána, nikoli dodatečná úvaha** — verze se nenasadí,
dokud nesplní prahovou hodnotu. Online monitorovatelnost vrací skutečná selhání
do offline testovací sady.

## Možnosti škálování a snižování nákladů (v pořadí podle priority)

1. **Zvolte správnou velikost modelu** — použijte nejmenší model, který projde kontrolní branou vyhodnocení.
2. **Směrujte podle složitosti** — malý/rychlý model pro jednoduché požadavky, velký model pro skutečné uvažování (vlastní klasifikátor nebo Foundry Model Router).
3. **Ukládání do mezipaměti** — obsluhujte téměř duplicitní požadavky bez volání modelu.
4. **Bezstavový návrh + omezená souběžnost** — přesuňte stav mimo proces; při opakování pokusu použijte exponenciální prodlevu.

## Klíčové vzory k napodobení

Ukažte studentovi tyto části notebooku
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obslužná rutina požadavku**: mezipaměť → směrování podle složitosti → rozsah trasování → spuštění → mezipaměť.
- **Kontrolní brána vyhodnocení**: vyhodnoťte offline testovací sadu; vraťte `pass_rate >= threshold` a nasaďte pouze v případě, že je hodnota true.
- **Schválení člověkem**: `@tool(approval_mode="always_require")` u akcí, jako jsou vysoké refundace.
- **Trasování**: obalte každý požadavek do `tracer.start_as_current_span(...)` a nastavte atributy, například `routed.model`, `customer.id`.

## Testování nasazeného agenta

Po nasazení ověřte, že koncový bod skutečně odpovídá (úspěšné nasazení může být stále
tiché). Použijte [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
akci prostřednictvím [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalogem v [`tests/`](../../../tests/README.md). Spouštěč odešle metodou POST každý
prompt do `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
a ověří text odpovědi. Použijte **Foundry Agent Consumer** u agenta, nebo
u projektu pro více agentů. Vyžádejte si token pro cílovou skupinu Foundry.

Vrstvěte kontrolní brány: **test** (ověří dosažitelnost/a odpovídání; při každém nasazení) → **offline
vyhodnocení** (ověří dostatečnou kvalitu pro nasazení před povýšením) → **online vyhodnocení** (ukáže, jak
si vede v reálném provozu, průběžně).

## Podnikové kontroly

- **RBAC**: každému hostovanému agentovi přiřaďte spravovanou identitu s minimálními oprávněními.
- **MCP v produkci**: s každým serverem MCP zacházejte jako s nedůvěryhodnou hranicí — připněte verzi, vymezte identitu, ověřujte výstupy, omezujte četnost požadavků a nikdy nevystavujte tajné údaje.

## Bezpečnostní mantinely pro asistenta

- Upřednostňujte kanonický vzor `FoundryChatClient(...)` + `provider.as_agent(...)` používaný v celém kurzu.
- Neslibujte výsledky v živém Azure, které jste neověřili; doporučte pracovní postup smoke testu k potvrzení nasazení.
- Doporučení týkající se vyhodnocování a nákladů vzájemně propojujte: vyhodnocení stanovuje minimální úroveň kvality, směrování/a ukládání do mezipaměti udržují náklady blízko této úrovně.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->