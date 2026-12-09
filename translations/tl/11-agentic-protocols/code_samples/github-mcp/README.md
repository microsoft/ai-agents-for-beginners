# Halimbawa ng Github MCP Server

## Paglalarawan

Isa itong demo na ginawa para sa AI Agents Hackathon na pinangunahan sa pamamagitan ng Microsoft Reactor.

Ginagamit ang mga tool para magrekomenda ng mga proyekto para sa hackathon batay sa mga Github repo ng isang user.
Isinasagawa ito sa pamamagitan ng:

1. **Ahente ng Github** - Ginagamit ang Github MCP Server para kunin ang mga repo at impormasyon tungkol sa mga repo na iyon.
2. **Ahente ng Hackathon** - Kinukuha ang datos mula sa Ahente ng Github at bumubuo ng mga malikhaing ideya ng proyekto para sa hackathon batay sa mga proyekto, wikang ginagamit ng user, at mga track ng proyekto para sa AI Agents Hackathon.
3. **Ahente ng mga Kaganapan** - Batay sa mungkahi ng mga ahente ng hackathon, magrerekomenda ang ahente ng mga kaganapan ng mga nauugnay na kaganapan mula sa serye ng AI Agent Hackathon.
## Pagpapatakbo ng code 

### Pag-install ng mga dependency

Gumagamit ang opsyonal na Chainlit UI na ito ng built-in na MCP integration ng Chainlit. Kasalukuyang nangangailangan ang Chainlit
2.12.0 ng `mcp<2`, samantalang gumagamit ng MCP SDK 2.3.0 ang iba pang MCP sample ng kurso.
Panatilihin ang demo na ito sa sarili nitong virtual environment:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Mga Variable ng Environment

Gumagamit ang demo na ito ng Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server, at Azure AI Search.

Tiyaking nakatakda ang mga wastong variable ng environment para magamit ang mga tool na ito:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Pagpapatakbo ng Chainlit Server

Para kumonekta sa MCP server, ginagamit ng demo na ito ang Chainlit bilang interface ng chat. 

Para patakbuhin ang server, gamitin ang sumusunod na command sa iyong terminal:

```bash
chainlit run app.py -w
```

Dapat nitong simulan ang iyong Chainlit server sa `localhost:8000` at punan din ang iyong Azure AI Search Index ng nilalaman ng `event-descriptions.md`. 

## Pagkonekta sa MCP Server

Para kumonekta sa Github MCP Server, piliin ang icon na "plug" sa ilalim ng chat box na "I-type ang iyong mensahe rito..":

![Kumonekta sa MCP](../../../../../translated_images/tl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Mula roon, maaari mong i-click ang "Kumonekta sa isang MCP" para idagdag ang command na kokonekta sa Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Palitan ang "[YOUR PERSONAL ACCESS TOKEN]" ng iyong aktuwal na Personal Access Token. 

Pagkatapos kumonekta, dapat ay makakita ka ng (1) sa tabi ng icon na plug bilang kumpirmasyon na nakakonekta ito. Kung hindi, subukang i-restart ang chainlit server gamit ang `chainlit run app.py -w`.

## Paggamit sa Demo 

Para simulan ang workflow ng ahente sa pagrerekomenda ng mga proyekto para sa hackathon, maaari kang mag-type ng mensaheng tulad nito: 

"Magrekomenda ng mga proyekto para sa hackathon para sa Github user na koreyspace"

Susuriin ng Router Agent ang iyong kahilingan at tutukuyin kung aling kombinasyon ng mga ahente (GitHub, Hackathon, at Mga Kaganapan) ang pinakaangkop na tumugon sa iyong tanong. Magtutulungan ang mga ahente upang magbigay ng komprehensibong rekomendasyon batay sa pagsusuri ng mga repository ng GitHub, pagbuo ng mga ideya sa proyekto, at mga nauugnay na kaganapan sa teknolohiya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->