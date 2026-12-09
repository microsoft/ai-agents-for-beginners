# Example of Github MCP Server

## Description

Na na demo wey dem create for AI Agents Hackathon wey Microsoft Reactor host.

Dem dey use di tools to recommend hackathon projects based on di Github repos wey user get.
Dem dey do am like dis:

1. **Github Agent** - E dey use di Github MCP Server to collect repos and information about dem.
2. **Hackathon Agent** - E dey take di data from Github Agent and come up with creative hackathon project ideas based on di projects, languages wey di user dey use, and di project tracks for AI Agents hackathon.
3. **Events Agent** - Based on wetin di hackathon agents suggest, di events agent go recommend events wey relate to di AI Agent Hackathon series.
## How to run di code 

### Install di dependencies

Dis Chainlit UI wey no compulsory dey use Chainlit's built-in MCP integration. Chainlit
2.12.0 currently need `mcp<2`, while di other MCP samples for di course dey use
MCP SDK 2.3.0. Keep dis demo for e own virtual environment:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Environment Variables

Dis demo dey use Microsoft Agent Framework, Azure OpenAI Service, di Github MCP Server and Azure AI Search.

Make sure say you set di correct environment variables to use dis tools:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## How to run di Chainlit Server

To connect to di MCP server, dis demo dey use Chainlit as chat interface. 

To run di server, use dis command for your terminal:

```bash
chainlit run app.py -w
```

Dis suppose start your Chainlit server for `localhost:8000` and e go also fill your Azure AI Search Index with di `event-descriptions.md` content. 

## How to Connect to di MCP Server

To connect to di Github MCP Server, select di "plug" icon wey dey under di "Type your message here.." chat box:

![MCP Connect](../../../../../translated_images/pcm/mcp-chainlit-1.7ed66d648e3cfb28.webp)

From there, you fit click "Connect an MCP" to add di command wey go connect to di Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Replace "[YOUR PERSONAL ACCESS TOKEN]" with your real Personal Access Token. 

After you connect, you suppose see (1) beside di plug icon to confirm say e don connect. If no be so, try restart di chainlit server with `chainlit run app.py -w`.

## How to Use di Demo 

To start di agent workflow wey dey recommend hackathon projects, you fit type message like dis: 

"Recommend hackathon projects for di Github user koreyspace"

Di Router Agent go analyze your request and decide which combination of agents (GitHub, Hackathon, and Events) fit handle your question best. Di agents dey work together to give complete recommendations based on GitHub repository analysis, project ideas, and tech events wey relate to am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->