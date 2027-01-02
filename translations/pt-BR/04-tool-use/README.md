[![Como projetar bons agentes de IA](../../../translated_images/pt-BR/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_

# Padrão de design de uso de ferramentas

As ferramentas são interessantes porque permitem que os agentes de IA tenham uma gama mais ampla de recursos. Em vez de o agente ter um conjunto limitado de ações que pode executar, a adição de uma ferramenta permite que ele execute uma ampla variedade de ações. Neste capítulo, veremos o Padrão de Design de Uso de Ferramentas, que descreve como os agentes de IA podem usar ferramentas específicas para alcançar seus objetivos.

## Introdução

Nesta aula, vamos responder às seguintes perguntas:

- O que é o padrão de design de uso de ferramentas?
- Em quais casos de uso ele pode ser aplicado?
- Quais são os elementos/blocos de construção necessários para implementar o padrão de design?
- Quais são as considerações especiais para usar o Padrão de Design de Uso de Ferramentas na criação de agentes de IA confiáveis?

## Objetivos de aprendizagem

Ao concluir esta aula, você será capaz de:

- Definir o Padrão de Design de Uso de Ferramentas e sua finalidade.
- Identificar casos de uso nos quais o Padrão de Design de Uso de Ferramentas é aplicável.
- Compreender os principais elementos necessários para implementar o padrão de design.
- Reconhecer considerações para garantir a confiabilidade dos agentes de IA que usam esse padrão de design.

## O que é o Padrão de Design de Uso de Ferramentas?

O **Padrão de Design de Uso de Ferramentas** tem como foco permitir que os LLMs interajam com ferramentas externas para alcançar objetivos específicos. As ferramentas são códigos que podem ser executados por um agente para realizar ações. Uma ferramenta pode ser uma função simples, como uma calculadora, ou uma chamada de API para um serviço de terceiros, como a consulta de cotações de ações ou a previsão do tempo. No contexto dos agentes de IA, as ferramentas são projetadas para serem executadas por agentes em resposta a **chamadas de função geradas pelo modelo**.

## Em quais casos de uso ele pode ser aplicado?

Os agentes de IA podem usar ferramentas para concluir tarefas complexas, recuperar informações ou tomar decisões. O padrão de design de uso de ferramentas é frequentemente usado em cenários que exigem interação dinâmica com sistemas externos, como bancos de dados, serviços Web ou interpretadores de código. Esse recurso é útil em vários casos de uso, incluindo:

- **Recuperação dinâmica de informações:** Os agentes podem consultar APIs externas ou bancos de dados para obter dados atualizados (por exemplo, consultar um banco de dados SQLite para análise de dados, obter cotações de ações ou informações meteorológicas).
- **Execução e interpretação de código:** Os agentes podem executar códigos ou scripts para resolver problemas matemáticos, gerar relatórios ou realizar simulações.
- **Automação de fluxo de trabalho:** Automatizar fluxos de trabalho repetitivos ou com várias etapas integrando ferramentas como agendadores de tarefas, serviços de e-mail ou pipelines de dados.
- **Suporte ao cliente:** Os agentes podem interagir com sistemas de CRM, plataformas de suporte ou bases de conhecimento para resolver dúvidas dos usuários.
- **Geração e edição de conteúdo:** Os agentes podem usar ferramentas como verificadores gramaticais, resumidores de texto ou avaliadores de segurança de conteúdo para ajudar em tarefas de criação de conteúdo.

## Quais são os elementos/blocos de construção necessários para implementar o padrão de design de uso de ferramentas?

Esses blocos de construção permitem que o agente de IA execute uma ampla variedade de tarefas. Vamos conhecer os principais elementos necessários para implementar o Padrão de Design de Uso de Ferramentas:

- **Esquemas de função/e de ferramenta**: Definições detalhadas das ferramentas disponíveis, incluindo o nome da função, a finalidade, os parâmetros obrigatórios e os resultados esperados. Esses esquemas permitem que o LLM entenda quais ferramentas estão disponíveis e como criar solicitações válidas.

- **Lógica de execução de funções**: Define como e quando as ferramentas são invocadas com base na intenção do usuário e no contexto da conversa. Isso pode incluir módulos de planejamento, mecanismos de roteamento ou fluxos condicionais que determinam dinamicamente o uso das ferramentas.

- **Sistema de tratamento de mensagens**: Componentes que gerenciam o fluxo da conversa entre as entradas do usuário, as respostas do LLM, as chamadas de ferramentas e as saídas das ferramentas.

- **Estrutura de integração de ferramentas**: Infraestrutura que conecta o agente a várias ferramentas, sejam elas funções simples ou serviços externos complexos.

- **Tratamento de erros e validação**: Mecanismos para lidar com falhas na execução de ferramentas, validar parâmetros e gerenciar respostas inesperadas.

- **Gerenciamento de estado**: Acompanha o contexto da conversa, as interações anteriores com ferramentas e os dados persistentes para garantir a consistência em interações com várias etapas.

A seguir, vamos analisar a chamada de/função/ferramenta em mais detalhes.
 
### Chamada de função/e ferramenta

A chamada de função é a principal maneira de permitir que os modelos de linguagem de grande porte (LLMs) interajam com ferramentas. Você verá frequentemente os termos “função” e “ferramenta” usados de forma intercambiável, pois as “funções” são (blocos de código reutilizáveis) que os agentes usam para realizar tarefas. Para que o código de uma função seja invocado, um LLM precisa comparar a solicitação do usuário com a descrição da função. Para isso, um esquema contendo as descrições de todas as funções disponíveis é enviado ao LLM. Em seguida, o LLM seleciona a função mais apropriada para a tarefa e retorna seu nome e seus argumentos. A função selecionada é invocada, sua resposta é enviada de volta ao LLM, que usa as informações para responder à solicitação do usuário.

Para implementar a chamada de função para agentes, os desenvolvedores precisarão de:

1. Um modelo de LLM que ofereça suporte à chamada de função
2. Um esquema contendo as descrições das funções
3. O código de cada função descrita

Vamos usar o exemplo de como obter a hora atual em uma cidade para ilustrar:

1. **Inicializar um LLM que ofereça suporte à chamada de função:**

    Nem todos os modelos oferecem suporte à chamada de função, portanto, é importante verificar se o LLM que você está usando oferece esse suporte.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> oferece suporte à chamada de função. Podemos começar inicializando o cliente OpenAI com o Azure OpenAI **Responses API** (estável `/openai/v1/` endpoint — nenhum `api_version` é necessário). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Criar um esquema de função**:

    Em seguida, definiremos um esquema JSON que contém o nome da função, uma descrição do que ela faz e os nomes e as descrições de seus parâmetros.
    Depois, usaremos esse esquema e o passaremos ao cliente criado anteriormente, junto com a solicitação do usuário para encontrar a hora em San Francisco. É importante observar que um **chamada de ferramenta** é o que é retornado, **não** a resposta final à pergunta. Como mencionado anteriormente, o LLM retorna o nome da função que selecionou para a tarefa e os argumentos que serão passados a ela.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **O código da função necessário para realizar a tarefa:**

    Agora que o LLM escolheu qual função precisa ser executada, o código que realiza a tarefa precisa ser implementado e executado.
    Podemos implementar o código para obter a hora atual em Python. Também precisaremos escrever o código para extrair o nome e os argumentos de response_message para obter o resultado final.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

A chamada de função está no centro da maioria, senão de todos, os designs de uso de ferramentas por agentes. No entanto, às vezes pode ser difícil implementá-la do zero.
Como aprendemos na [Aula 2](../../../02-explore-agentic-frameworks) as estruturas para agentes fornecem blocos de construção prontos para implementar o uso de ferramentas.
 
## Exemplos de uso de ferramentas com estruturas para agentes

Veja alguns exemplos de como implementar o Padrão de Design de Uso de Ferramentas com diferentes estruturas para agentes:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> é uma estrutura de IA de código aberto para criar agentes de IA. Ela simplifica o processo de uso da chamada de função, permitindo que você defina ferramentas como funções Python com o `@tool` decorador. A estrutura gerencia a comunicação de ida e volta entre o modelo e seu código. Ela também fornece acesso a ferramentas pré-criadas, como File Search e Code Interpreter, por meio de `FoundryChatClient`.

O diagrama a seguir ilustra o processo de chamada de função com o Microsoft Agent Framework:

![chamada de função](../../../translated_images/pt-BR/functioncalling-diagram.a84006fc287f6014.webp)

No Microsoft Agent Framework, as ferramentas são definidas como funções decoradas. Podemos transformar a `get_current_time` função que vimos anteriormente em uma ferramenta usando o `@tool` decorador. A estrutura serializa automaticamente a função e seus parâmetros, criando o esquema a ser enviado ao LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Ferramentas de um servidor MCP

As ferramentas não precisam ser funções do seu próprio código. Um servidor que implementa o Model Context Protocol (MCP, abordado na [Aula 11](../11-agentic-protocols/README.md)) publica suas ferramentas junto com os respectivos esquemas, e a estrutura pode carregá-las da mesma forma que serializa uma função decorada. `MCPStreamableHTTPTool` conecta-se a esse tipo de servidor por HTTP, lê os esquemas das ferramentas e os disponibiliza ao modelo junto com quaisquer ferramentas locais.

O exemplo abaixo usa o servidor de pesquisa na Web hospedado pela <a href="https://keenable.ai" target="_blank">Keenable</a>. Seu uso é gratuito e não exige conta nem chave de API (as solicitações têm limite de taxa por IP), portanto, as únicas credenciais necessárias são as do seu modelo. Como acontece com qualquer ferramenta remota, as consultas geradas pelo modelo são enviadas a esse servidor.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

O servidor publica duas ferramentas, `search_web_pages` e `fetch_page_content`. Quando uma pergunta exige informações atuais, o modelo chama `search_web_pages`, recebe títulos, URLs e trechos de texto e redige a resposta com base neles, seguindo o mesmo ciclo do `get_current_time` exemplo acima.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) é um serviço gerenciado, não uma segunda estrutura para agentes. O local onde uma ferramenta é executada faz diferença: o Foundry executa ferramentas hospedadas, como o Code Interpreter, enquanto seu aplicativo precisa executar uma chamada de função personalizada e retornar o resultado. Uma conversa pode armazenar o histórico entre turnos; a API clássica de thread/run não é necessária.

Imagine um analista de vendas na Contoso. Uma função local poderia recuperar os números de vendas autorizados. Em seguida, uma ferramenta hospedada poderia analisar esses números sem executar código gerado pelo modelo na estação de trabalho do analista.

![Serviço de agente em ação](../../../translated_images/pt-BR/agent-service-in-action.34fb465c9a84659e.webp)

O exemplo a seguir isola a etapa de análise usando números sintéticos. Ele chama diretamente a Responses API do projeto, sem criar um agente persistente. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) requer um modelo e uma região compatíveis e pode gerar uma cobrança separada pelo contêiner. Ele **não** é necessário para o notebook da aula.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Quais são as considerações especiais para usar o Padrão de Design de Uso de Ferramentas na criação de agentes de IA confiáveis?

