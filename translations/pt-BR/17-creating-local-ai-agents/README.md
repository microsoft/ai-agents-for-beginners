# Criando agentes de IA locais usando Microsoft Foundry Local e Qwen

![Criando agentes de IA locais](../../../translated_images/pt-BR/lesson-17-thumbnail.f86434c595a408fc.webp)

A lição anterior escalou os agentes *para cima* para a nuvem. Esta os traz *para baixo* para uma única máquina. Ao final, você terá um assistente de engenharia funcional que raciocina, chama ferramentas, lê seus arquivos e pesquisa sua documentação — **sem fazer uma única chamada de inferência na nuvem.**

Por que você gostaria disso? Três motivos que surgem constantemente no trabalho real de engenharia:

- **Privacidade.** O código e os documentos nunca saem da máquina. Nenhum prompt, trecho de código ou dado de cliente atravessa a fronteira da rede.
- **Custo.** A inferência local não tem custo por token. Você pode iterar o dia todo pelo preço da eletricidade.
- **Offline.** No avião, em uma instalação segura ou durante uma interrupção, o agente continua funcionando.

A ressalva é que você troca um modelo de nuvem de ponta por um **modelo de linguagem pequeno (SLM)** executado na CPU, GPU ou NPU. Esta lição trata de criar agentes que sejam *bons* dentro dessa limitação, em vez de fingir que ela não existe.

## Introdução

Esta lição abordará:

- **Modelos de linguagem pequenos (SLMs)** — o que são, em que se destacam e onde não são tão bons.
- **Microsoft Foundry Local** — um ambiente de execução que baixa e disponibiliza modelos no dispositivo por meio de uma **API compatível com OpenAI**.
- **Modelos Qwen com chamadas de função** — SLMs que geram chamadas de ferramenta de forma confiável, o que torna os *agentes* (mais do que simples conversas locais) possíveis.
- **Ferramentas locais, RAG local e MCP local** — dando recursos ao agente sem recorrer à nuvem.
- **Padrões híbridos** — quando manter tudo local e quando recorrer à nuvem.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Explicar as compensações dos SLMs e escolher casos de uso apropriados para agentes locais.
- Disponibilizar um modelo Qwen localmente com o Foundry Local e conectá-lo por meio do endpoint compatível com OpenAI.
- Criar um agente com chamadas de ferramenta que seja executado inteiramente na sua estação de trabalho.
- Adicionar RAG local aos seus próprios documentos usando um banco de dados vetorial local (Chroma).
- Conectar o agente a um servidor MCP local e analisar arquiteturas híbridas local/e nuvem.

## Pré-requisitos

Esta lição pressupõe que você concluiu as lições anteriores e está familiarizado com:

