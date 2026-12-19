[![Como conceber bons agentes de IA](../../../translated_images/pt-PT/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Padrão de conceção de utilização de ferramentas

As ferramentas são interessantes porque permitem que os agentes de IA disponham de um leque mais vasto de capacidades. Em vez de o agente ter um conjunto limitado de ações que pode executar, a adição de uma ferramenta permite-lhe agora executar uma grande variedade de ações. Neste capítulo, vamos analisar o Padrão de Conceção de Utilização de Ferramentas, que descreve como os agentes de IA podem utilizar ferramentas específicas para atingir os seus objetivos.

## Introdução

Nesta lição, procuramos responder às seguintes perguntas:

- O que é o padrão de conceção de utilização de ferramentas?
- A que casos de utilização se pode aplicar?
- Quais são os elementos/blocos de construção necessários para implementar o padrão de conceção?
- Que considerações especiais devem ser tidas em conta ao utilizar o Padrão de Conceção de Utilização de Ferramentas para criar agentes de IA fiáveis?

## Objetivos de aprendizagem

Depois de concluir esta lição, será capaz de:

- Definir o Padrão de Conceção de Utilização de Ferramentas e a sua finalidade.
- Identificar casos de utilização aos quais o Padrão de Conceção de Utilização de Ferramentas se aplica.
- Compreender os elementos fundamentais necessários para implementar o padrão de conceção.
- Reconhecer as considerações necessárias para garantir a fiabilidade dos agentes de IA que utilizam este padrão de conceção.

## O que é o Padrão de Conceção de Utilização de Ferramentas?

O **Padrão de Conceção de Utilização de Ferramentas** centra-se em dar aos LLM a capacidade de interagir com ferramentas externas para atingir objetivos específicos. As ferramentas são código que um agente pode executar para realizar ações. Uma ferramenta pode ser uma função simples, como uma calculadora, ou uma chamada de API a um serviço de terceiros, como a consulta do preço de ações ou a previsão meteorológica. No contexto dos agentes de IA, as ferramentas são concebidas para serem executadas pelos agentes em resposta a **chamadas de função geradas pelo modelo**.

## A que casos de utilização se pode aplicar?

Os agentes de IA podem utilizar ferramentas para concluir tarefas complexas, obter informações ou tomar decisões. O padrão de conceção de utilização de ferramentas é frequentemente utilizado em cenários que exigem interação dinâmica com sistemas externos, como bases de dados, serviços Web ou interpretadores de código. Esta capacidade é útil para vários casos de utilização, incluindo:

- **Obtenção dinâmica de informações:** Os agentes podem consultar APIs ou bases de dados externas para obter dados atualizados (por exemplo, consultar uma base de dados SQLite para análise de dados, obter preços de ações ou informações meteorológicas).
- **Execução e interpretação de código:** Os agentes podem executar código ou scripts para resolver problemas matemáticos, gerar relatórios ou realizar simulações.
- **Automatização de fluxos de trabalho:** Automatizar fluxos de trabalho repetitivos ou com várias etapas através da integração de ferramentas como agendadores de tarefas, serviços de correio eletrónico ou pipelines de dados.
- **Apoio ao cliente:** Os agentes podem interagir com sistemas CRM, plataformas de gestão de pedidos de suporte ou bases de conhecimento para resolver as questões dos utilizadores.
- **Geração e edição de conteúdos:** Os agentes podem utilizar ferramentas como verificadores gramaticais, resumidores de texto ou avaliadores de segurança de conteúdos para ajudar em tarefas de criação de conteúdos.

## Quais são os elementos/blocos de construção necessários para implementar o padrão de conceção de utilização de ferramentas?

Estes blocos de construção permitem que o agente de IA execute uma grande variedade de tarefas. Vejamos os elementos fundamentais necessários para implementar o Padrão de Conceção de Utilização de Ferramentas:

- **Esquemas de funções/e ferramentas**: Definições detalhadas das ferramentas disponíveis, incluindo o nome da função, a finalidade, os parâmetros obrigatórios e os resultados esperados. Estes esquemas permitem que o LLM compreenda que ferramentas estão disponíveis e como construir pedidos válidos.

- **Lógica de execução de funções**: Define como e quando as ferramentas são invocadas com base na intenção do utilizador e no contexto da conversa. Pode incluir módulos de planeamento, mecanismos de encaminhamento ou fluxos condicionais que determinam dinamicamente a utilização das ferramentas.

- **Sistema de gestão de mensagens**: Componentes que gerem o fluxo da conversa entre as entradas do utilizador, as respostas do LLM, as chamadas de ferramentas e os resultados das ferramentas.

- **Estrutura de integração de ferramentas**: Infraestrutura que liga o agente a várias ferramentas, sejam funções simples ou serviços externos complexos.

- **Tratamento de erros e validação**: Mecanismos para tratar falhas na execução de ferramentas, validar parâmetros e gerir respostas inesperadas.

- **Gestão de estado**: Acompanha o contexto da conversa, as interações anteriores com ferramentas e os dados persistentes para garantir a consistência ao longo de interações com várias mensagens.

Em seguida, vamos analisar as chamadas de/funções e ferramentas com mais detalhe.
 
### Chamada de/funções e ferramentas

A chamada de funções é a principal forma de permitir que os modelos de linguagem de grande dimensão (LLM) interajam com ferramentas. É frequente ver «função» e «ferramenta» utilizadas como sinónimos, porque as «funções» (blocos de código reutilizáveis) são as «ferramentas» que os agentes utilizam para realizar tarefas. Para que o código de uma função seja invocado, um LLM tem de comparar o pedido do utilizador com a descrição da função. Para isso, é enviado ao LLM um esquema que contém as descrições de todas as funções disponíveis. Em seguida, o LLM seleciona a função mais adequada à tarefa e devolve o respetivo nome e argumentos. A função selecionada é invocada e a sua resposta é enviada de volta ao LLM, que utiliza as informações para responder ao pedido do utilizador.

Para implementar a chamada de funções para agentes, os programadores precisam de:

1. Um modelo LLM que suporte a chamada de funções
2. Um esquema com as descrições das funções
3. O código de cada função descrita

Vejamos o exemplo de obtenção da hora atual numa cidade:

1. **Inicializar um LLM que suporte a chamada de funções:**

    Nem todos os modelos suportam a chamada de funções, por isso é importante verificar se o LLM que está a utilizar a suporta.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> suporta a chamada de funções. Podemos começar por inicializar o cliente OpenAI para o Azure OpenAI **API Responses** (o ponto de extremidade estável `/openai/v1/` — sem necessidade de `api_version` —). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Criar um esquema de função**:

    Em seguida, vamos definir um esquema JSON que contém o nome da função, uma descrição do que a função faz e os nomes e as descrições dos respetivos parâmetros.
    Depois, vamos utilizar este esquema e passá-lo ao cliente criado anteriormente, juntamente com o pedido do utilizador para saber a hora em São Francisco. É importante notar que o que é devolvido é uma **chamada de ferramenta** e **não** a resposta final à pergunta. Como referido anteriormente, o LLM devolve o nome da função que selecionou para a tarefa e os argumentos que lhe serão transmitidos.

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

    Agora que o LLM escolheu a função a executar, é necessário implementar e executar o código que realiza a tarefa.
    Podemos implementar em Python o código para obter a hora atual. Também teremos de escrever o código para extrair o nome e os argumentos de response_message para obter o resultado final.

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

A chamada de funções está no centro da maioria, se não de todos, os designs de utilização de ferramentas por agentes. No entanto, por vezes pode ser difícil implementá-la de raiz.
Como aprendemos na [Lição 2](../../../02-explore-agentic-frameworks) as estruturas de agentes fornecem blocos de construção pré-criados para implementar a utilização de ferramentas.
 
## Exemplos de utilização de ferramentas com estruturas de agentes

Eis alguns exemplos de como pode implementar o Padrão de Conceção de Utilização de Ferramentas com diferentes estruturas de agentes:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> é uma estrutura de IA de código aberto para criar agentes de IA. Simplifica o processo de utilização da chamada de funções, permitindo-lhe definir ferramentas como funções Python com o `@tool` decorador. A estrutura gere a comunicação entre o modelo e o seu código. Também fornece acesso a ferramentas pré-criadas, como a Pesquisa de Ficheiros e o Interpretador de Código, através de `FoundryChatClient`.

O diagrama seguinte ilustra o processo de chamada de funções com o Microsoft Agent Framework:

![chamada de funções](../../../translated_images/pt-PT/functioncalling-diagram.a84006fc287f6014.webp)

No Microsoft Agent Framework, as ferramentas são definidas como funções decoradas. Podemos converter a `get_current_time` função que vimos anteriormente numa ferramenta utilizando o `@tool` decorador. A estrutura serializa automaticamente a função e os respetivos parâmetros, criando o esquema a enviar ao LLM.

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

As ferramentas não têm de ser funções no seu próprio código. Um servidor que comunica através do Model Context Protocol (MCP, abordado na [Lição 11](../11-agentic-protocols/README.md)) disponibiliza as ferramentas juntamente com os respetivos esquemas, e a estrutura pode carregá-los da mesma forma que serializa uma função decorada. `MCPStreamableHTTPTool` liga-se a esse servidor através de HTTP, lê os esquemas das ferramentas e apresenta-os ao modelo juntamente com quaisquer ferramentas locais.

O exemplo abaixo utiliza o servidor de pesquisa na Web alojado pela <a href="https://keenable.ai" target="_blank">Keenable</a>. A utilização é gratuita e não requer conta nem chave de API (os pedidos estão sujeitos a limites de taxa por endereço IP), pelo que as únicas credenciais de que precisa são as do modelo. Tal como acontece com qualquer ferramenta remota, as consultas formuladas pelo modelo são enviadas para esse servidor.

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

O servidor disponibiliza duas ferramentas, `search_web_pages` e `fetch_page_content`. Quando uma pergunta exige informações atuais, o modelo chama `search_web_pages`, recebe títulos, URLs e excertos de texto e formula a resposta com base neles, seguindo o mesmo ciclo do `get_current_time` exemplo acima.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) é um serviço gerido, não uma segunda estrutura de agentes. A localização onde uma ferramenta é executada é importante: o Foundry executa ferramentas alojadas, como o Interpretador de Código, enquanto a sua aplicação tem de executar uma chamada de função personalizada e devolver o respetivo resultado. Uma conversa pode armazenar o histórico entre interações; a API clássica de/execução de threads não é necessária.

Imagine um analista de vendas na Contoso. Uma função local poderia obter os valores de vendas autorizados. Em seguida, uma ferramenta alojada poderia analisar esses valores sem executar código gerado pelo modelo na estação de trabalho do analista.

![O serviço de agentes em ação](../../../translated_images/pt-PT/agent-service-in-action.34fb465c9a84659e.webp)

O exemplo seguinte isola a etapa de análise utilizando valores sintéticos. Chama diretamente a API Responses do projeto, sem criar um agente persistente. [Interpretador de Código](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) requer um modelo e uma região suportados e pode implicar um custo adicional pela utilização do contentor. Não é **obrigatório** para o bloco de notas desta lição.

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

## Que considerações especiais devem ser tidas em conta ao utilizar o Padrão de Conceção de Utilização de Ferramentas para criar agentes de IA fiáveis?

Uma preocupação frequente com o SQL gerado dinamicamente por LLM é a segurança, em particular o risco de injeção de SQL ou de ações maliciosas, como eliminar ou adulterar a base de dados. Embora estas preocupações sejam válidas, podem ser eficazmente mitigadas através da configuração adequada das permissões de acesso à base de dados. Na maioria das bases de dados, isso implica configurar a base de dados como só de leitura. Para serviços de bases de dados como PostgreSQL ou Azure SQL, a aplicação deve receber uma função (SELECT) só de leitura.

A execução da aplicação num ambiente seguro reforça ainda mais a proteção. Em cenários empresariais, os dados são normalmente extraídos e transformados de sistemas operacionais para uma base de dados ou um armazém de dados só de leitura, com um esquema fácil de utilizar. Esta abordagem garante que os dados estão seguros e otimizados em termos de desempenho e acessibilidade, e que a aplicação dispõe de acesso restrito e só de leitura.

## Exemplos de código

Conclua a [configuração do bloco de notas do Foundry](../00-course-setup/README.md#verify-your-setup). O bloco de notas Python utiliza funções de ferramentas locais; não precisa de um servidor de ferramentas remoto nem de uma chave de API do modelo.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Tem mais perguntas sobre os padrões de conceção de utilização de ferramentas?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop do Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop multiagente Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Descrição geral do Microsoft Agent Framework</a>

## Testes rápidos deste agente (Opcional)

Depois de aprender a implementar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), pode fazer um teste rápido ao agente desta lição para verificar se `TravelToolAgent` (continua a chamar as ferramentas e a responder?) utilizando [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como o executar.

## Lição anterior

[Compreender os padrões de conceção de agentes](../03-agentic-design-patterns/README.md)

## Lição seguinte

[RAG agêntico](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->