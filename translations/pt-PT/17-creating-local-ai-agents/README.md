# Criar agentes de IA locais com o Microsoft Foundry Local e o Qwen

![Criar agentes de IA locais](../../../translated_images/pt-PT/lesson-17-thumbnail.f86434c595a408fc.webp)

Na lição anterior, os agentes foram dimensionados *para cima* para a cloud. Nesta, trazemo-los *para baixo* para uma única máquina. No final, terá um assistente de engenharia funcional que raciocina, utiliza ferramentas, lê os seus ficheiros e pesquisa a sua documentação — **sem uma única chamada de inferência à cloud.**

Porque haveria de querer isso? Há três razões que surgem constantemente no trabalho real de engenharia:

- **Privacidade.** O código e os documentos nunca saem da máquina. Nenhum prompt, excerto ou dado de cliente atravessa os limites da rede.
- **Custo.** A inferência local não tem custos por token. Pode iterar o dia todo pelo preço da eletricidade.
- **Modo offline.** Num avião, numa instalação segura ou durante uma falha, o agente continua a funcionar.

A contrapartida é trocar um modelo de ponta na cloud por um **Modelo de Linguagem Pequeno (SLM)** executado no seu CPU, GPU ou NPU. Esta lição aborda a criação de agentes que sejam *bons* dentro dessa limitação, em vez de fingir que ela não existe.

## Introdução

Esta lição aborda:

- **Modelos de Linguagem Pequenos (SLMs)** — o que são, em que se destacam e em que não se destacam.
- **Microsoft Foundry Local** — um ambiente de execução que transfere e disponibiliza modelos no dispositivo através de uma **API compatível com a OpenAI**.
- **Modelos Qwen com chamada de funções** — SLMs que geram chamadas a ferramentas de forma fiável, tornando assim possíveis os *agentes* (e não apenas o chat local) .
- **Ferramentas locais, RAG local e MCP local** — dotar o agente de capacidades sem recorrer à cloud.
- **Padrões híbridos** — quando manter tudo local e quando recorrer à cloud.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Explicar as vantagens e desvantagens dos SLMs e escolher casos de utilização adequados para agentes locais.
- Executar localmente um modelo Qwen com o Foundry Local e estabelecer ligação através do endpoint compatível com a OpenAI.
- Criar um agente que utiliza ferramentas e é executado inteiramente na sua estação de trabalho.
- Adicionar RAG local aos seus próprios documentos, utilizando uma base de dados vetorial local (Chroma).
- Ligar o agente a um servidor MCP local e ponderar arquiteturas híbridas entre sistemas locais e a/cloud.

## Pré-requisitos

Esta lição pressupõe que concluiu as lições anteriores e que está à vontade com:

