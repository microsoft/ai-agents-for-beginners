# GitHubi MCP-serveri näide

## Kirjeldus

See demo loodi Microsoft Reactori korraldatud AI-agentide häkatoniks.

Tööriistu kasutatakse häkatoniprojektide soovitamiseks kasutaja GitHubi repositooriumide põhjal.
See toimub järgmiselt:

1. **GitHubi agent** - Kasutab GitHubi MCP-serverit repositooriumide ja nende kohta käiva teabe hankimiseks.
2. **Häkatoni agent** - Võtab andmed GitHubi agendilt ning pakub nende põhjal loovaid häkatoniprojekti ideid, arvestades kasutaja projekte, kasutatud programmeerimiskeeli ja AI-agentide häkatoni projektisuundi.
3. **Ürituste agent** - Häkatoni agendi ettepaneku põhjal soovitab ürituste agent asjakohaseid üritusi AI-agentide häkatoni sarjast.
## Koodi käivitamine 

### Sõltuvuste installimine

See valikuline Chainliti kasutajaliides kasutab Chainliti sisseehitatud MCP-integratsiooni. Chainlit
2.12.0 nõuab praegu `mcp<2`, samas kui kursuse teised MCP-näited kasutavad
MCP SDK versiooni 2.3.0. Hoidke seda demot eraldi virtuaalkeskkonnas:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Keskkonnamuutujad

See demo kasutab Microsoft Agent Frameworki, Azure OpenAI Service'i, GitHubi MCP-serverit ja Azure AI Searchi.

Veenduge, et nende tööriistade kasutamiseks vajalikud keskkonnamuutujad oleksid seadistatud:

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

See peaks käivitama Chainliti serveri aadressil `localhost:8000` ning täitma ka teie Azure AI Searchi indeksi `event-descriptions.md` sisuga. 

## Ühenduse loomine MCP-serveriga

GitHubi MCP-serveriga ühenduse loomiseks valige vestluskasti „Sisestage sõnum siia..” all olev pistikuikoon:

![MCP-ga ühendamine](../../../../../translated_images/et/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Seejärel saate klõpsata valikul „Ühenda MCP-ga”, et lisada GitHubi MCP-serveriga ühenduse loomise käsk:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Asendage „[YOUR PERSONAL ACCESS TOKEN]” oma tegeliku isikliku juurdepääsuloaga. 

Pärast ühenduse loomist peaksite nägema märki (1) pistikuikooni kõrval, mis kinnitab, et ühendus on loodud. Kui seda pole, proovige Chainliti server käsuga taaskäivitada `chainlit run app.py -w`.

## Demo kasutamine 

Häkatoniprojektide soovitamise agenditöövoo käivitamiseks võite sisestada näiteks järgmise sõnumi: 

„Soovita häkatoniprojekte GitHubi kasutajale koreyspace”

Marsruutimisagent analüüsib teie päringut ja otsustab, milline agentide kombinatsioon (GitHubi, häkatoni ja ürituste agendid) sobib teie päringu lahendamiseks kõige paremini. Agendid teevad koostööd, et anda põhjalikke soovitusi, mis põhinevad GitHubi repositooriumide analüüsil, projektiideede väljatöötamisel ja asjakohastel tehnoloogiaüritustel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->