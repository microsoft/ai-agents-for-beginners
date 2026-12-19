# Github MCP Server Example

## Description

Na demo we create for AI Agents Hackathon wey Microsoft Reactor host.

Dis tool dey recommend hackathon projects based on person Github repos.
Dem dey do am like dis:

1. **Github Agent** - E dey use Github MCP Server to get repos and information about dem.
2. **Hackathon Agent** - E dey take data from Github Agent come up with creative hackathon project ideas based on the projects, the languages wey the user use, and the project tracks for AI Agents hackathon.
3. **Events Agent** - Based on wetin hackathon agent suggest, events agent go recommend events wey relate to AI Agent Hackathon series.
## How to run the code 

### Install dependencies

Dis optional Chainlit UI dey use Chainlit built-in MCP integration. Chainlit
2.12.0 dey require `mcp<2`, but the other MCP samples for the course dey use
MCP SDK 2.3.0. Keep dis demo for im own virtual environment:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Environment Variables

Dis demo dey use Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server, and Azure AI Search.

Make sure say you set the correct environment variables to use these tools:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## How to run Chainlit Server

To connect to MCP server, dis demo dey use Chainlit as chat interface. 

To run the server, use dis command for your terminal:

```bash
chainlit run app.py -w
```

Dis suppose start your Chainlit server for `localhost:8000` and e go also fill your Azure AI Search Index with the `event-descriptions.md` content. 

## How to connect to MCP Server

To connect to Github MCP Server, select the "plug" icon under the "Type your message here.." chat box:

![MCP Connect](../../../../../translated_images/pcm/mcp-chainlit-1.7ed66d648e3cfb28.webp)

From there, you fit click "Connect an MCP" to add the command wey go connect to Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Replace "[YOUR PERSONAL ACCESS TOKEN]" with your own Personal Access Token. 

After you connect, you suppose see (1) next to the plug icon to confirm say e don connect. If e no connect, try restart the chainlit server with `chainlit run app.py -w`.

## How to Use the Demo 

To start the agent workflow wey dey recommend hackathon projects, you fit type message like: 

"Recommend hackathon projects for the Github user koreyspace"

Router Agent go analyze your request and decide which combination of agents (GitHub, Hackathon, and Events) go fit handle your query best. The agents dey work together to give complete recommendations based on GitHub repository analysis, project ideas, and relevant tech events.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->