- [Utilização de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agentic](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos agentic / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Também precisará de:

- Uma estação de trabalho de desenvolvimento. **8 GB de RAM é um mínimo realista**; 16 GB ou mais é confortável. Uma GPU ou NPU é útil, mas não obrigatória.
- **Microsoft Foundry Local** instalado (consulte a secção de configuração abaixo).
- Python 3.12 ou posterior e os pacotes do repositório [`requirements.txt`](../../../requirements.txt), além de `foundry-local-sdk` (2.x), `openai`, e `chromadb` para esta lição.

## Modelos de Linguagem Pequenos: a ferramenta certa para o trabalho local

Um modelo de ponta na cloud tem centenas de milhares de milhões de parâmetros e um centro de dados por trás. Um SLM tem alguns milhares de milhões de parâmetros e tem de caber na RAM do seu portátil. Esta diferença define claramente as expectativas.

**Os SLMs são bons em:**

- Tarefas estruturadas e delimitadas — classificação, extração e resumo de um documento conhecido.
- **Chamada de ferramentas** — decidir que função chamar e com que argumentos.
- Iteração rápida, económica e privada com os seus próprios dados.

**Os SLMs são menos fortes em:**

- Raciocínio aberto com várias etapas sobre um contexto extenso.
- Conhecimento geral abrangente (viram menos e esquecem mais).

A estratégia vencedora para agentes locais é, por isso: **deixar o SLM orquestrar e deixar as ferramentas fazer o trabalho pesado.** O modelo não precisa de *conhecer* a sua base de código — precisa de saber quando chamar `read_file` e `search_docs`. Isto tira partido direto dos pontos fortes de um SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**O Microsoft Foundry Local** é um ambiente de execução leve que transfere, gere e disponibiliza modelos inteiramente na sua máquina. A funcionalidade mais importante para nós é expor um **endpoint HTTP compatível com a OpenAI** — o que significa que o SDK da OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam com ele, bastando alterar o `base_url`. Tudo o que aprendeu sobre a criação de agentes se aplica diretamente; só o endpoint passa da cloud para `localhost`.

O Foundry Local também seleciona automaticamente a versão mais adequada do modelo para o seu hardware — uma versão para CPU, uma versão CUDA para/GPU ou uma versão para NPU —, pelo que não precisa de otimizar manualmente para cada máquina.

### Configuração

Instale o Foundry Local (consulte a [documentação](https://learn.microsoft.com/azure/foundry-local/get-started) do seu sistema operativo), e confirme que funciona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Quando o serviço estiver em execução, terá um endpoint local compatível com a OpenAI (normalmente `http://localhost:PORT/v1`). O notebook utiliza o `foundry-local-sdk` para transferir e carregar o modelo e iniciar o próprio endpoint, e depois obtém o URL a partir do SDK, pelo que não precisa de definir a porta manualmente.

## Chamada de funções com Qwen: porque é importante

Um agente só é um agente se puder chamar ferramentas. Muitos SLMs conseguem conversar, mas produzem chamadas a ferramentas pouco fiáveis e malformadas. **Os** modelos Qwen são treinados para a chamada de funções e geram estruturas de chamadas a ferramentas bem formadas de forma consistente — exatamente o que transforma um modelo de chat local num *agente*.

O fluxo é o ciclo de chamada de ferramentas padrão que já conhece, simplesmente executado no dispositivo:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG local

A pesquisa de documentação é onde os agentes locais demonstram o seu valor. Em vez de esperar que o SLM tenha memorizado a documentação da sua framework, incorpore essa documentação numa **base de dados vetorial local** e deixe o agente obter os segmentos relevantes quando necessário.

Utilizamos o **Chroma**, um arquivo vetorial incorporado que é executado no próprio processo, sem servidor para gerir. Todo o pipeline é local: modelo de incorporação local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão de RAG agentic da Lição 5 — a única diferença é que todos os componentes são executados na sua máquina.

## Servidores MCP locais

[O MCP](../11-agentic-protocols/README.md) é um protocolo de transporte, não um serviço na cloud. Um servidor MCP pode ser executado como um processo local em `stdio`, disponibilizando ferramentas ao agente através do protocolo padrão. Isto permite reutilizar o ecossistema crescente de servidores MCP — acesso ao sistema de ficheiros, operações Git, consultas a bases de dados — inteiramente offline.

A segurança é diferente da que existe na cloud, mas não está ausente: um servidor MCP local continua a ser executado com as permissões do seu utilizador, por isso limite aquilo a que pode aceder (a um diretório de projeto, e não a toda a pasta pessoal) e trate os respetivos resultados como dados de entrada que têm de ser validados.

## Padrões híbridos entre cloud e ambiente local

Dar prioridade ao ambiente local não significa usar apenas o ambiente local. Os sistemas maduros encaminham pedidos de acordo com a sensibilidade e a dificuldade:

| Situação | Onde é executado |
| --- | --- |
| Código sensível / dados ou modo offline | **SLM local** |
| Tarefa simples e delimitada | **SLM local** (económico e rápido) |
| Raciocínio complexo com várias etapas sobre dados não sensíveis | **Modelo na cloud** |
| Tudo, durante uma falha | **SLM local** (degradação graciosa) |

Isto reflete a ideia de **encaminhamento de modelos** da Lição 16 — com a diferença de que um dos «modelos» é agora a sua própria máquina. Uma arquitetura robusta recorre ao modelo local quando a cloud não está disponível, degradando a qualidade do agente em vez de o fazer falhar por completo.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Laboratório prático: um assistente de engenharia local

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e siga os passos. Vai criar um **assistente de engenharia local** que é executado inteiramente na sua estação de trabalho e consegue:

1. **Chamar ferramentas** — através da chamada de funções do Qwen com o Foundry Local.
2. **Realizar operações locais com ficheiros** — listar e ler ficheiros num diretório de projeto.
3. **Analisar código** — apresentar métricas básicas sobre um ficheiro de código-fonte.
4. **Pesquisar documentação** — RAG local numa pasta de documentação com o Chroma.
5. **Utilizar MCP** — ligar-se a um servidor MCP local (com a possibilidade de ignorar esta etapa se não houver nenhum configurado).

Não é utilizada inferência na cloud em nenhum momento.

### Passo a passo

O assistente liga-se ao Foundry Local através do endpoint compatível com a OpenAI, pelo que o código do agente é quase idêntico ao das lições sobre a cloud — só muda o cliente:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

As ferramentas são funções Python normais, limitadas a um diretório de projeto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Repare na verificação da sandbox — mesmo localmente, uma ferramenta que leia caminhos arbitrários representa um risco. O notebook limita todas as ferramentas a uma única raiz de projeto.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de avançar para o trabalho.

**1. Indique duas razões concretas para executar um agente localmente em vez de na cloud.**

<details>
<summary>Resposta</summary>

Quaisquer duas das seguintes: **privacidade** (o código e os dados nunca saem da máquina), **custo** (sem custos de inferência por token), e **capacidade de funcionamento offline** (funciona sem rede — num avião, numa instalação segura ou durante uma falha). As restrições de/conformidade regulamentar que proíbem o envio de dados para fora do dispositivo são uma razão frequente para privilegiar a privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e as respetivas ferramentas num agente local, e porquê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir que ferramenta chamar e com que argumentos) e deixe as **ferramentas fazer o trabalho pesado** (ler ficheiros, obter documentação, calcular resultados). Os SLMs são bons a tomar decisões delimitadas, como escolher ferramentas, mas são menos fortes em conhecimento abrangente e raciocínio longo com várias etapas; por isso, recorrer às ferramentas tira partido dos seus pontos fortes.
</details>

**3. O que permite reutilizar código de agentes na cloud com o Foundry Local?**

<details>
<summary>Resposta</summary>

O Foundry Local expõe um **endpoint HTTP compatível com a OpenAI**. O SDK da OpenAI e o cliente OpenAI do Agent Framework funcionam com ele, alterando apenas o `base_url` (e utilizando uma chave de API local fictícia). Todo o restante código do agente permanece igual.
</details>

**4. Porque utilizamos especificamente um modelo Qwen com chamada de funções em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente tem de produzir **chamadas a ferramentas**. fiáveis e bem formadas. Muitos SLMs conseguem conversar, mas geram estruturas de chamadas a ferramentas malformadas ou inconsistentes. Os modelos Qwen são treinados para a chamada de funções e produzem chamadas a ferramentas consistentes, o que transforma um modelo de chat local num agente local funcional.
</details>

**5. No pipeline de RAG local, que componentes são executados na máquina?**

<details>
<summary>Resposta</summary>

Todos: o modelo de incorporação, a base de dados vetorial (Chroma, no disco), a etapa de recuperação e o SLM. Os documentos são incorporados, armazenados e recuperados localmente, e analisados por um modelo local — nenhum componente acede à cloud.
</details>

**6. Um servidor MCP local é executado na sua máquina. Isso torna-o automaticamente seguro? Que precaução deve tomar na mesma?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local é executado com as permissões do seu utilizador, pelo que pode aceder a tudo aquilo a que você pode aceder. Limite o acesso ao que for necessário (por exemplo, a um único diretório de projeto, em vez de toda a pasta pessoal) e trate os resultados como dados de entrada que devem ser validados antes de agir com base neles.
</details>

**7. Descreva uma regra sensata de encaminhamento híbrido que inclua um modelo local.**

<details>
<summary>Resposta</summary>

Encaminhe pedidos sensíveis ou offline para o SLM local; encaminhe tarefas simples e delimitadas para o SLM local, por motivos de rapidez e custo; encaminhe pedidos de raciocínio complexo com várias etapas sobre dados não sensíveis para um modelo na cloud; e recorra ao SLM local se a cloud não estiver disponível, para que o agente degrade graciosamente em vez de falhar. Isto é encaminhamento de modelos (Lição 16) com a máquina local a funcionar como um dos modelos.
</details>

**8. Qual é uma quantidade mínima realista de RAM para executar o agente local desta lição e o que permite fazer ter mais RAM?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** é um mínimo realista; 16 GB ou mais é confortável. Mais RAM permite executar modelos maiores e mais capazes e manter mais contexto na memória. Uma GPU ou NPU acelera a inferência, mas não é obrigatória — o Foundry Local seleciona uma versão para CPU quando não há um acelerador disponível.
</details>

## Trabalho

Transforme o assistente de engenharia local num **revisor local de documentação** para um pequeno projeto à sua escolha (pode utilizar uma das pastas de lições deste repositório, se quiser).

A sua entrega deve:

1. **Indexar uma pasta real de documentação/de código** no Chroma (com pelo menos cinco ficheiros).
2. **Adicione uma `find_todos` ferramenta** que analisa o projeto à procura de `TODO`/`FIXME` comentários e os devolve com o ficheiro e o número da linha — mantendo a mesma verificação de sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta puramente RAG, outra que exija a leitura de um ficheiro específico e outra que exija encontrar TODOs.
4. **Meça-o**: cronometre cada uma das três respostas e registe os tempos numa célula Markdown. Comente se a latência é aceitável para o fluxo de trabalho pretendido.

Depois, escreva um breve parágrafo sobre **o que transferiria para a cloud e o que manteria localmente** para este revisor, e porquê. A avaliação incide sobre a correta interligação dos componentes locais e a solidez do seu raciocínio híbrido — não sobre a qualidade do modelo.

## Resumo

Nesta lição, criou um agente que é executado inteiramente na sua própria máquina:

- **Os SLMs** trocam abrangência por privacidade, custo e funcionamento offline — e destacam-se quando **orquestram ferramentas** em vez de conterem todo o conhecimento.
- **O Foundry Local** disponibiliza modelos no dispositivo através de um **endpoint compatível com OpenAI**, para que o código do agente na cloud possa ser transferido com uma alteração de uma linha.
- **Os modelos Qwen com chamadas de funções** permitem chamadas de ferramentas locais fiáveis — e, por conseguinte, tornam possíveis os *agentes* locais.
- **O RAG local** (Chroma) e o **MCP local** dão capacidades ao agente sem sair da máquina.
- **Os padrões híbridos** permitem encaminhar por sensibilidade e dificuldade, com uma alternativa local adequada em caso de falha.

Isto conclui o percurso de implementação: a Lição 16 fez escalar os agentes para o Microsoft Foundry, e esta lição reduziu a escala para uma única estação de trabalho. A próxima lição aborda a segurança dos agentes implementados.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentação do Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentação sobre chamadas de funções do Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto do Modelo (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de dados vetorial Chroma</a>

## Lição anterior

[Implementação de agentes escaláveis](../16-deploying-scalable-agents/README.md)

## Lição seguinte

[Proteger agentes de IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->