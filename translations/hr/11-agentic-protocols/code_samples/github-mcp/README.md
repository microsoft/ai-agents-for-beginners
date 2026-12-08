# Primjer Github MCP poslužitelja

## Opis

Ovo je demonstracija izrađena za hakaton AI agenata koji je organizirao Microsoft Reactor.

Alati se koriste za preporuku hakatonskih projekata na temelju korisnikovih Github repozitorija.
To se postiže na sljedeći način:

1. **Github Agent** - Korištenjem Github MCP poslužitelja za dohvaćanje repozitorija i informacija o njima.
2. **Hackathon Agent** - Preuzima podatke od Github Agenta i osmišljava kreativne ideje za hakatonske projekte na temelju projekata, jezika koje korisnik upotrebljava i tematskih područja hakatona AI agenata.
3. **Events Agent** - Na temelju prijedloga Hackathon Agenta, Events Agent preporučuje relevantne događaje iz serije hakatona AI agenata.
## Pokretanje koda 

### Instalacija ovisnosti

Ovo neobavezno Chainlit korisničko sučelje upotrebljava ugrađenu MCP integraciju Chainlita. Chainlit
2.12.0 trenutačno zahtijeva `mcp<2`, dok se u drugim MCP primjerima tečaja upotrebljava
MCP SDK 2.3.0. Pokrenite ovu demonstraciju u zasebnom virtualnom okruženju:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Varijable okruženja

Ova demonstracija upotrebljava Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server i Azure AI Search.

Provjerite jesu li postavljene odgovarajuće varijable okruženja za upotrebu ovih alata:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Pokretanje Chainlit poslužitelja

Za povezivanje s MCP poslužiteljem ova demonstracija upotrebljava Chainlit kao sučelje za razgovor. 

Za pokretanje poslužitelja upotrijebite sljedeću naredbu u terminalu:

```bash
chainlit run app.py -w
```

Time bi se trebao pokrenuti Chainlit poslužitelj na `localhost:8000` i popuniti vaš indeks Azure AI Search sadržajem `event-descriptions.md`. 

## Povezivanje s MCP poslužiteljem

Za povezivanje s Github MCP poslužiteljem odaberite ikonu „utikača” ispod okvira za razgovor „Ovdje upišite poruku..”:

![Povezivanje s MCP-om](../../../../../translated_images/hr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Zatim možete kliknuti „Poveži MCP” da biste dodali naredbu za povezivanje s Github MCP poslužiteljem:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Zamijenite „[YOUR PERSONAL ACCESS TOKEN]” svojim stvarnim osobnim pristupnim tokenom. 

Nakon povezivanja uz ikonu utikača trebali biste vidjeti (1), što potvrđuje da je veza uspostavljena. Ako nije, pokušajte ponovno pokrenuti Chainlit poslužitelj pomoću `chainlit run app.py -w`.

## Korištenje demonstracije 

Da biste pokrenuli tijek rada agenta za preporuku hakatonskih projekata, možete upisati poruku poput ove: 

„Preporuči hakatonske projekte za Github korisnika koreyspace”

Usmjerivački agent analizirat će vaš zahtjev i odrediti koja je kombinacija agenata (GitHub, Hackathon i Events) najprikladnija za obradu vašeg upita. Agenti surađuju kako bi pružili sveobuhvatne preporuke na temelju analize GitHub repozitorija, osmišljavanja projekata i relevantnih tehnoloških događaja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->