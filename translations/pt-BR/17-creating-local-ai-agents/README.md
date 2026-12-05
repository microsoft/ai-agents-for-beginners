# Criando Agentes de IA Locais Usando Microsoft Foundry Local e Qwen

![Criando Agentes de IA Locais](../../../translated_images/pt-BR/lesson-17-thumbnail.f86434c595a408fc.webp)

A lição anterior escalou agentes *para cima* na nuvem. Esta traz eles *para baixo* para uma única máquina. Ao final, você terá um assistente de engenharia funcional que raciocina, chama ferramentas, lê seus arquivos e busca na sua documentação — **sem uma única chamada de inferência na nuvem.**

Por que você gostaria disso? Três razões que aparecem constantemente no trabalho real de engenharia:

- **Privacidade.** O código e documentos nunca saem da máquina. Nenhum prompt, trecho ou dado do cliente atravessa a fronteira da rede.
- **Custo.** A inferência local não tem cobrança por token. Você pode iterar o dia todo pelo preço da eletricidade.
- **Offline.** No avião, em uma instalação segura ou durante uma queda, o agente ainda funciona.

O porém é que você está trocando um modelo de nuvem de ponta por um **Modelo de Linguagem Pequeno (SLM)** rodando na sua CPU, GPU ou NPU. Esta lição trata de construir agentes que são *bons* dentro dessa restrição em vez de fingir que a restrição não existe.

## Introdução

Esta lição irá abordar:

- **Modelos de Linguagem Pequenos (SLMs)** — o que são, onde brilham e onde não.
- **Microsoft Foundry Local** — um runtime que baixa e serve modelos no dispositivo através de uma **API compatível com OpenAI**.
- **Modelos Qwen de chamada de função** — SLMs que geram chamadas de ferramentas confiáveis, o que torna agentes locais (não apenas chat local) possíveis.
- **Ferramentas locais, RAG local e MCP local** — dando capacidade ao agente sem a nuvem.
- **Padrões híbridos** — quando manter as coisas locais e quando acessar a nuvem.

## Objetivos de Aprendizagem

Após completar esta lição, você saberá como:

- Explicar as compensações dos SLMs e escolher casos de uso apropriados para agentes locais.
- Servir um modelo Qwen localmente com Foundry Local e conectar-se a ele através do endpoint compatível com OpenAI.
- Construir um agente de chamada de ferramentas que roda inteiramente na sua estação de trabalho.
- Adicionar RAG local sobre seus próprios documentos usando um banco de dados vetorial local (Chroma).
- Conectar o agente a um servidor MCP local e raciocinar sobre designs híbridos local/nuvem.

## Pré-requisitos

Esta lição pressupõe que você completou as lições anteriores e está confortável com:

- [Uso de Ferramentas](../04-tool-use/README.md) (Lição 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos Agentic / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Você também precisará de:

- Uma estação de trabalho para desenvolvedor. **8 GB de RAM é um mínimo realista**; 16 GB+ é confortável. Uma GPU ou NPU ajuda, mas não é obrigatória.
- **Microsoft Foundry Local** instalado (veja a seção de configuração abaixo).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt), mais `foundry-local-sdk` (2.x), `openai` e `chromadb` para esta lição.

## Modelos de Linguagem Pequenos: A Ferramenta Certa para Trabalho Local

Um modelo de ponta na nuvem tem centenas de bilhões de parâmetros e um centro de dados por trás. Um SLM tem alguns bilhões de parâmetros e tem que caber na RAM do seu laptop. Essa diferença define expectativas claras.

**SLMs são bons em:**

- Tarefas estruturadas e limitadas — classificação, extração, sumarização de um documento conhecido.
- **Chamada de ferramentas** — decidir qual função chamar e com quais argumentos.
- Iteração rápida, barata e privada nos seus próprios dados.

**SLMs são mais fracos em:**

- Raciocínio aberto, com múltiplas etapas, em contextos grandes.
- Conhecimento amplo do mundo (viram menos dados e esquecem mais).

A estratégia vencedora para agentes locais é, portanto: **deixe o SLM orquestrar e deixe as ferramentas fazerem o trabalho pesado.** O modelo não precisa *conhecer* sua base de código — precisa saber quando chamar `read_file` e `search_docs`. Isso joga diretamente para as forças do SLM.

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

**Microsoft Foundry Local** é um runtime leve que baixa, gerencia e serve modelos inteiramente na sua máquina. Sua característica mais importante para nós é que ele expõe um **endpoint HTTP compatível com OpenAI** — o que significa que o SDK OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam contra ele com apenas uma mudança de `base_url`. Tudo o que você aprendeu sobre construir agentes é transferido diretamente; só o endpoint muda da nuvem para `localhost`.

Foundry Local também seleciona automaticamente a melhor build do modelo para seu hardware — uma build para CPU, build CUDA/GPU ou build NPU — para que você não precise otimizar manualmente por máquina.

