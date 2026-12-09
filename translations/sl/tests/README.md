# Hitri preizkusi agentov

Ta mapa vsebuje **kataloge hitrih preizkusov** za agente, ki jih ustvarite v okviru tečaja.
Hitri preizkus je poceni in hiter preveritveni preizkus, ki preveri, ali je **nameščeni v Microsoft Foundry kot gostovani
agent** dosegljiv, se odziva in upošteva najosnovnejše zahteve poziva
. To je začetno preverjanje — ne nadomestilo za celoten ocenjevalni
cevovod, ki ga spoznate v [lekciji 10](../10-ai-agents-production/README.md) in
[lekciji 16.](../16-deploying-scalable-agents/README.md).

Kataloge uporablja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prek [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
poteka dela.

## Kako zagnati

1. **Namestite agenta iz lekcije** v Microsoft Foundry kot gostovanega agenta (glejte
   lekcijo 16 za potek dela namestitve). Upoštevajte **ime agenta** in
   **končno točko svojega projekta Foundry**.
2. Dodajte te skrivnosti repozitorija (Nastavitve → Skrivnosti in spremenljivke → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federirana
   identiteta prikliče samo nameščenega agenta; dodelite vlogo **Foundry Agent Consumer**
   na ravni agenta ali na ravni projekta, če preizkuša več agentov. Ne potrebuje
   razvijalčeve vloge **Foundry User** . Glejte [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na zavihku **Actions** zaženite **Smoke-test hosted agents** in izberite
   `tests_file` za lekcijo, nato navedite ustrezno `agent_name` in
   `project_endpoint`.

## Katalog → lekcija → ime agenta

| Katalog | Lekcija | Namestite agenta kot |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Uvod v agente umetne inteligence](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Uporaba orodij](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentski RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Nameščanje razširljivih agentov](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Katere lekcije imajo hitre preizkuse?

Hitri preizkusi veljajo za lekcije, v katerih **namestite agenta** katerega besedilne odgovore je mogoče
preveriti glede na znano vsebino. Lekcije, ki so konceptualne, se izvajajo samo lokalno
ali ustvarjajo nedeterministične ustvarjalne rezultate, so namerno izpuščene:

- **Lekcija 17 (Ustvarjanje lokalnih agentov umetne inteligence)** se v celoti izvaja na vaši delovni postaji z
  Foundry Local in ne **ne** izpostavlja končne točke Foundry Responses, zato to
  dejanje ni primerno. Preverite ga tako, da zvezek zaženete lokalno.
- Lekcije o načrtovalskih vzorcih in teoriji (02, 03, 06, 07, 09, 12) ne vključujejo enega samega
  agenta, ki bi ga bilo mogoče namestiti in preizkusiti s hitrim preizkusom.

## Shema kataloga (hitri pregled)

Vsak katalog je dokument JSON z vrhnjo `tests` matriko. Vsak vnos pošlje zahtevo POST
z enim pozivom in preveri odgovor:

| Polje | Pomen |
|-------|---------|
| `id` | Enolični identifikator koraka, izpisan v dnevniku. |
| `description` | Namen, razumljiv človeku. |
| `prompt` | Sporočilo, poslano agentu. |
| `assertions.status` | Pričakovana koda stanja HTTP (privzeto 200). |
| `assertions.contains_any` | Uspeh, če odgovor vsebuje katerega koli od teh podnizov. |
| `assertions.contains_all` | Uspeh, če odgovor vsebuje vse podnize. |
| `assertions.contains_none` | Uspeh, če odgovor ne vsebuje nobenega od teh podnizov. |
| `save_response_id_as` | Shrani ID odgovora za poznejši večobratni korak. |
| `use_previous_response_id` | Pošlji ta obrat, povezan s shranjenim ID-jem odgovora. |

Trditve so preverjanja podnizov brez razlikovanja med velikimi in malimi črkami. Glejte
[dokumentacijo dejanja](https://github.com/marketplace/actions/ai-smoke-test) za
celotno shemo, vključno z viri pogovorov, ki jih upravlja Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->