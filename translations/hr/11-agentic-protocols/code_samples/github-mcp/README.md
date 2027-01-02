# Primjer Github MCP Servera

## Opis

Ovo je demonstracija izrađena za hakaton AI Agents koji je organizirao Microsoft Reactor.

Alati služe za preporučivanje hakatonskih projekata na temelju korisnikovih Github repozitorija.
To se radi na sljedeći način:

1. **Github Agent** - Koristi Github MCP Server za dohvaćanje repozitorija i informacija o njima.
2. **Hackathon Agent** - Preuzima podatke od Github Agenta i osmišljava kreativne ideje za hakatonske projekte na temelju projekata, jezika koje korisnik upotrebljava i programskih tema hakatona AI Agents.
3. **Events Agent** - Na temelju prijedloga agenta Hackathon, agent Events preporučuje relevantna događanja iz serije hakatona AI Agent.
## Pokretanje koda 

### Instalacija ovisnosti

Ovo neobavezno korisničko sučelje Chainlit koristi ugrađenu MCP integraciju Chainlita. Chainlit
2.12.0 trenutačno zahtijeva `mcp<2`, dok se u ostalim MCP primjerima u tečaju upotrebljava
MCP SDK 2.3.0. Ovu demonstraciju pokrenite u zasebnom virtualnom okruženju:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Varijable okruženja

Ova demonstracija koristi Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server i Azure AI Search.

Provjerite jesu li postavljene odgovarajuće varijable okruženja za upotrebu ovih alata:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Pokretanje poslužitelja Chainlit

Za povezivanje s MCP poslužiteljem ova demonstracija koristi Chainlit kao sučelje za razgovor. 

Za pokretanje poslužitelja u terminalu pokrenite sljedeću naredbu:

```bash
chainlit run app.py -w
```

Time bi se trebao pokrenuti vaš poslužitelj Chainlit na adresi `localhost:8000` i popuniti indeks Azure AI Search sadržajem iz `event-descriptions.md` datoteke. 

## Povezivanje s MCP poslužiteljem

Za povezivanje s Github MCP Serverom odaberite ikonu „utikača” ispod okvira za razgovor „Upišite svoju poruku ovdje...”:

![MCP povezivanje](../../../../../translated_images/hr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Zatim kliknite „Connect an MCP” kako biste dodali naredbu za povezivanje s Github MCP Serverom:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Zamijenite „[YOUR PERSONAL ACCESS TOKEN]” vlastitim osobnim pristupnim tokenom. 

Nakon povezivanja trebali biste vidjeti oznaku (1) pokraj ikone utikača kao potvrdu da je veza uspostavljena. Ako nije, pokušajte ponovno pokrenuti poslužitelj Chainlit pomoću naredbe `chainlit run app.py -w`.

## Upotreba demonstracije 

Da biste pokrenuli tijek rada agenta za preporuku hakatonskih projekata, možete upisati poruku poput ove: 

„Preporuči hakatonske projekte za korisnika GitHuba koreyspace”

Router Agent analizirat će vaš zahtjev i utvrditi koja kombinacija agenata (GitHub, Hackathon i Events) najbolje odgovara vašem upitu. Agenti surađuju kako bi pružili sveobuhvatne preporuke na temelju analize GitHub repozitorija, osmišljavanja projekata i relevantnih tehnoloških događanja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->