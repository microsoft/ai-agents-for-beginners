# Gabay sa Integrasyon ng MCP Server

## Mga Kinakailangan
- Naka-install ang Node.js (bersyon 14 o mas mataas)
- package manager na npm
- Kapaligiran ng Python na may mga kinakailangang dependency

## Mga Hakbang sa Pag-setup

1. **I-install ang Package ng MCP Server**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Simulan ang MCP Server**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Dapat magsimula ang server at magpakita ng URL ng koneksyon.

3. **I-verify ang Koneksyon**
   - Hanapin ang icon ng plug (🔌) sa iyong interface ng Chainlit
   - Isang numero (1) ay dapat lumitaw sa tabi ng icon ng plug na nagpapahiwatig na matagumpay ang koneksyon
   - Dapat ipakita ng console ang: "GitHub plugin setup completed successfully" (kasama ang mga karagdagang linya ng status)

## Pag-troubleshoot

### Mga Karaniwang Isyu

1. **Salungatan sa Port**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solusyon: Baguhin ang port gamit ang:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Mga Isyu sa Pagpapatotoo**
   - Tiyaking wastong na-configure ang mga kredensyal ng GitHub
   - Tiyaking nasa .env file ang mga kinakailangang token
   - I-verify ang access sa GitHub API

3. **Nabigo ang Koneksyon**
   - Kumpirmahing tumatakbo ang server sa inaasahang port
   - Suriin ang mga setting ng firewall
   - I-verify na may mga kinakailangang package ang kapaligiran ng Python

## Pag-verify ng Koneksyon

Maayos na nakakonekta ang iyong MCP server kapag:
1. Ipinapakita ng console ang "GitHub plugin setup completed successfully"
2. Ipinapakita ng mga log ng koneksyon ang "✓ MCP Connection Status: Active"
3. Gumagana ang mga command ng GitHub sa interface ng chat

## Mga Variable ng Kapaligiran

Kinakailangan sa iyong .env file:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Pagsubok sa Koneksyon

Ipadala ang test message na ito sa chat:
```
Show me the repositories for username: [GitHub Username]
```
Magpapakita ng impormasyon tungkol sa repositoryo ang matagumpay na tugon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->