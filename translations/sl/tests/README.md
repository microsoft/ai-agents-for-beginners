# Dimni testi agentov

## Regresijski preizkusi izvajalnika zvezkov

Zaženite `python -m unittest discover -s tests -p test_validate_notebooks.py` z
PowerShell (`pwsh`) v PATH. Ti pregledi brez povezave uporabljajo nadomestni interpreter in
začasne zvezke; ne izvajajo celic zvezkov, ne uporabljajo poverilnic Azure,
in ne zahtevajo odvisnosti za tečaj. Preverjajo, da izvajanje zahteva izrecno
zaupanje in izbiro, medtem ko `-List` nikoli ne zažene Pythona. Izvajanje zvezkov v živo
je ločeno in zahteva, da najprej pregledate izvajalnik in izbrane zvezke; glejte
ta [vodnik za preverjanje](../.agents/skills/testing-course-samples/SKILL.md).

## Dimni testi gostovanih agentov

Ta mapa vsebuje **kataloge dimnih preizkusov** za agente, ki jih ustvarite v tečaju.
Dimni preizkus je poceni in hiter pregled, s katerim preverimo, ali je **v Microsoft Foundry nameščeni gostovani
agent** dosegljiv, se odziva in upošteva najosnovnejša pričakovanja glede pozivov
. To je prvi prehod — ne nadomestilo za celoten cevovod
vrednotenja, ki se ga naučite v [Lekcija 10](../10-ai-agents-production/README.md) in
[Lekcija 16](../16-deploying-scalable-agents/README.md).

Kataloge uporablja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prek [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
delovnega toka.

## Kako zagnati

1. **Namestite agenta iz lekcije** v Microsoft Foundry kot gostovanega agenta (glejte
   Lekcija 16 za potek uvajanja). Zabeležite si **ime agenta** in končno točko projekta
   **Foundry**.
2. Dodajte te skrivnosti repozitorija (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Združena identiteta samo prikliče nameščenega agenta; dodelite vlogo
   vloge **Foundry Agent Consumer**
   na ravni agenta ali na ravni projekta, če preizkuša več agentov. Ne
   potrebuje vloge razvijalca **Foundry User** . Glejte [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na zavihku **Actions** zaženite **Smoke-test hosted agents** in izberite
   `tests_file` za lekcijo, nato vnesite ujemajoče se `agent_name` in
   `project_endpoint`.

## Katalog → lekcija → ime agenta

| Katalog | Lekcija | Namestite agenta kot |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Uvod v agente UI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Uporaba orodij](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentski RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Uvajanje razširljivih agentov](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Katere lekcije imajo dimne preizkuse?

Dimni preizkusi veljajo za lekcije, v katerih **namestite agenta** katerega besedilne odgovore je mogoče
primerjati z znano vsebino. Lekcije, ki so konceptualne, se izvajajo samo lokalno,
ali ustvarjajo nedeterministične ustvarjalne rezultate, so namenoma izključene:

- **Lekcija 17 (Ustvarjanje lokalnih agentov AI)** se v celoti izvaja na vaši delovni postaji z
  Foundry Local in ne **razkrije** končne točke Foundry Responses, zato to dejanje
  ne velja. Preverite ga tako, da zvezek zaženete lokalno.
- Lekcije o načrtovalskih vzorcih in teoriji (02, 03, 06, 07, 09, 12) ne vključujejo enega samega
  agenta, ki bi ga bilo mogoče namestiti in dimno preizkusiti.

## Shema kataloga (hitri referenčni pregled)

Vsak katalog je dokument JSON z vrhnjo `tests` matriko. Vsak vnos pošlje zahtevo POST z
enim pozivom in preveri odgovor:

| Polje | Pomen |
|-------|---------|
| `id` | Enolični identifikator koraka, izpisan v dnevniku. |
| `description` | Namen, razumljiv človeku. |
| `prompt` | Sporočilo, poslano agentu. |
| `assertions.status` | Pričakovana koda stanja HTTP (privzeto 200). |
| `assertions.contains_any` | Uspeh, če odgovor vsebuje katerega koli od teh podnizov. |
| `assertions.contains_all` | Uspeh, če odgovor vsebuje vse podnize. |
| `assertions.contains_none` | Uspeh, če odgovor ne vsebuje nobenega od teh podnizov. |
| `save_response_id_as` | Shrani ID odgovora za poznejši večizmenjalni korak. |
| `use_previous_response_id` | Pošlji to izmenjavo, povezano s shranjenim ID-jem odgovora. |

Preverjanja so neobčutljiva na velikost črk in iščejo podnize. Glejte
[dokumentacijo dejanja](https://github.com/marketplace/actions/ai-smoke-test) za
celotno shemo, vključno z viri pogovorov, ki jih upravlja Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->