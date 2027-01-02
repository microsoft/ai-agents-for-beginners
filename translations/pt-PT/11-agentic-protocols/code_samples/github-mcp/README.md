# Exemplo de servidor MCP do Github

## Descrição

Esta demonstração foi criada para o AI Agents Hackathon, organizado através do Microsoft Reactor.

A ferramenta é utilizada para recomendar projetos para hackathons com base nos repositórios Github de um utilizador.
Isto é feito através de:

1. **Agente Github** - Utiliza o servidor MCP do Github para obter repositórios e informações sobre esses repositórios.
2. **Agente de Hackathon** - Utiliza os dados do Agente Github para criar ideias criativas de projetos para hackathons, com base nos projetos, nas linguagens utilizadas pelo utilizador e nos temas do AI Agents Hackathon.
3. **Agente de Eventos** - Com base nas sugestões do agente de hackathon, o agente de eventos recomenda eventos relevantes da série AI Agent Hackathon.
## Executar o código 

### Instalar dependências

Esta interface Chainlit opcional utiliza a integração MCP incorporada do Chainlit. O Chainlit
2.12.0 requer atualmente `mcp<2`, enquanto os outros exemplos de MCP do curso utilizam
MCP SDK 2.3.0. Mantenha esta demonstração no seu próprio ambiente virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variáveis de ambiente

Esta demonstração utiliza o Microsoft Agent Framework, o Azure OpenAI Service, o servidor MCP do Github e o Azure AI Search.

Certifique-se de que definiu as variáveis de ambiente adequadas para utilizar estas ferramentas:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Executar o servidor Chainlit

Para estabelecer ligação ao servidor MCP, esta demonstração utiliza o Chainlit como interface de chat. 

Para executar o servidor, utilize o seguinte comando no terminal:

```bash
chainlit run app.py -w
```

Isto deverá iniciar o servidor Chainlit em `localhost:8000` e também preencher o índice do Azure AI Search com o conteúdo de `event-descriptions.md` conteúdo. 

## Ligar ao servidor MCP

Para estabelecer ligação ao servidor MCP do Github, selecione o ícone de «ficha» por baixo da caixa de chat «Type your message here..»:

![Ligação MCP](../../../../../translated_images/pt-PT/mcp-chainlit-1.7ed66d648e3cfb28.webp)

A partir daí, pode clicar em «Connect an MCP» para adicionar o comando de ligação ao servidor MCP do Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Substitua «[YOUR PERSONAL ACCESS TOKEN]» pelo seu Personal Access Token. 

Depois de estabelecer ligação, deverá ver um (1) junto ao ícone da ficha, a confirmar que está ligado. Caso contrário, tente reiniciar o servidor chainlit com `chainlit run app.py -w`.

## Utilizar a demonstração 

Para iniciar o fluxo de trabalho do agente que recomenda projetos para hackathons, pode escrever uma mensagem como: 

«Recomenda projetos para hackathons para o utilizador Github koreyspace»

O Agente Router analisará o seu pedido e determinará que combinação de agentes (GitHub, Hackathon e Eventos) é mais adequada para tratar da sua consulta. Os agentes trabalham em conjunto para fornecer recomendações abrangentes com base na análise de repositórios GitHub, na criação de ideias para projetos e em eventos tecnológicos relevantes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->