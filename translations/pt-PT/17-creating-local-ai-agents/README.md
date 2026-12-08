# Criar agentes de IA locais com o Microsoft Foundry Local e o Qwen

![Criar agentes de IA locais](../../../translated_images/pt-PT/lesson-17-thumbnail.f86434c595a408fc.webp)

A lição anterior levou os agentes *para cima* até à nuvem. Esta traz-os *para baixo* para uma única máquina. No final, terá um assistente de engenharia funcional que raciocina, chama ferramentas, lê os seus ficheiros e pesquisa a sua documentação — **sem uma única chamada de inferência na nuvem.**

Porquê fazer isto? Há três razões que surgem constantemente no trabalho de engenharia:

- **Privacidade.** O código e os documentos nunca saem da máquina. Nenhum prompt, excerto de código ou dado de clientes atravessa a fronteira da rede.
- **Custo.** A inferência local não tem custos por token. Pode iterar durante todo o dia pelo preço da eletricidade.
- **Funcionamento offline.** Num avião, numa instalação segura ou durante uma falha de serviço, o agente continua a funcionar.

A contrapartida é trocar um modelo de ponta na nuvem por um **modelo de linguagem pequeno (SLM)** executado na sua CPU, GPU ou NPU. Esta lição trata de criar agentes que sejam *bons* dentro dessa limitação, em vez de fingir que ela não existe.

## Introdução

Esta lição aborda:

- **Modelos de linguagem pequenos (SLMs)** — o que são, onde se destacam e onde não se destacam.
- **Microsoft Foundry Local** — um ambiente de execução que descarrega e disponibiliza modelos no dispositivo através de uma **API compatível com OpenAI**.
- **Modelos Qwen com chamada de funções** — SLMs que produzem chamadas de ferramentas fiáveis, permitindo assim a existência de *agentes* (e não apenas chat) locais.
- **Ferramentas locais, RAG local e MCP local** — para dar capacidades ao agente sem recorrer à nuvem.
- **Padrões híbridos** — quando manter as operações locais e quando recorrer à nuvem.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá:

- Explicar os compromissos associados aos SLMs e escolher casos de utilização adequados para agentes locais.
- Disponibilizar um modelo Qwen localmente com o Foundry Local e ligar-se ao mesmo através do endpoint compatível com OpenAI.
- Criar um agente capaz de chamar ferramentas que seja executado inteiramente na sua estação de trabalho.
- Adicionar RAG local sobre os seus próprios documentos utilizando uma base de dados vetorial local (Chroma).
- Ligar o agente a um servidor MCP local e analisar arquiteturas híbridas entre o ambiente local/a nuvem.

## Pré-requisitos

Esta lição pressupõe que concluiu as lições anteriores e está familiarizado com:

