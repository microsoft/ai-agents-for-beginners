# Github MCP Serveri näide

## Kirjeldus

See demo loodi Microsoft Reactori korraldatud AI-agentide häkatoni jaoks.

Tööriistu kasutatakse häkatoniprojektide soovitamiseks kasutaja Githubi repositooriumide põhjal.
Seda tehakse järgmiselt:

1. **Githubi agent** - Kasutab Github MCP Serverit repositooriumide ja nende kohta käiva teabe hankimiseks.
2. **Häkatoni agent** - Võtab Githubi agendilt saadud andmed ning pakub välja loovaid häkatoniprojektide ideid, mis põhinevad projektidel, kasutaja kasutatavatel programmeerimiskeeltel ja AI-agentide häkatoni projektiradadel.
3. **Ürituste agent** - Häkatoni agentide soovituse põhjal soovitab ürituste agent asjakohaseid üritusi AI-agentide häkatoni sarjast.
## Koodi käivitamine 

### Sõltuvuste installimine

See valikuline Chainliti kasutajaliides kasutab Chainliti sisseehitatud MCP-integratsiooni. Chainlit
2.12.0 nõuab praegu `mcp<2`, samas kui kursuse teised MCP näited kasutavad
MCP SDK versiooni 2.3.0. Hoidke seda demot omaette virtuaalkeskkonnas:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Keskkonnamuutujad

See demo kasutab Microsoft Agent Frameworki, Azure OpenAI Service'i, Github MCP Serverit ja Azure AI Searchi.

Veenduge, et nende tööriistade kasutamiseks oleksid vajalikud keskkonnamuutujad määratud:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainliti serveri käivitamine

MCP-serveriga ühenduse loomiseks kasutab see demo vestlusliidesena Chainlitit. 

Serveri käivitamiseks kasutage terminalis järgmist käsku:

```bash
chainlit run app.py -w
```

See peaks käivitama Chainliti serveri aadressil `localhost:8000` ning täitma Azure AI Searchi indeksi sisuga `event-descriptions.md`. 

## MCP-serveriga ühenduse loomine

Github MCP Serveriga ühenduse loomiseks valige vestluskasti „Type your message here..” all olev „plug”-ikoon:

![MCP-ühendus](../../../../../translated_images/et/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Seejärel saate klõpsata valikul „Connect an MCP”, et lisada Github MCP Serveriga ühenduse loomise käsk:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Asendage „[YOUR PERSONAL ACCESS TOKEN]” oma tegeliku isikliku juurdepääsutokeniga. 

Pärast ühenduse loomist peaksite plug-ikooni kõrval nägema märget (1), mis kinnitab ühenduse olemasolu. Kui seda pole, proovige Chainliti server taaskäivitada käsuga `chainlit run app.py -w`.

## Demo kasutamine 

Häkatoniprojektide soovitamise agentide töövoo käivitamiseks võite sisestada näiteks järgmise sõnumi: 

„Soovita häkatoniprojekte Githubi kasutajale koreyspace”

Suunamisagent analüüsib teie päringut ja määrab, milline agentide kombinatsioon (GitHub, häkaton ja üritused) sobib päringu lahendamiseks kõige paremini. Agendid teevad koostööd, et anda põhjalikke soovitusi, mis põhinevad GitHubi repositooriumide analüüsil, projektiideede väljatöötamisel ja asjakohastel tehnoloogiaüritustel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->