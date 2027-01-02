# Vodič za integraciju MCP poslužitelja

## Preduvjeti
- Instaliran Node.js (verzije 14 ili novije)
- upravitelj paketa npm
- Python okruženje s potrebnim ovisnostima

## Koraci za postavljanje

1. **Instalirajte paket MCP poslužitelja**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Pokrenite MCP poslužitelj**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Poslužitelj bi se trebao pokrenuti i prikazati URL za povezivanje.

3. **Provjerite vezu**
   - Potražite ikonu utikača (🔌) u sučelju Chainlit
   - Broj (1) trebao bi se pojaviti pokraj ikone utikača, što označava uspješno povezivanje
   - U konzoli bi se trebalo prikazati: "GitHub plugin setup completed successfully" (uz dodatne retke statusa)

## Rješavanje problema

### Uobičajeni problemi

1. **Sukob portova**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Rješenje: Promijenite port pomoću:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemi s autentifikacijom**
   - Provjerite jesu li vjerodajnice za GitHub ispravno konfigurirane
   - Provjerite sadrži li datoteka .env potrebne tokene
   - Provjerite pristup GitHub API-ju

3. **Povezivanje nije uspjelo**
   - Potvrdite da poslužitelj radi na očekivanom portu
   - Provjerite postavke vatrozida
   - Provjerite sadrži li Python okruženje potrebne pakete

## Provjera veze

Vaš MCP poslužitelj ispravno je povezan kada:
1. U konzoli se prikazuje "GitHub plugin setup completed successfully"
2. U zapisima povezivanja prikazuje se "✓ MCP Connection Status: Active"
3. GitHub naredbe rade u sučelju za razgovor

## Varijable okruženja

Potrebno u datoteci .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testiranje veze

Pošaljite ovu probnu poruku u razgovoru:
```
Show me the repositories for username: [GitHub Username]
```
Uspješan odgovor prikazat će informacije o repozitoriju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->