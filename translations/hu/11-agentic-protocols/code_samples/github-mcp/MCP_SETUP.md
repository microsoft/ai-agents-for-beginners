# MCP-kiszolgáló-integrációs útmutató

## Előfeltételek
- Telepített Node.js (14-es vagy újabb verzió)
- npm csomagkezelő
- Python-környezet a szükséges függőségekkel

## Beállítási lépések

1. **MCP-kiszolgáló-csomag telepítése**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCP-kiszolgáló indítása**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   A kiszolgálónak el kell indulnia, és meg kell jelenítenie egy kapcsolati URL-t.

3. **Kapcsolat ellenőrzése**
   - Keresse a csatlakozó ikont (🔌) a Chainlit felületén
   - Egy szám (1) jelenik meg a csatlakozó ikon mellett, ami a sikeres kapcsolatot jelzi
   - A konzolon ennek kell megjelennie: "GitHub plugin setup completed successfully" (további állapotjelző sorokkal együtt)

## Hibaelhárítás

### Gyakori problémák

1. **Portütközés**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Megoldás: Módosítsa a portot ezzel:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Hitelesítési problémák**
   - Győződjön meg arról, hogy a GitHub-hitelesítő adatok megfelelően vannak beállítva
   - Ellenőrizze, hogy a .env fájl tartalmazza-e a szükséges tokeneket
   - Ellenőrizze a GitHub API-hozzáférést

3. **Sikertelen csatlakozás**
   - Ellenőrizze, hogy a kiszolgáló a várt porton fut-e
   - Ellenőrizze a tűzfal beállításait
   - Ellenőrizze, hogy a Python-környezetben telepítve vannak-e a szükséges csomagok

## Kapcsolat ellenőrzése

Az MCP-kiszolgáló megfelelően csatlakozik, ha:
1. A konzolon megjelenik a következő: "GitHub plugin setup completed successfully"
2. A kapcsolati naplókban megjelenik a következő: "✓ MCP Connection Status: Active"
3. A GitHub-parancsok működnek a csevegőfelületen

## Környezeti változók

A .env fájlban szükséges:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Kapcsolat tesztelése

Küldje el ezt a tesztüzenetet a csevegésben:
```
Show me the repositories for username: [GitHub Username]
```
Sikeres válasz esetén megjelennek az adattár adatai.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->