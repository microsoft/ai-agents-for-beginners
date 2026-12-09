# Criando agentes locais de IA usando Microsoft Foundry Local e Qwen

![Criando agentes locais de IA](../../../translated_images/pt-BR/lesson-17-thumbnail.f86434c595a408fc.webp)

A lição anterior levou os agentes *para cima*, para a nuvem. Esta os traz *para baixo*, para uma única máquina. Ao final, você terá um assistente de engenharia funcional que raciocina, chama ferramentas, lê seus arquivos e pesquisa sua documentação — **sem uma única chamada de inferência na nuvem.**

Por que você iria querer isso? Três motivos que surgem constantemente no trabalho real de engenharia:

- **Privacidade.** O código e os documentos nunca saem da máquina. Nenhum prompt, trecho de código ou dado de cliente atravessa os limites da rede.
- **Custo.** A inferência local não tem custo por token. Você pode iterar o dia inteiro pelo preço da eletricidade.
- **Modo offline.** Em um avião, em uma instalação segura ou durante uma interrupção, o agente continua funcionando.

A ressalva é que você troca um modelo de ponta na nuvem por um **Small Language Model (SLM)** executado na CPU, GPU ou NPU. Esta lição trata de criar agentes que sejam *bons* dentro dessa limitação, em vez de fingir que ela não existe.

## Introdução

Esta lição abordará:

- **Small Language Models (SLMs)** — o que são, em que se destacam e em que não se destacam.
- **Microsoft Foundry Local** — um runtime que baixa e disponibiliza modelos no dispositivo por meio de uma **API compatível com OpenAI**.
- **Modelos Qwen com chamada de funções** — SLMs que produzem chamadas de ferramentas de forma confiável, o que torna possíveis os *agentes* locais (não apenas o chat local).
- **Ferramentas locais, RAG local e MCP local** — dando recursos ao agente sem a nuvem.
- **Padrões híbridos** — quando manter tudo local e quando recorrer à nuvem.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Explicar as concessões dos SLMs e escolher casos de uso adequados para agentes locais.
- Executar um modelo Qwen localmente com Foundry Local e conectar-se a ele pelo endpoint compatível com OpenAI.
- Criar um agente com chamada de ferramentas que seja executado inteiramente na sua estação de trabalho.
- Adicionar RAG local aos seus próprios documentos usando um banco de dados vetorial local (Chroma).
- Conectar o agente a um servidor MCP local e raciocinar sobre designs híbridos locais/na nuvem.

## Pré-requisitos

Esta lição pressupõe que você concluiu as lições anteriores e está à vontade com:

- [Uso de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Você também precisará de:

- Uma estação de trabalho de desenvolvimento. **8 GB de RAM é um mínimo realista**; 16 GB ou mais oferecem conforto. Uma GPU ou NPU ajuda, mas não é obrigatória.
- **Microsoft Foundry Local** instalado (consulte a seção de configuração abaixo).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt), além de `foundry-local-sdk` (2.x), `openai` e `chromadb` para esta lição.

## Small Language Models: a ferramenta certa para o trabalho local

Um modelo de ponta na nuvem tem centenas de bilhões de parâmetros e um data center por trás dele. Um SLM tem alguns bilhões de parâmetros e precisa caber na RAM do seu laptop. Essa diferença define expectativas claras.

**SLMs são bons em:**

- Tarefas estruturadas e delimitadas — classificação, extração e resumo de um documento conhecido.
- **Chamada de ferramentas** — decidir qual função chamar e com quais argumentos.
- Iteração rápida, barata e privada com seus próprios dados.

**SLMs são menos eficazes em:**

- Raciocínio aberto, com várias etapas, em contextos extensos.
- Conhecimento amplo do mundo (eles viram menos coisas e esquecem mais).

A estratégia vencedora para agentes locais é, portanto: **deixe o SLM orquestrar e deixe as ferramentas fazerem o trabalho pesado.** O modelo não precisa *conhecer* sua base de código — precisa saber quando chamar `read_file` e `search_docs`. Isso aproveita diretamente os pontos fortes de um SLM.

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

**Microsoft Foundry Local** é um runtime leve que baixa, gerencia e disponibiliza modelos inteiramente na sua máquina. Seu recurso mais importante para nós é expor um **endpoint HTTP compatível com OpenAI** — o que significa que o SDK da OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam com ele alterando apenas `base_url`. Tudo o que você aprendeu sobre criar agentes se aplica diretamente; só o endpoint muda da nuvem para `localhost`.

O Foundry Local também escolhe automaticamente a compilação mais adequada do modelo para o seu hardware — uma compilação para CPU, CUDA/GPU ou NPU — para que você não precise fazer otimizações manuais para cada máquina.

### Configuração

