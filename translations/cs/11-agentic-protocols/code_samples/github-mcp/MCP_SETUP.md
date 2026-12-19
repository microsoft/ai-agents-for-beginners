# Průvodce integrací serveru MCP

## Předpoklady
- Nainstalovaný Node.js (verze 14 nebo vyšší)
- Správce balíčků npm
- Prostředí Python s požadovanými závislostmi

## Postup nastavení

1. **Instalace balíčku serveru MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Spuštění serveru MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Server by se měl spustit a zobrazit adresu URL pro připojení.

3. **Ověření připojení**
   - Hledejte ikonu zástrčky (🔌) v rozhraní Chainlit
   - Číslo (1) by se mělo zobrazit vedle ikony zástrčky, což značí úspěšné připojení
   - V konzoli by se mělo zobrazit: "GitHub plugin setup completed successfully" (spolu s dalšími stavovými řádky)

## Řešení problémů

### Běžné problémy

1. **Konflikt portů**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Řešení: Změňte port pomocí:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problémy s ověřováním**
   - Zajistěte správné nastavení přihlašovacích údajů GitHub
   - Zkontrolujte, zda soubor .env obsahuje požadované tokeny
   - Ověřte přístup k rozhraní GitHub API

3. **Připojení se nezdařilo**
   - Potvrďte, že server běží na očekávaném portu
   - Zkontrolujte nastavení brány firewall
   - Ověřte, že prostředí Python obsahuje požadované balíčky

## Ověření připojení

Server MCP je správně připojen, když:
1. V konzoli se zobrazí "GitHub plugin setup completed successfully"
2. V protokolech připojení se zobrazí "✓ MCP Connection Status: Active"
3. Příkazy GitHub fungují v chatovacím rozhraní

## Proměnné prostředí

Požadované v souboru .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testování připojení

Odešlete tuto testovací zprávu v chatu:
```
Show me the repositories for username: [GitHub Username]
```
Úspěšná odpověď zobrazí informace o repozitáři.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->