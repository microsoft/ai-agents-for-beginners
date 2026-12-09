# Exemplo de servidor MCP do GitHub

## Descrição

Esta demonstração foi criada para o Hackathon de Agentes de IA organizado no Microsoft Reactor.

A ferramenta é utilizada para recomendar projetos de hackathon com base nos repositórios GitHub de um utilizador.
Isto é feito através de:

1. **Agente GitHub** - Utiliza o servidor MCP do GitHub para obter repositórios e informações sobre esses repositórios.
2. **Agente de Hackathon** - Utiliza os dados do Agente GitHub e apresenta ideias criativas para projetos de hackathon com base nos projetos, nas linguagens utilizadas pelo utilizador e nos temas do Hackathon de Agentes de IA.
3. **Agente de Eventos** - Com base na sugestão do agente de hackathon, o agente de eventos recomenda eventos relevantes da série Hackathon de Agentes de IA.
## Executar o código 

### Instalar dependências

Esta interface Chainlit opcional utiliza a integração MCP incorporada do Chainlit. Atualmente, o Chainlit
2.12.0 requer `mcp<2`, enquanto os outros exemplos MCP do curso utilizam
o MCP SDK 2.3.0. Mantenha esta demonstração no seu próprio ambiente virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variáveis de ambiente

Esta demonstração utiliza o Microsoft Agent Framework, o Azure OpenAI Service, o servidor MCP do GitHub e o Azure AI Search.

Certifique-se de que definiu as variáveis de ambiente adequadas para utilizar estas ferramentas:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Executar o servidor Chainlit

Para estabelecer ligação ao servidor MCP, esta demonstração utiliza o Chainlit como interface de conversação. 

Para executar o servidor, utilize o seguinte comando no terminal:

```bash
chainlit run app.py -w
```

Isto deverá iniciar o servidor Chainlit em `localhost:8000` e também preencher o índice do Azure AI Search com o conteúdo `event-descriptions.md`. 

## Ligar ao servidor MCP

Para estabelecer ligação ao servidor MCP do GitHub, selecione o ícone de «ficha» por baixo da caixa de conversação «Escreva a sua mensagem aqui...»:

![Ligação MCP](../../../../../translated_images/pt-PT/mcp-chainlit-1.7ed66d648e3cfb28.webp)

A partir daí, pode clicar em «Ligar um MCP» para adicionar o comando de ligação ao servidor MCP do GitHub:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Substitua «[YOUR PERSONAL ACCESS TOKEN]» pelo seu token de acesso pessoal. 

Após estabelecer a ligação, deverá ver um (1) junto ao ícone de ficha, confirmando que a ligação foi estabelecida. Caso contrário, experimente reiniciar o servidor Chainlit com `chainlit run app.py -w`.

## Utilizar a demonstração 

Para iniciar o fluxo de trabalho do agente que recomenda projetos de hackathon, pode escrever uma mensagem como: 

«Recomenda projetos de hackathon para o utilizador do GitHub koreyspace»

O Agente de Encaminhamento analisará o seu pedido e determinará qual a combinação de agentes (GitHub, Hackathon e Eventos) mais adequada para responder à sua consulta. Os agentes trabalham em conjunto para fornecer recomendações abrangentes, com base na análise de repositórios do GitHub, na criação de ideias para projetos e em eventos tecnológicos relevantes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->