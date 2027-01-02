# Vodnik za integracijo strežnika MCP

## Predpogoji
- Nameščen Node.js (različica 14 ali novejša)
- Upravitelj paketov npm
- Okolje Python z zahtevanimi odvisnostmi

## Koraki namestitve

1. **Namestite paket strežnika MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Zaženite strežnik MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Strežnik bi se moral zagnati in prikazati URL za povezavo.

3. **Preverite povezavo**
   - Poiščite ikono vtiča (🔌) v vmesniku Chainlit
   - Številka (1) bi se morala prikazati ob ikoni vtiča, kar označuje uspešno povezavo
   - V konzoli bi se moralo prikazati: "GitHub plugin setup completed successfully" (skupaj z dodatnimi vrsticami stanja)

## Odpravljanje težav

### Pogoste težave

1. **Spor glede vrat**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Rešitev: vrata spremenite z:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Težave z avtentikacijo**
   - Prepričajte se, da so poverilnice za GitHub pravilno nastavljene
   - Preverite, ali datoteka .env vsebuje zahtevane žetone
   - Preverite dostop do API-ja GitHub

3. **Povezava ni uspela**
   - Preverite, ali se strežnik izvaja na pričakovanih vratih
   - Preverite nastavitve požarnega zidu
   - Preverite, ali so v okolju Python nameščeni zahtevani paketi

## Preverjanje povezave

Strežnik MCP je pravilno povezan, ko:
1. V konzoli se prikaže "GitHub plugin setup completed successfully"
2. Dnevniki povezave prikazujejo "✓ MCP Connection Status: Active"
3. Ukazi GitHub delujejo v vmesniku za klepet

## Spremenljivke okolja

Zahtevano v datoteki .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Preizkušanje povezave

V klepet pošljite to preizkusno sporočilo:
```
Show me the repositories for username: [GitHub Username]
```
Uspešen odgovor bo prikazal informacije o repozitoriju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->