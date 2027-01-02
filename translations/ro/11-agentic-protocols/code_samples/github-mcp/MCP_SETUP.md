# Ghid de integrare a serverului MCP

## Cerințe preliminare
- Node.js instalat (versiunea 14 sau ulterioară)
- managerul de pachete npm
- Mediu Python cu dependențele necesare

## Pași de configurare

1. **Instalați pachetul serverului MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Porniți serverul MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Serverul ar trebui să pornească și să afișeze un URL de conexiune.

3. **Verificați conexiunea**
   - Căutați pictograma mufei (🔌) în interfața Chainlit
   - Un număr (1) ar trebui să apară lângă pictograma mufei, indicând conectarea reușită
   - Consola ar trebui să afișeze: "GitHub plugin setup completed successfully" (împreună cu linii suplimentare de stare)

## Depanare

### Probleme frecvente

1. **Conflict de port**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Soluție: Schimbați portul folosind:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Probleme de autentificare**
   - Asigurați-vă că datele de autentificare GitHub sunt configurate corect
   - Verificați dacă fișierul .env conține tokenurile necesare
   - Verificați accesul la API-ul GitHub

3. **Conexiunea a eșuat**
   - Confirmați că serverul rulează pe portul așteptat
   - Verificați setările firewallului
   - Verificați dacă mediul Python are pachetele necesare

## Verificarea conexiunii

Serverul MCP este conectat corect când:
1. Consola afișează "GitHub plugin setup completed successfully"
2. Jurnalele de conexiune afișează "✓ MCP Connection Status: Active"
3. Comenzile GitHub funcționează în interfața de chat

## Variabile de mediu

Necesare în fișierul .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testarea conexiunii

Trimiteți acest mesaj de test în chat:
```
Show me the repositories for username: [GitHub Username]
```
Un răspuns reușit va afișa informații despre depozit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->