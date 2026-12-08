# Exemplo de servidor MCP do GitHub

## Descrição

Esta demonstração foi criada para o Hackathon de Agentes de IA organizado pelo Microsoft Reactor.

As ferramentas são usadas para recomendar projetos de hackathon com base nos repositórios do GitHub de um usuário.
Isso é feito por meio de:

1. **Agente do GitHub** - Usa o servidor MCP do GitHub para recuperar repositórios e informações sobre eles.
2. **Agente de Hackathon** - Recebe os dados do agente do GitHub e apresenta ideias criativas de projetos para hackathons com base nos projetos, nas linguagens usadas pelo usuário e nas trilhas do Hackathon de Agentes de IA.
3. **Agente de Eventos** - Com base na sugestão do agente de hackathon, o agente de eventos recomendará eventos relevantes da série Hackathon de Agentes de IA.
## Executando o código 

### Instalar dependências

Esta interface opcional do Chainlit usa a integração MCP integrada do Chainlit. O Chainlit
2.12.0 atualmente requer `mcp<2`, enquanto outros exemplos de MCP do curso usam
o SDK MCP 2.3.0. Mantenha esta demonstração em seu próprio ambiente virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variáveis de ambiente

Esta demonstração usa o Microsoft Agent Framework, o Azure OpenAI Service, o servidor MCP do GitHub e o Azure AI Search.

Certifique-se de que as variáveis de ambiente adequadas estejam definidas para usar essas ferramentas:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Executando o servidor Chainlit

Para se conectar ao servidor MCP, esta demonstração usa o Chainlit como interface de chat. 

Para executar o servidor, use o seguinte comando no terminal:

```bash
chainlit run app.py -w
```

Isso deve iniciar o servidor Chainlit em `localhost:8000` e também preencher seu índice do Azure AI Search com o conteúdo de `event-descriptions.md`. 

## Conectando-se ao servidor MCP

Para se conectar ao servidor MCP do GitHub, selecione o ícone de "plugue" abaixo da caixa de chat "Digite sua mensagem aqui...":

![Conexão MCP](../../../../../translated_images/pt-BR/mcp-chainlit-1.7ed66d648e3cfb28.webp)

A partir daí, você pode clicar em "Conectar um MCP" para adicionar o comando de conexão ao servidor MCP do GitHub:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Substitua "[SEU TOKEN DE ACESSO PESSOAL]" pelo seu Token de Acesso Pessoal real. 

Após a conexão, você deverá ver um (1) ao lado do ícone de plugue para confirmar que a conexão foi estabelecida. Caso contrário, tente reiniciar o servidor Chainlit com `chainlit run app.py -w`.

## Usando a demonstração 

Para iniciar o fluxo de trabalho dos agentes que recomendam projetos de hackathon, você pode digitar uma mensagem como: 

"Recomende projetos de hackathon para o usuário do GitHub koreyspace"

O agente roteador analisará sua solicitação e determinará qual combinação de agentes (GitHub, Hackathon e Eventos) é mais adequada para atendê-la. Os agentes trabalham em conjunto para fornecer recomendações abrangentes com base na análise de repositórios do GitHub, na criação de ideias para projetos e em eventos de tecnologia relevantes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->