- [Utilização de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Também precisará de:

- Uma estação de trabalho para desenvolvimento. **8 GB de RAM são um mínimo realista**; 16 GB ou mais permitem trabalhar confortavelmente. Uma GPU ou NPU ajuda, mas não é obrigatória.
- **Microsoft Foundry Local** instalado (consulte a secção de configuração abaixo).
- Python 3.12+ e os pacotes do repositório [`requirements.txt`](../../../requirements.txt), mais `foundry-local-sdk` (2.x), `openai`, e `chromadb` para esta lição.

## Modelos de linguagem pequenos: a ferramenta certa para trabalho local

Um modelo de ponta na nuvem tem centenas de milhares de milhões de parâmetros e um centro de dados por trás. Um SLM tem alguns milhares de milhões de parâmetros e tem de caber na RAM do seu portátil. Esta diferença estabelece expectativas claras.

**Os SLMs são bons em:**

- Tarefas estruturadas e delimitadas — classificação, extração e resumo de um documento conhecido.
- **Chamada de ferramentas** — decidir que função chamar e com que argumentos.
- Iteração rápida, económica e privada sobre os seus próprios dados.

**Os SLMs são menos eficazes em:**

- Raciocínio aberto com várias etapas sobre um contexto extenso.
- Conhecimento geral abrangente (viram menos informação e esquecem mais).

A estratégia vencedora para agentes locais é, portanto: **deixar o SLM orquestrar e as ferramentas fazerem o trabalho pesado.** O modelo não precisa de *conhecer* a sua base de código — precisa de saber quando chamar `read_file` e `search_docs`. Isto aproveita diretamente os pontos fortes de um SLM.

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

**Microsoft Foundry Local** é um ambiente de execução leve que descarrega, gere e disponibiliza modelos inteiramente na sua máquina. A sua funcionalidade mais importante para nós é a disponibilização de um **endpoint HTTP compatível com OpenAI** — o que significa que o SDK da OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam com este endpoint alterando apenas `base_url`. Tudo o que aprendeu sobre a criação de agentes aplica-se diretamente; apenas o endpoint passa da nuvem para `localhost`.

O Foundry Local também escolhe automaticamente a melhor versão compilada de um modelo para o seu hardware — uma versão para CPU, uma para CUDA/GPU ou uma para NPU — para que não tenha de otimizar manualmente para cada máquina.

### Configuração

Instale o Foundry Local (consulte a [documentação](https://learn.microsoft.com/azure/foundry-local/get-started) para o seu sistema operativo), e confirme que funciona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Assim que o serviço estiver em execução, tem um endpoint local compatível com OpenAI (normalmente `http://localhost:PORT/v1`). O notebook utiliza o `foundry-local-sdk` para descarregar e carregar o modelo e iniciar o próprio endpoint; em seguida, lê o URL a partir do SDK, pelo que não precisa de fixar a porta no código.

## Chamada de funções com Qwen: por que é importante

Um agente só é verdadeiramente um agente se puder chamar ferramentas. Muitos SLMs conseguem conversar, mas produzem chamadas de ferramentas pouco fiáveis e malformadas. **Qwen** são treinados para chamar funções e produzem consistentemente estruturas de chamadas de ferramentas bem formadas — é precisamente isso que transforma um modelo de chat local num *agente*.

O fluxo é o ciclo habitual de chamadas de ferramentas que já conhece, mas executado no dispositivo:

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

A pesquisa na documentação é uma das áreas em que os agentes locais demonstram o seu valor. Em vez de esperar que o SLM tenha memorizado a documentação da sua framework, converta-a em embeddings e guarde-os numa **base de dados vetorial local** e deixe o agente recuperar os excertos relevantes quando necessário.

Utilizamos o **Chroma**, um repositório vetorial incorporado que é executado no mesmo processo, sem necessidade de gerir um servidor. O pipeline é inteiramente local: modelo de embeddings local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão de RAG agêntico da Lição 5 — a única diferença é que todos os componentes são executados na sua máquina.

## Servidores MCP locais

[MCP](../11-agentic-protocols/README.md) é um mecanismo de transporte, não um serviço na nuvem. Um servidor MCP pode ser executado como processo local em `stdio`, disponibilizando ferramentas ao seu agente através do protocolo padrão. Isto permite reutilizar o crescente ecossistema de servidores MCP — acesso ao sistema de ficheiros, operações git, consultas a bases de dados — inteiramente offline.

A abordagem de segurança é diferente da usada na nuvem, mas não deixa de ser necessária: um servidor MCP local continua a ser executado com as permissões do seu utilizador, pelo que deve limitar aquilo a que pode aceder (um diretório de projeto, não toda a sua pasta pessoal) e tratar os seus resultados como entradas a validar.

## Padrões híbridos entre a nuvem e o ambiente local

Dar prioridade ao ambiente local não significa utilizá-lo exclusivamente. Os sistemas maduros encaminham os pedidos consoante a sensibilidade e a dificuldade:

| Situação | Onde é executado |
| --- | --- |
| Código sensível / dados sensíveis ou funcionamento offline | **SLM local** |
| Tarefa simples e delimitada | **SLM local** (económico, rápido) |
| Raciocínio difícil com várias etapas sobre dados não sensíveis | **Modelo na nuvem** |
| Tudo, durante uma falha de serviço | **SLM local** (degradação controlada) |

Isto reflete a ideia de **encaminhamento entre modelos** da Lição 16 — com a diferença de que um dos «modelos» é agora a sua própria máquina. Uma arquitetura robusta recorre ao modelo local quando a nuvem está indisponível, para que o agente perca qualidade em vez de falhar completamente.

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

## Exercício prático: um assistente de engenharia local

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e siga os passos. Vai criar um **assistente de engenharia local** que é executado inteiramente na sua estação de trabalho e consegue:

1. **Chamar ferramentas** — através da chamada de funções do Qwen com o Foundry Local.
2. **Efetuar operações locais sobre ficheiros** — listar e ler ficheiros num diretório de projeto.
3. **Analisar código** — apresentar métricas básicas de um ficheiro de código-fonte.
4. **Pesquisar documentação** — RAG local sobre uma pasta de documentação com o Chroma.
5. **Utilizar MCP** — ligar-se a um servidor MCP local (ignorando esta etapa sem falhar se nenhum estiver configurado).

A inferência na nuvem não é utilizada em nenhum momento.

### Guia passo a passo

O assistente liga-se ao Foundry Local através do endpoint compatível com OpenAI, pelo que o código do agente é quase idêntico ao das lições sobre a nuvem — apenas o cliente muda:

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

As ferramentas são funções Python comuns, limitadas a um diretório de projeto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Repare na verificação da sandbox — mesmo localmente, uma ferramenta que lê caminhos arbitrários representa um risco. O notebook limita todas as ferramentas a uma única raiz de projeto.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de passar ao trabalho proposto.

**1. Indique duas razões concretas para executar um agente localmente em vez de na nuvem.**

<details>
<summary>Resposta</summary>

Duas quaisquer das seguintes: **privacidade** (o código e os dados nunca saem da máquina), **custo** (sem custos de inferência por token), e **capacidade de funcionar offline** (funciona sem rede — num avião, numa instalação segura ou durante uma falha de serviço). As restrições regulamentares/de conformidade que proíbem o envio de dados para fora do dispositivo são uma razão frequente para privilegiar a privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e as suas ferramentas num agente local, e porquê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir que ferramenta chamar e com que argumentos) e deixe as **ferramentas fazerem o trabalho pesado** (ler ficheiros, recuperar documentação, calcular resultados). Os SLMs são eficazes em decisões delimitadas, como a seleção de ferramentas, mas menos eficazes em conhecimento abrangente e raciocínio longo com várias etapas, pelo que recorrer a ferramentas aproveita os seus pontos fortes.
</details>

**3. O que torna possível reutilizar código de agentes na nuvem com o Foundry Local?**

<details>
<summary>Resposta</summary>

O Foundry Local disponibiliza um **endpoint HTTP compatível com OpenAI**. O SDK da OpenAI e o cliente OpenAI do Agent Framework funcionam com este endpoint alterando apenas `base_url` (e utilizando uma chave API local de substituição). Tudo o resto no código do agente permanece igual.
</details>

**4. Porque utilizamos especificamente um modelo Qwen com chamada de funções em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente tem de produzir **chamadas de ferramentas**. fiáveis e bem formadas. Muitos SLMs conseguem conversar, mas produzem estruturas de chamadas de ferramentas malformadas ou inconsistentes. Os modelos Qwen são treinados para chamar funções e produzem chamadas de ferramentas consistentes, o que transforma um modelo de chat local num agente local funcional.
</details>

**5. No pipeline de RAG local, que componentes são executados na máquina?**

<details>
<summary>Resposta</summary>

Todos: o modelo de embeddings, a base de dados vetorial (Chroma, em disco), a etapa de recuperação e o SLM. Os documentos são convertidos em embeddings localmente, armazenados localmente, recuperados localmente e analisados por um modelo local — nenhum componente recorre à nuvem.
</details>

**6. Um servidor MCP local é executado na sua máquina. Isso torna-o automaticamente seguro? Que precaução deve ainda tomar?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local é executado com as permissões do seu utilizador, pelo que pode aceder a tudo aquilo a que tem acesso. Limite-o ao que necessita (por exemplo, a um único diretório de projeto em vez de toda a sua pasta pessoal) e trate os seus resultados como entradas a validar antes de agir com base neles.
</details>

**7. Descreva uma regra sensata de encaminhamento híbrido que inclua um modelo local.**

<details>
<summary>Resposta</summary>

Encaminhe os pedidos sensíveis ou offline para o SLM local; encaminhe tarefas simples e delimitadas para o SLM local por razões de velocidade e custo; encaminhe raciocínio difícil com várias etapas sobre dados não sensíveis para um modelo na nuvem; e recorra ao SLM local se a nuvem estiver indisponível, para que o agente sofra uma degradação controlada em vez de falhar. Isto é encaminhamento entre modelos (Lição 16) com a máquina local como um dos modelos.
</details>

**8. Qual é um valor mínimo realista de RAM para executar o agente local desta lição e que vantagens traz mais RAM?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** são um mínimo realista; 16 GB ou mais permitem trabalhar confortavelmente. Mais RAM permite executar modelos maiores e mais capazes e manter mais contexto em memória. Uma GPU ou NPU acelera a inferência, mas não é obrigatória — o Foundry Local seleciona uma versão para CPU quando não há um acelerador disponível.
</details>

## Trabalho proposto

Expanda o assistente de engenharia local para criar um **revisor de documentação local** para um pequeno projeto à sua escolha (se quiser, utilize uma das pastas de lições deste repositório).

A sua entrega deve:

1. **Indexar uma pasta real de documentação/código** no Chroma (pelo menos cinco ficheiros).
2. **Adicione uma ferramenta `find_todos`** que analise o projeto à procura de comentários `TODO`/`FIXME` e os devolva com o ficheiro e o número da linha — mantendo a mesma verificação de sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta apenas de RAG, uma que exija a leitura de um ficheiro específico e uma que exija encontrar TODOs.
4. **Meça o desempenho**: cronometre cada uma das três respostas e anote os tempos numa célula Markdown. Comente se a latência é aceitável para o fluxo de trabalho que pretende.

Em seguida, escreva um parágrafo curto sobre **o que transferiria para a cloud e o que manteria local** para este revisor, e porquê. A avaliação incide sobre se os componentes locais estão corretamente ligados entre si e se o seu raciocínio híbrido é sólido — não sobre a qualidade do modelo.

## Resumo

Nesta lição, criou um agente que funciona inteiramente na sua própria máquina:

- **SLMs** trocam abrangência por privacidade, custo e funcionamento offline — e destacam-se quando **orquestram ferramentas**, em vez de armazenarem todo o conhecimento.
- O **Foundry Local** disponibiliza modelos no dispositivo através de um **endpoint compatível com OpenAI**, pelo que o código do seu agente na cloud pode ser transferido com uma alteração de uma linha.
- Os **modelos Qwen com chamada de funções** tornam fiável a chamada local de ferramentas — e, por conseguinte, possibilitam *agentes* locais.
- **RAG local** (Chroma) e **MCP local** dão capacidades ao agente sem que este saia da máquina.
- **Padrões híbridos** permitem encaminhar pedidos com base na sensibilidade e dificuldade, usando o sistema local como alternativa de contingência.

Isto conclui o percurso de implementação: a Lição 16 ampliou os agentes com o Microsoft Foundry, e esta lição reduziu-os a uma única estação de trabalho. A próxima lição aborda a segurança dos agentes implementados.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentação do Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentação da chamada de funções do Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de dados vetorial Chroma</a>

## Lição anterior

[Implementar agentes escaláveis](../16-deploying-scalable-agents/README.md)

## Lição seguinte

[Proteger agentes de IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->