### Configuração

Instale o Foundry Local (veja a [documentação](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) para seu sistema operacional) e confirme que funciona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Uma vez que o serviço esteja rodando, você terá um endpoint local compatível com OpenAI (tipicamente `http://localhost:PORT/v1`). O notebook usa `foundry-local-sdk` para baixar e carregar o modelo e iniciar o endpoint, depois lê a URL do SDK para não precisar codificar o porto fixo.

## Chamada de Função do Qwen: Por Que Isso Importa

Um agente é agente somente se pode chamar ferramentas. Muitos SLMs podem conversar, mas produzem chamadas de ferramentas inconsistentes e malformadas. Os modelos **Qwen** são treinados para chamada de função e emitem estruturas de chamada de ferramentas bem-formadas e consistentes — e isso é exatamente o que transforma um modelo de chat local em um *agente* local.

O fluxo é o loop padrão de chamadas de ferramentas que você já conhece, só que rodando no dispositivo:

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

## RAG Local

A busca em documentação é onde agentes locais justificam sua existência. Em vez de esperar que o SLM memorize a documentação do seu framework, você incorpora esses documentos em um **banco de dados vetorial local** e deixa o agente buscar os trechos relevantes sob demanda.

Usamos o **Chroma**, uma loja vetorial embutida que roda no processo sem servidor para gerenciar. O pipeline é inteiramente local: modelo de embed local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão Agentic RAG da Lição 5 — a única mudança é que todos os componentes rodam na sua máquina.

## Servidores MCP Locais

[MCP](../11-agentic-protocols/README.md) é um transporte, não um serviço de nuvem. Um servidor MCP pode rodar como um processo local em `stdio`, expondo ferramentas para seu agente pelo protocolo padrão. Isso permite reutilizar o ecossistema crescente de servidores MCP — acesso a sistema de arquivos, operações git, consultas a banco de dados — completamente offline.

A postura de segurança é diferente da nuvem, mas não ausente: um servidor MCP local ainda roda com permissões do seu usuário, então delimite o que ele pode acessar (um diretório de projeto, não sua pasta home inteira) e trate as saídas como entradas para validar.

## Padrões Híbridos de Nuvem e Local

Local-primeiro não significa local-apenas. Sistemas maduros fazem roteamento por sensibilidade e dificuldade:

| Situação | Onde rodar |
| --- | --- |
| Código/dados sensíveis ou offline | **SLM Local** |
| Tarefa simples e limitada | **SLM Local** (barato, rápido) |
| Raciocínio difícil multi-etapa em dados não sensíveis | **Modelo na nuvem** |
| Tudo, durante uma queda | **SLM Local** (degradação graciosa) |

Isso espelha a ideia de **roteamento de modelos** da Lição 16 — exceto que um dos "modelos" é agora sua própria máquina. Um design robusto recua para local quando a nuvem não está disponível, de modo que o agente degrada em qualidade em vez de falhar completamente.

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

## Laboratório Prático: Um Assistente de Engenharia Local

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e trabalhe nele. Você construirá um **assistente de engenharia local** que roda inteiramente na sua estação de trabalho e pode:

1. **Chamar ferramentas** — via chamada de função Qwen através do Foundry Local.
2. **Executar operações de arquivo localmente** — listar e ler arquivos em um diretório de projeto.
3. **Analisar código** — relatar métricas básicas em um arquivo fonte.
4. **Buscar na documentação** — RAG local sobre uma pasta docs com Chroma.
5. **Usar MCP** — conectar-se a um servidor MCP local (com pulo gracioso se nenhum estiver configurado).

Nenhuma inferência na nuvem é usada em nenhum momento.

### Passo a Passo

O assistente conecta-se ao Foundry Local através do endpoint compatível com OpenAI, de modo que o código do agente parece quase idêntico às lições da nuvem — só muda o cliente:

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

As ferramentas são funções Python comuns delimitadas para um diretório de projeto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Note a checagem da sandbox — mesmo localmente, uma ferramenta que lê caminhos arbitrários é um risco. O notebook mantém cada ferramenta delimitada a uma raiz de projeto única.

## Verificação de Conhecimento

Teste seu entendimento antes de avançar para a tarefa.

**1. Dê duas razões concretas para rodar um agente localmente em vez da nuvem.**

<details>
<summary>Resposta</summary>

Qualquer duas de: **privacidade** (código e dados nunca saem da máquina), **custo** (sem cobrança por token de inferência) e **capacidade offline** (funciona sem rede — no avião, em instalação segura ou durante queda). Restrições regulatórias/compliance que proíbem enviar dados fora do dispositivo são um motivo comum da razão da privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e suas ferramentas em um agente local, e por quê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir qual ferramenta chamar e com quais argumentos) e deixe as **ferramentas fazerem o trabalho pesado** (ler arquivos, recuperar docs, calcular resultados). SLMs são fortes em decisões limitadas como seleção de ferramenta, mas fracos em conhecimento amplo e raciocínio longo multi-hop, então apoiar-se em ferramentas joga a favor das suas forças.
</details>

