# Sprievodca integráciou servera MCP

## Predpoklady
- Nainštalovaný Node.js (verzia 14 alebo novšia)
- Správca balíkov npm
- Prostredie Python s požadovanými závislosťami

## Postup nastavenia

1. **Nainštalujte balík servera MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Spustite server MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Server by sa mal spustiť a zobraziť URL adresu pripojenia.

3. **Overte pripojenie**
   - Hľadajte ikonu zástrčky (🔌) vo vašom rozhraní Chainlit
   - Číslo (1) by sa malo zobraziť vedľa ikony zástrčky, čo signalizuje úspešné pripojenie
   - V konzole by sa malo zobraziť: „GitHub plugin setup completed successfully“ (spolu s ďalšími stavovými riadkami)

## Riešenie problémov

### Bežné problémy

1. **Konflikt portov**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Riešenie: Zmeňte port pomocou:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problémy s overením**
   - Skontrolujte, či sú poverenia GitHub správne nakonfigurované
   - Skontrolujte, či súbor .env obsahuje požadované tokeny
   - Overte prístup k rozhraniu GitHub API

3. **Pripojenie zlyhalo**
   - Skontrolujte, či server beží na očakávanom porte
   - Skontrolujte nastavenia brány firewall
   - Overte, či sú v prostredí Python nainštalované požadované balíky

## Overenie pripojenia

Server MCP je správne pripojený, keď:
1. V konzole sa zobrazuje „GitHub plugin setup completed successfully“
2. V protokoloch pripojenia sa zobrazuje „✓ MCP Connection Status: Active“
3. Príkazy GitHub fungujú v rozhraní chatu

## Premenné prostredia

Povinné položky v súbore .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testovanie pripojenia

Pošlite túto testovaciu správu v chate:
```
Show me the repositories for username: [GitHub Username]
```
Úspešná odpoveď zobrazí informácie o repozitári.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->