- [Uso de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Você também precisará de:

- Uma estação de trabalho para desenvolvimento. **8 GB de RAM é um mínimo realista**; 16 GB ou mais oferecem conforto. Uma GPU ou NPU ajuda, mas não é obrigatória.
- **Microsoft Foundry Local** instalado (consulte a seção de configuração abaixo).
- Python 3.12 ou superior e os pacotes no repositório [`requirements.txt`](../../../requirements.txt), além de `foundry-local-sdk` (2.x), `openai`e `chromadb` para esta lição.

## Modelos de linguagem pequenos: a ferramenta certa para o trabalho local

Um modelo de nuvem de ponta tem centenas de bilhões de parâmetros e um centro de dados por trás dele. Um SLM tem alguns bilhões de parâmetros e precisa caber na RAM do seu laptop. Essa diferença define expectativas claras.

**Os SLMs são bons em:**

- Tarefas estruturadas e delimitadas — classificação, extração e resumo de um documento conhecido.
- **Chamadas de ferramenta** — decidir qual função chamar e com quais argumentos.
- Iteração rápida, barata e privada com seus próprios dados.

**Os SLMs são menos bons em:**

- Raciocínio aberto, com várias etapas, em grandes contextos.
- Conhecimento geral amplo (eles viram menos informações e esquecem mais).

A estratégia vencedora para agentes locais é, portanto: **deixar o SLM orquestrar e permitir que as ferramentas façam o trabalho pesado.** O modelo não precisa *conhecer* sua base de código — ele precisa saber quando chamar `read_file` e `search_docs`. Isso aproveita diretamente os pontos fortes de um SLM.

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

**Microsoft Foundry Local** é um ambiente de execução leve que baixa, gerencia e disponibiliza modelos inteiramente na sua máquina. Para nós, seu recurso mais importante é expor um **endpoint HTTP compatível com OpenAI** — o que significa que o SDK da OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam com ele, bastando alterar `base_url`. Tudo o que você aprendeu sobre a criação de agentes é aproveitado diretamente; apenas o endpoint sai da nuvem e vai para `localhost`.

O Foundry Local também escolhe automaticamente a versão mais adequada de um modelo para o seu hardware — uma versão para CPU, uma versão CUDA para/GPU ou uma versão para NPU — assim, você não precisa otimizar manualmente para cada máquina.

### Configuração

Instale o Foundry Local (consulte a [documentação](https://learn.microsoft.com/azure/foundry-local/get-started) do seu sistema operacional)e confirme se está funcionando:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Quando o serviço estiver em execução, você terá um endpoint local compatível com OpenAI (normalmente `http://localhost:PORT/v1`). O notebook usa o `foundry-local-sdk` para baixar e carregar o modelo e iniciar o próprio endpoint; em seguida, lê a URL do SDK, então você não precisa codificar a porta.

## Chamadas de função com Qwen: por que isso importa

Um agente só é um agente se puder chamar ferramentas. Muitos SLMs conseguem conversar, mas produzem chamadas de ferramenta pouco confiáveis e malformadas. **Os modelos** são treinados para chamadas de função e geram estruturas de chamadas de ferramenta bem-formadas de maneira consistente — exatamente o que transforma um modelo de conversa local em um *agente*.

O fluxo segue o ciclo padrão de chamadas de ferramenta que você já conhece, apenas executado no dispositivo:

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

A pesquisa na documentação é onde os agentes locais mostram seu valor. Em vez de torcer para que o SLM tenha memorizado a documentação do seu framework, você incorpora essa documentação a um **banco de dados vetorial local** e permite que o agente recupere os trechos relevantes sob demanda.

Usamos o **Chroma**, um banco vetorial incorporado que é executado no próprio processo, sem necessidade de gerenciar um servidor. Todo o pipeline é local: modelo de incorporação local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão de RAG agêntico da Lição 5 — a única diferença é que cada componente é executado na sua máquina.

## Servidores MCP locais

[O](../11-agentic-protocols/README.md) é um protocolo de transporte, não um serviço de nuvem. Um servidor MCP pode ser executado como um processo local em `stdio`, expondo ferramentas ao seu agente por meio do protocolo padrão. Isso permite reutilizar o ecossistema crescente de servidores MCP — acesso ao sistema de arquivos, operações do git, consultas a bancos de dados — inteiramente offline.

A postura de segurança é diferente da nuvem, mas não deixa de existir: um servidor MCP local ainda é executado com as permissões do seu usuário, portanto limite o que ele pode acessar (um diretório de projeto, não toda a sua pasta pessoal) e trate as saídas dele como entradas a serem validadas.

## Padrões híbridos de nuvem e execução local

Priorizar o ambiente local não significa usar somente recursos locais. Sistemas maduros direcionam as tarefas de acordo com a sensibilidade e a dificuldade:

| Situação | Onde é executado |
| --- | --- |
| Código confidencial / dados ou sem conexão | **SLM local** |
| Tarefa simples e delimitada | **SLM local** (barato, rápido) |
| Raciocínio difícil, com várias etapas, sobre dados não confidenciais | **Modelo de nuvem** |
| Tudo, durante uma interrupção | **SLM local** (degradação gradual) |

Isso reflete a ideia de **roteamento de modelos** da Lição 16 — com a diferença de que agora um dos “modelos” é a sua própria máquina. Um projeto robusto recorre ao ambiente local quando a nuvem está indisponível, então a qualidade do agente diminui em vez de ele simplesmente parar de funcionar.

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

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e siga as etapas. Você vai criar um **assistente de engenharia local** que é executado inteiramente na sua estação de trabalho e pode:

1. **Chamar ferramentas** — usando chamadas de função do Qwen por meio do Foundry Local.
2. **Realizar operações locais com arquivos** — listar e ler arquivos em um diretório de projeto.
3. **Analisar código** — gerar métricas básicas de um arquivo de código-fonte.
4. **Pesquisar documentação** — RAG local em uma pasta de documentação com o Chroma.
5. **Usar MCP** — conectar-se a um servidor MCP local (ignorando essa etapa de forma segura caso nenhum esteja configurado).

Nenhuma inferência na nuvem é usada em momento algum.

### Passo a passo

O assistente se conecta ao Foundry Local por meio do endpoint compatível com OpenAI, então o código do agente é quase idêntico ao das lições sobre nuvem — apenas o cliente muda:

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

As ferramentas são funções Python comuns, restritas a um diretório de projeto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Observe a verificação de isolamento — mesmo localmente, uma ferramenta que lê caminhos arbitrários é um risco. O notebook restringe todas as ferramentas a uma única raiz de projeto.

## Verificação de conhecimentos

Teste sua compreensão antes de passar à tarefa.

**1. Dê dois motivos concretos para executar um agente localmente em vez de na nuvem.**

<details>
<summary>Resposta</summary>

Quaisquer dois dos seguintes: **privacidade** (o código e os dados nunca saem da máquina), **custo** (não há cobrança de inferência por token), e **capacidade de funcionar offline** (funciona sem rede — no avião, em uma instalação segura ou durante uma interrupção). Restrições regulatórias de/conformidade que proíbem o envio de dados para fora do dispositivo são um motivo comum relacionado à privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e suas ferramentas em um agente local, e por quê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir qual ferramenta chamar e com quais argumentos) e deixe as **ferramentas fazerem o trabalho pesado** (ler arquivos, recuperar documentos, calcular resultados). Os SLMs são bons em decisões delimitadas, como a seleção de ferramentas, mas são menos bons em conhecimento amplo e raciocínio longo com várias etapas; por isso, apoiar-se nas ferramentas aproveita seus pontos fortes.
</details>

**3. O que permite reutilizar o código de agentes de nuvem com o Foundry Local?**

<details>
<summary>Resposta</summary>

O Foundry Local expõe um **endpoint HTTP compatível com OpenAI**. O SDK da OpenAI e o cliente OpenAI do Agent Framework funcionam com ele alterando apenas o `base_url` (e usando uma chave de API local fictícia). Todo o restante do código do agente permanece igual.
</details>

**4. Por que usamos especificamente um modelo Qwen com chamadas de função, em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente precisa produzir **chamadas de ferramenta**. confiáveis e bem-formadas. Muitos SLMs conseguem conversar, mas geram estruturas de chamadas de ferramenta inconsistentes ou malformadas. Os modelos Qwen são treinados para chamadas de função e produzem chamadas de ferramenta consistentes, o que transforma um modelo de conversa local em um agente local funcional.
</details>

**5. No pipeline de RAG local, quais componentes são executados na máquina?**

<details>
<summary>Resposta</summary>

Todos: o modelo de incorporação, o banco de dados vetorial (Chroma, no disco), a etapa de recuperação e o SLM. Os documentos são incorporados localmente, armazenados localmente, recuperados localmente e analisados por um modelo local — nenhum componente acessa a nuvem.
</details>

**6. Um servidor MCP local é executado na sua máquina. Isso o torna automaticamente seguro? Que precaução você ainda deve tomar?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local é executado com as permissões do seu usuário, então pode acessar qualquer coisa que você possa acessar. Restrinja-o ao que for necessário (por exemplo, um único diretório de projeto, em vez de toda a sua pasta pessoal) e trate as saídas dele como entradas a serem validadas antes de agir com base nelas.
</details>

**7. Descreva uma regra sensata de roteamento híbrido que inclua um modelo local.**

<details>
<summary>Resposta</summary>

Direcione solicitações confidenciais ou offline para o SLM local; direcione tarefas simples e delimitadas para o SLM local, em busca de rapidez e baixo custo; direcione raciocínios difíceis, com várias etapas, sobre dados não confidenciais para um modelo de nuvem; e, se a nuvem estiver indisponível, recorra ao SLM local para que o agente degrade gradualmente em vez de parar de funcionar. Isso é roteamento de modelos (Lição 16) com a máquina local como um dos modelos.
</details>

**8. Qual é a quantidade mínima realista de RAM para executar o agente local desta lição, e o que uma quantidade maior de RAM proporciona?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** é um mínimo realista; 16 GB ou mais oferecem conforto. Mais RAM permite executar modelos maiores e mais capazes e manter mais contexto na memória. Uma GPU ou NPU acelera a inferência, mas não é obrigatória — o Foundry Local seleciona uma versão para CPU quando não há acelerador disponível.
</details>

## Tarefa

Amplie o assistente de engenharia local para criar um **revisor local de documentação** para um pequeno projeto à sua escolha (use uma das pastas de lições deste repositório, se quiser).

Sua entrega deve:

1. **Indexar uma pasta real de/documentação ou código** no Chroma (com pelo menos cinco arquivos).
2. **Adicione uma `find_todos` ferramenta** que percorre o projeto em busca de `TODO`/`FIXME` comentários e os retorna com o arquivo e o número da linha — mantendo a mesma verificação de sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta puramente de RAG, outra que exija a leitura de um arquivo específico e uma que exija encontrar TODOs.
4. **Meça**: o tempo de cada uma das três respostas e anote os resultados em uma célula Markdown. Comente se a latência é aceitável para o fluxo de trabalho pretendido.

Então escreva um breve parágrafo sobre **o que você levaria para a nuvem e o que manteria localmente** para este avaliador, e por quê. A avaliação considera se os componentes locais estão conectados corretamente e se seu raciocínio híbrido é sólido — não a qualidade do modelo.

## Resumo

Nesta lição, você criou um agente que é executado inteiramente na sua própria máquina:

- **SLMs** trocam amplitude por privacidade, custo e operação offline — e se destacam quando **orquestram ferramentas** em vez de armazenarem todo o conhecimento por conta própria.
- **Foundry Local** disponibiliza modelos no dispositivo por meio de um **endpoint compatível com OpenAI**, para que seu código de agente na nuvem seja transferido com uma alteração de uma linha.
- **Modelos Qwen com chamada de função** tornam confiável a chamada local de ferramentas — e, portanto, tornam possíveis os *agentes* locais.
- **RAG local** (Chroma) e **MCP local** dão recursos ao agente sem que nada saia da máquina.
- **Padrões híbridos** permitem direcionar as solicitações com base na sensibilidade e na dificuldade, usando o ambiente local como alternativa de fallback.

Isso conclui o percurso de implantação: a Lição 16 ampliou os agentes no Microsoft Foundry, e esta lição os reduziu a uma única estação de trabalho. A próxima lição trata de manter os agentes implantados seguros.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">documentação do Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">documentação de chamada de função do Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">banco de dados vetorial Chroma</a>

## Lição anterior

[Implantação de agentes escaláveis](../16-deploying-scalable-agents/README.md)

## Próxima lição

[Protegendo agentes de IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->