**3. O que torna possível reutilizar o código de agente da nuvem com Foundry Local?**

<details>
<summary>Resposta</summary>

Foundry Local expõe um **endpoint HTTP compatível com OpenAI**. O SDK OpenAI e o cliente OpenAI do Agent Framework funcionam contra ele mudando apenas o `base_url` (e usando uma chave API local placeholder). Todo o resto do código do agente permanece o mesmo.
</details>

**4. Por que usamos especificamente um modelo Qwen de chamada de função em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente deve produzir **chamadas de ferramenta** confiáveis e bem-formadas. Muitos SLMs conseguem conversar, mas emitem estruturas de chamadas de ferramentas malformadas ou inconsistentes. Modelos Qwen são treinados para chamada de função e geram chamadas consistentes, o que transforma um modelo de chat local em um agente funcional local.
</details>

**5. No pipeline RAG local, quais componentes rodam na máquina?**

<details>
<summary>Resposta</summary>

Todos: o modelo de embedding, o banco de dados vetorial (Chroma, no disco), a etapa de recuperação e o SLM. Os documentos são embutidos localmente, armazenados localmente, recuperados localmente e analisados por um modelo local — nenhum componente toca a nuvem.
</details>

**6. Um servidor MCP local roda na sua máquina. Isso o torna automaticamente seguro? Qual precaução você ainda deve tomar?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local roda com as permissões do seu usuário, então ele pode acessar tudo o que você pode. Delimite-o para o que ele precisa (por exemplo, um único diretório de projeto em vez de sua pasta home toda) e trate suas saídas como entradas para validar antes de agir sobre elas.
</details>

**7. Descreva uma regra sensata de roteamento híbrido que inclua um modelo local.**

<details>
<summary>Resposta</summary>

Direcione requisições sensíveis ou offline para o SLM local; tarefas simples e limitadas para o SLM local por velocidade e custo; raciocínio difícil multi-hop em dados não sensíveis para um modelo na nuvem; e recorra ao SLM local se a nuvem não estiver disponível para que o agente degrade graciosamente em vez de falhar. Isso é roteamento de modelos (Lição 16) com a máquina local como um dos modelos.
</details>

**8. Qual é uma cifra realista mínima de RAM para rodar o agente local nesta lição, e o que mais RAM lhe proporciona?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** é um mínimo realista; 16 GB+ é confortável. Mais RAM permite rodar modelos maiores e mais capazes e manter mais contexto na memória. Uma GPU ou NPU acelera a inferência, mas não é obrigatória — Foundry Local seleciona uma build para CPU quando nenhum acelerador está disponível.
</details>

## Tarefa

Estenda o assistente de engenharia local para um **revisor local de documentação** para um pequeno projeto de sua escolha (use uma das pastas de lições deste repositório, se quiser).

Sua submissão deve:

1. **Indexar uma pasta real de docs/código** no Chroma (pelo menos cinco arquivos).
2. **Adicione uma ferramenta `find_todos`** que escaneie o projeto em busca de comentários `TODO`/`FIXME` e os retorne com arquivo e número da linha — mantendo a mesma verificação sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta pura de RAG, uma que exija leitura de um arquivo específico e outra que exija encontrar TODOs.
4. **Meça isso**: cronometre cada uma das três respostas e anote-as em uma célula markdown. Comente se a latência é aceitável para seu fluxo de trabalho pretendido.

Em seguida, escreva um parágrafo curto sobre **o que você moveria para a nuvem e o que manteria localmente** para este revisor, e por quê. Você será avaliado se os componentes locais estão conectados corretamente e se seu raciocínio híbrido faz sentido — e não na qualidade do modelo.

## Resumo

Nesta lição você construiu um agente que roda inteiramente na sua própria máquina:

- **SLMs** trocam amplitude por privacidade, custo e operação offline — e brilham quando **orquestram ferramentas** em vez de carregar todo o conhecimento sozinhos.
- **Foundry Local** serve modelos no dispositivo por trás de um **endpoint compatível com OpenAI**, então seu código de agente na nuvem se transfere com uma única linha de mudança.
- **Modelos Qwen com chamadas de função** tornam possível chamar ferramentas locais de forma confiável — e, portanto, *agentes* locais.
- **RAG local** (Chroma) e **MCP local** dão capacidade ao agente sem sair da máquina.
- **Padrões híbridos** permitem que você roteie por sensibilidade e dificuldade, com local como fallback suave.

Isso completa o arco de implantação: a Lição 16 escalou agentes para Microsoft Foundry, e esta lição os reduziu para uma única estação de trabalho. A próxima lição aborda como manter agentes implantados seguros.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Documentação do Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentação de chamadas de função do Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto de Modelo (MCP)</a>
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