Uma preocupação comum com o SQL gerado dinamicamente por LLMs é a segurança, especialmente o risco de injeção de SQL ou de ações maliciosas, como excluir ou adulterar o banco de dados. Embora essas preocupações sejam válidas, elas podem ser mitigadas de forma eficaz configurando corretamente as permissões de acesso ao banco de dados. Para a maioria dos bancos de dados, isso envolve configurá-lo como somente leitura. Em serviços de banco de dados como PostgreSQL ou Azure SQL, o aplicativo deve receber uma função (SELECT) somente leitura.

Executar o aplicativo em um ambiente seguro aumenta ainda mais a proteção. Em cenários empresariais, os dados geralmente são extraídos e transformados de sistemas operacionais em um banco de dados ou data warehouse somente leitura, com um esquema fácil de usar. Essa abordagem garante que os dados estejam seguros e otimizados para desempenho e acessibilidade, além de restringir o acesso do aplicativo a somente leitura.

## Códigos de exemplo

Conclua a [configuração do notebook do Foundry](../00-course-setup/README.md#verify-your-setup). O notebook Python usa funções de ferramenta locais; não precisa de um servidor de ferramentas remoto nem de uma chave de API do modelo.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Ainda tem dúvidas sobre os padrões de design de uso de ferramentas?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar do horário de atendimento e tirar suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop do Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop multiagente Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Visão geral do Microsoft Agent Framework</a>

## Teste rápido deste agente (Opcional)

Depois de aprender a implantar agentes na [Aula 16](../16-deploying-scalable-agents/README.md), você poderá fazer um teste rápido desta aula para verificar se o agente `TravelToolAgent` (ainda chama suas ferramentas e responde?) com [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como executá-lo.

## Aula anterior

[Compreendendo os padrões de design agêntico](../03-agentic-design-patterns/README.md)

## Próxima aula

[RAG agêntico](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->