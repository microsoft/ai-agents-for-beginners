# Exemplo de servidor MCP do GitHub

## Descrição

Esta foi uma demonstração criada para o AI Agents Hackathon, realizado pelo Microsoft Reactor.

A ferramenta é usada para recomendar projetos de hackathon com base nos repositórios do GitHub de um usuário.
Isso é feito da seguinte forma:

1. **Agente do GitHub** - Usa o servidor MCP do GitHub para recuperar repositórios e informações sobre eles.
2. **Agente de hackathon** - Recebe os dados do agente do GitHub e cria ideias criativas de projetos de hackathon com base nos projetos, nas linguagens usadas pelo usuário e nas trilhas do AI Agents Hackathon.
3. **Agente de eventos** - Com base na sugestão do agente de hackathon, o agente de eventos recomendará eventos relevantes da série AI Agent Hackathon.
## Executar o código 

### Instalar dependências

Esta interface opcional do Chainlit usa a integração MCP incorporada do Chainlit. O Chainlit
2.12.0 atualmente requer `mcp<2`, enquanto os outros exemplos de MCP do curso usam o
SDK MCP 2.3.0. Mantenha esta demonstração em seu próprio ambiente virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variáveis de ambiente

Esta demonstração usa o Microsoft Agent Framework, o Azure OpenAI Service, o servidor MCP do GitHub e o Azure AI Search.

Verifique se as variáveis de ambiente apropriadas estão definidas para usar estas ferramentas:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Executar o servidor Chainlit

Para se conectar ao servidor MCP, esta demonstração usa o Chainlit como interface de chat. 

Para executar o servidor, use o seguinte comando no terminal:

```bash
chainlit run app.py -w
```

Isso deve iniciar seu servidor Chainlit em `localhost:8000` e também preencher seu índice do Azure AI Search com o `event-descriptions.md` conteúdo. 

## Conectar-se ao servidor MCP

Para se conectar ao servidor MCP do GitHub, selecione o ícone de "plugue" abaixo da caixa de chat "Digite sua mensagem aqui...":

![Conectar ao MCP](../../../../../translated_images/pt-BR/mcp-chainlit-1.7ed66d648e3cfb28.webp)

A partir daí, você pode clicar em "Conectar um MCP" para adicionar o comando de conexão ao servidor MCP do GitHub:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Substitua "[YOUR PERSONAL ACCESS TOKEN]" pelo seu Token de Acesso Pessoal verdadeiro. 

Após se conectar, você deverá ver um (1) ao lado do ícone de plugue para confirmar que está conectado. Caso contrário, tente reiniciar o servidor Chainlit com `chainlit run app.py -w`.

## Usar a demonstração 

Para iniciar o fluxo de trabalho do agente que recomenda projetos de hackathon, você pode digitar uma mensagem como: 

"Recomende projetos de hackathon para o usuário do GitHub koreyspace"

O Agente roteador analisará sua solicitação e determinará qual combinação de agentes (GitHub, Hackathon e Eventos) é mais adequada para atender à sua consulta. Os agentes trabalham em conjunto para fornecer recomendações abrangentes com base na análise de repositórios do GitHub, na criação de ideias para projetos e em eventos de tecnologia relevantes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->