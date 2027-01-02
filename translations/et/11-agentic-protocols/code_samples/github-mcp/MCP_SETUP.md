# MCP-serveri integreerimise juhend

## Eeltingimused
- Node.js on installitud (versioon 14 või uuem)
- npm-paketihaldur
- Pythoni keskkond vajalike sõltuvustega

## Seadistamise sammud

1. **Installi MCP-serveri pakett**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Käivita MCP-server**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Server peaks käivituma ja kuvama ühenduse URL-i.

3. **Kontrolli ühendust**
   - Otsi pistikuikooni (🔌) oma Chainliti liideses
   - Ikooni (1) kõrvale peaks ilmuma number, mis näitab, et ühendus on loodud
   - Konsoolis peaks olema teade: "GitHubi pistikprogrammi seadistamine õnnestus" (koos täiendavate olekuteadetega)

## Tõrkeotsing

### Levinud probleemid

1. **Pordikonflikt**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Lahendus: muuda porti käsuga:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Autentimisprobleemid**
   - Veendu, et GitHubi mandaadid on õigesti seadistatud
   - Kontrolli, kas .env-fail sisaldab vajalikke tokeneid
   - Veendu, et GitHubi API-le pääseb ligi

3. **Ühenduse loomine nurjus**
   - Veendu, et server töötab eeldatud pordis
   - Kontrolli tulemüüri seadeid
   - Veendu, et Pythoni keskkonnas on vajalikud paketid

## Ühenduse kontrollimine

MCP-server on õigesti ühendatud, kui:
1. Konsoolis kuvatakse "GitHubi pistikprogrammi seadistamine õnnestus"
2. Ühenduse logides kuvatakse "✓ MCP Connection Status: Active"
3. GitHubi käsud töötavad vestlusliideses

## Keskkonnamuutujad

Nõutavad sinu .env-failis:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Ühenduse testimine

Saada vestluses järgmine testsõnum:
```
Show me the repositories for username: [GitHub Username]
```
Eduka vastuse korral kuvatakse hoidla teave.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->