Instale o Foundry Local (consulte a [documentação](https://learn.microsoft.com/azure/foundry-local/get-started) do seu sistema operacional) e confirme que está funcionando:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Quando o serviço estiver em execução, você terá um endpoint local compatível com OpenAI (normalmente `http://localhost:PORT/v1`). O notebook usa o `foundry-local-sdk` para baixar e carregar o modelo e iniciar o próprio endpoint, e depois lê a URL do SDK, para que você não precise codificar a porta diretamente.

## Chamada de funções do Qwen: por que isso importa

Um agente só é um agente se puder chamar ferramentas. Muitos SLMs conseguem conversar, mas produzem chamadas de ferramentas pouco confiáveis e malformadas. Os modelos **Qwen** são treinados para chamada de funções e emitem estruturas de chamada de ferramentas bem formadas de maneira consistente — exatamente o que transforma um modelo de chat local em um *agente* local.

O fluxo é o ciclo padrão de chamada de ferramentas que você já conhece, só que executado no dispositivo:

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

A pesquisa de documentação é onde os agentes locais mostram seu valor. Em vez de torcer para que o SLM tenha memorizado a documentação do seu framework, você incorpora essa documentação em um **banco de dados vetorial local** e deixa o agente recuperar os trechos relevantes quando necessário.

Usamos o **Chroma**, um armazenamento vetorial incorporado que é executado no mesmo processo, sem necessidade de gerenciar um servidor. O pipeline é inteiramente local: modelo de incorporação local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão de RAG agêntico da Lição 5 — a única mudança é que todos os componentes são executados na sua máquina.

## Servidores MCP locais

[MCP](../11-agentic-protocols/README.md) é um protocolo de transporte, não um serviço na nuvem. Um servidor MCP pode ser executado como um processo local em `stdio`, disponibilizando ferramentas para o agente pelo protocolo padrão. Isso permite reutilizar o ecossistema crescente de servidores MCP — acesso ao sistema de arquivos, operações Git, consultas a bancos de dados — inteiramente offline.

A postura de segurança é diferente da nuvem, mas não deixa de existir: um servidor MCP local ainda é executado com as permissões do seu usuário. Portanto, limite o que ele pode acessar (um diretório de projeto, não toda a sua pasta pessoal) e trate as saídas dele como entradas a serem validadas.

## Padrões híbridos de nuvem e local

Priorizar o local não significa usar somente o local. Sistemas maduros direcionam as tarefas com base na sensibilidade e na dificuldade:

| Situação | Onde é executado |
| --- | --- |
| Código/dados confidenciais ou falta de conexão | **SLM local** |
| Tarefa simples e delimitada | **SLM local** (barato e rápido) |
| Raciocínio complexo, com várias etapas, sobre dados não confidenciais | **Modelo na nuvem** |
| Tudo, durante uma interrupção | **SLM local** (degradação gradual) |

Isso reflete a ideia de **roteamento de modelos** da Lição 16 — com a diferença de que agora uma das opções é a sua própria máquina. Um design robusto recorre ao modelo local quando a nuvem está indisponível, para que o agente perca qualidade em vez de falhar completamente.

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

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e siga as instruções. Você criará um **assistente de engenharia local** que é executado inteiramente na sua estação de trabalho e pode:

1. **Chamar ferramentas** — por meio da chamada de funções do Qwen com o Foundry Local.
2. **Realizar operações locais em arquivos** — listar e ler arquivos em um diretório de projeto.
3. **Analisar código** — gerar métricas básicas de um arquivo de código-fonte.
4. **Pesquisar documentação** — RAG local em uma pasta de documentação com o Chroma.
5. **Usar MCP** — conectar-se a um servidor MCP local (com uma alternativa simples caso nenhum esteja configurado).

Nenhuma inferência na nuvem é usada em momento algum.

### Passo a passo

O assistente se conecta ao Foundry Local pelo endpoint compatível com OpenAI, então o código do agente é quase idêntico ao das lições sobre a nuvem — só o cliente muda:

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

Observe a verificação de sandbox — mesmo localmente, uma ferramenta que lê caminhos arbitrários é um risco. O notebook limita todas as ferramentas a uma única raiz de projeto.

## Verificação de conhecimentos

Teste o que aprendeu antes de passar para a tarefa.

**1. Cite dois motivos concretos para executar um agente localmente, em vez de na nuvem.**

<details>
<summary>Resposta</summary>

Quaisquer dois entre: **privacidade** (o código e os dados nunca saem da máquina), **custo** (sem cobrança de inferência por token) e **capacidade offline** (funciona sem rede — em um avião, em uma instalação segura ou durante uma interrupção). Restrições regulatórias/de conformidade que proíbem o envio de dados para fora do dispositivo são um motivo comum para priorizar a privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e suas ferramentas em um agente local, e por quê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir qual ferramenta chamar e com quais argumentos) e deixe as **ferramentas fazerem o trabalho pesado** (ler arquivos, recuperar documentos, calcular resultados). Os SLMs são bons em decisões delimitadas, como escolher ferramentas, mas são menos eficazes em conhecimento amplo e raciocínio longo com várias etapas; portanto, recorrer às ferramentas aproveita seus pontos fortes.
</details>

**3. O que possibilita reutilizar código de agentes na nuvem com o Foundry Local?**

<details>
<summary>Resposta</summary>

O Foundry Local expõe um **endpoint HTTP compatível com OpenAI**. O SDK da OpenAI e o cliente OpenAI do Agent Framework funcionam com ele alterando apenas `base_url` (e usando uma chave de API local de preenchimento). Todo o restante do código do agente permanece igual.
</details>

**4. Por que usamos especificamente um modelo Qwen com chamada de funções, em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente precisa produzir **chamadas de ferramentas** confiáveis e bem formadas. Muitos SLMs conseguem conversar, mas emitem estruturas de chamada de ferramentas malformadas ou inconsistentes. Os modelos Qwen são treinados para chamada de funções e produzem chamadas de ferramentas consistentes, o que transforma um modelo de chat local em um agente local funcional.
</details>

**5. No pipeline de RAG local, quais componentes são executados na máquina?**

<details>
<summary>Resposta</summary>

Todos eles: o modelo de incorporação, o banco de dados vetorial (Chroma, no disco), a etapa de recuperação e o SLM. Os documentos são incorporados localmente, armazenados localmente, recuperados localmente e analisados por um modelo local — nenhum componente acessa a nuvem.
</details>

**6. Um servidor MCP local é executado na sua máquina. Isso o torna automaticamente seguro? Que precaução você ainda deve tomar?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local é executado com as permissões do seu usuário, então pode acessar tudo o que você pode acessar. Limite-o ao que ele precisa (por exemplo, a um único diretório de projeto, em vez de toda a sua pasta pessoal) e trate as saídas dele como entradas a validar antes de agir com base nelas.
</details>

**7. Descreva uma regra sensata de roteamento híbrido que inclua um modelo local.**

<details>
<summary>Resposta</summary>

Direcione solicitações confidenciais ou offline ao SLM local; tarefas simples e delimitadas ao SLM local, para obter velocidade e economia; raciocínios complexos, com várias etapas, sobre dados não confidenciais a um modelo na nuvem; e recorra ao SLM local se a nuvem estiver indisponível, para que o agente degrade gradualmente em vez de falhar. Isso é roteamento de modelos (Lição 16) com a máquina local como um dos modelos.
</details>

**8. Qual é uma quantidade mínima realista de RAM para executar o agente local desta lição, e o que uma quantidade maior de RAM permite?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** é um mínimo realista; 16 GB ou mais oferecem conforto. Mais RAM permite executar modelos maiores e mais capazes e manter mais contexto na memória. Uma GPU ou NPU acelera a inferência, mas não é obrigatória — o Foundry Local seleciona uma compilação para CPU quando não há acelerador disponível.
</details>

## Tarefa

Amplie o assistente de engenharia local para criar um **revisor local de documentação** para um pequeno projeto à sua escolha (se quiser, use uma das pastas de lição deste repositório).

Sua entrega deve:

1. **Indexar uma pasta real de documentação/código** no Chroma (pelo menos cinco arquivos).
2. **Adicione uma ferramenta `find_todos`** que examina o projeto em busca de comentários `TODO`/`FIXME` e os retorna com o arquivo e o número da linha — mantendo a mesma verificação de sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta apenas de RAG, uma que exija a leitura de um arquivo específico e uma que exija encontrar itens TODO.
4. **Faça as medições**: cronometre cada uma das três respostas e anote os tempos em uma célula Markdown. Comente se a latência é aceitável para o fluxo de trabalho pretendido.

Em seguida, escreva um parágrafo curto sobre **o que você levaria para a nuvem e o que manteria local** para este revisor, e por quê. Sua avaliação considera se os componentes locais estão conectados corretamente e se seu raciocínio híbrido é sólido — não a qualidade do modelo.

## Resumo

Nesta lição, você criou um agente que é executado inteiramente na sua própria máquina:

- **SLMs** trocam abrangência por privacidade, custo e operação offline — e se destacam quando **orquestram ferramentas**, em vez de armazenar todo o conhecimento por conta própria.
- **Foundry Local** disponibiliza modelos no dispositivo por trás de um **endpoint compatível com OpenAI**, então o código do seu agente na nuvem pode ser transferido com uma alteração de uma linha.
- **Modelos Qwen com chamada de funções** tornam possível chamar ferramentas localmente de forma confiável — e, portanto, criar *agentes* locais.
- **RAG local** (Chroma) e **MCP local** dão recursos ao agente sem que nada saia da máquina.
- **Padrões híbridos** permitem direcionar com base na sensibilidade e na dificuldade, com uma alternativa local em caso de falha.

Isso conclui o percurso de implantação: a Lição 16 ampliou os agentes para o Microsoft Foundry, e esta lição os reduziu a uma única estação de trabalho. A próxima lição trata de manter os agentes implantados seguros.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentação do Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentação sobre chamada de funções do Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Banco de dados vetorial Chroma</a>

## Lição anterior

[Implantando agentes escaláveis](../16-deploying-scalable-agents/README.md)

## Próxima lição

[Protegendo agentes de IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->