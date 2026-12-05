# Criar Agentes de IA Locais Usando Microsoft Foundry Local e Qwen

![Criar Agentes de IA Locais](../../../translated_images/pt-PT/lesson-17-thumbnail.f86434c595a408fc.webp)

A lição anterior escalou agentes *para cima* na cloud. Esta traz-nos *para baixo* para uma única máquina. No final, terá um assistente de engenharia funcional que raciocina, chama ferramentas, lê os seus ficheiros e pesquisa a sua documentação — **sem uma única chamada de inferência na cloud.**

Porque é que isso interessaria? Três razões que surgem constantemente no trabalho de engenharia real:

- **Privacidade.** O código e os documentos nunca saem da máquina. Nenhum prompt, excerto ou dado de cliente atravessa a fronteira da rede.
- **Custo.** A inferência local não tem custo por token. Pode iterar o dia todo pelo preço da eletricidade.
- **Offline.** Num avião, num local seguro, ou durante uma falha, o agente continua a funcionar.

O senão é que está a trocar um modelo de cloud de ponta por um **Modelo de Linguagem Pequeno (SLM)** a correr na sua CPU, GPU ou NPU. Esta lição trata de construir agentes que sejam *bons* dentro dessa limitação em vez de fingir que essa limitação não existe.

## Introdução

Esta lição irá cobrir:

- **Modelos de Linguagem Pequenos (SLMs)** — o que são, onde brilham, e onde não brilham.
- **Microsoft Foundry Local** — um ambiente de execução que descarrega e serve modelos no dispositivo através de uma **API compatível com OpenAI**.
- **Modelos Qwen com chamadas a funções** — SLMs que produzem chamadas a ferramentas de forma fiável, o que torna os *agentes* locais (não só o chat local) possíveis.
- **Ferramentas locais, RAG local e MCP local** — dando capacidades ao agente sem a cloud.
- **Padrões híbridos** — quando manter local e quando recorrer à cloud.

## Objetivos de Aprendizagem

Após completar esta lição, saberá:

- Explicar as compensações dos SLMs e escolher casos de uso apropriados para agentes locais.
- Servir um modelo Qwen localmente com Foundry Local e conectar-se a ele através do endpoint compatível OpenAI.
- Construir um agente que chama ferramentas que corre inteiramente na sua estação de trabalho.
- Adicionar RAG local sobre os seus próprios documentos usando uma base de dados vetorial local (Chroma).
- Ligar o agente a um servidor MCP local e raciocinar sobre designs híbridos local/cloud.

## Pré-requisitos

Esta lição assume que completou as lições anteriores e está confortável com:

- [Uso de Ferramentas](../04-tool-use/README.md) (Lição 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lição 5).
- [Protocolos Agentic / MCP](../11-agentic-protocols/README.md) (Lição 11).
- O [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).

Também precisará de:

- Uma estação de trabalho para desenvolvedor. **8 GB de RAM é um mínimo realista**; 16 GB+ é confortável. Uma GPU ou NPU ajuda mas não é obrigatória.
- **Microsoft Foundry Local** instalado (veja a secção de instalação abaixo).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt), mais `foundry-local-sdk` (2.x), `openai` e `chromadb` para esta lição.

## Modelos de Linguagem Pequenos: A Ferramenta Certa para Trabalho Local

Um modelo frontier da cloud tem centenas de milhar de milhões de parâmetros e um data center atrás. Um SLM tem alguns milhar de milhões de parâmetros e tem de caber na RAM do seu portátil. Essa diferença define expectativas claras.

**SLMs são bons em:**

- Tarefas estruturadas, delimitadas — classificação, extração, sumarização de um documento conhecido.
- **Chamada a ferramentas** — decidir que função chamar e com que argumentos.
- Iteração rápida, barata e privada nos seus próprios dados.

**SLMs são mais fracos em:**

- Raciocínio aberto, multi-hop em contexto grande.
- Conhecimento amplo do mundo (viram menos, e esquecem mais).

A estratégia vencedora para agentes locais é portanto: **deixe o SLM orquestrar, e deixe as ferramentas fazerem o trabalho pesado.** O modelo não precisa de *conhecer* a sua base de código — precisa de saber quando chamar `read_file` e `search_docs`. Isso joga diretamente para os pontos fortes do SLM.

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

**Microsoft Foundry Local** é um runtime leve que descarrega, gere e serve modelos inteiramente na sua máquina. A sua funcionalidade mais importante para nós é que expõe um **endpoint HTTP compatível com OpenAI** — o que significa que o SDK OpenAI e o cliente OpenAI do Microsoft Agent Framework funcionam contra ele com apenas uma alteração do `base_url`. Tudo o que aprendeu sobre construir agentes transfere diretamente; só o endpoint muda da cloud para `localhost`.

O Foundry Local também escolhe automaticamente a melhor versão do modelo para o seu hardware — uma build para CPU, uma build CUDA/GPU, ou uma build NPU — para que não tenha de otimizar manualmente por máquina.

### Instalação

Instale o Foundry Local (veja a [documentação](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) para o seu SO), depois confirme que funciona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Uma vez o serviço em execução, tem um endpoint local compatível com OpenAI (tipicamente `http://localhost:PORT/v1`). O notebook usa o `foundry-local-sdk` para descarregar e carregar o modelo e para iniciar o próprio endpoint, depois lê a URL a partir do SDK, para que não precise de codificar portos fixos.

## Chamada de Funções Qwen: Porque é Que É Importante

Um agente é só um agente se puder chamar ferramentas. Muitos SLMs conseguem conversar mas geram chamadas de ferramentas pouco fiáveis e mal formadas. Os modelos **Qwen** são treinados para chamadas de funções e geram estruturas de chamadas a ferramentas bem formadas consistentemente — que é exatamente o que transforma um modelo de chat local num *agente* local.

O fluxo é o ciclo padrão de chamadas a ferramentas que já conhece, só que a correr no dispositivo:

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

A pesquisa documentacional é onde os agentes locais mostram o seu valor. Em vez de esperar que o SLM tenha memorizado a documentação do seu framework, insere esses documentos numa **base de dados vetorial local** e deixa o agente recuperar os fragmentos relevantes sob pedido.

Usamos o **Chroma**, uma loja vetorial embutida que corre no processo sem servidor para gerir. O pipeline é inteiramente local: modelo de embedding local → vetores locais → recuperação local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este é o mesmo padrão Agentic RAG da Lição 5 — a única alteração é que todos os componentes correm na sua máquina.

## Servidores MCP Locais

[MCP](../11-agentic-protocols/README.md) é um transporte, não um serviço cloud. Um servidor MCP pode correr como um processo local em `stdio`, expondo ferramentas ao seu agente pelo protocolo padrão. Isso permite reutilizar o ecossistema crescente de servidores MCP — acesso a sistema de ficheiros, operações git, consultas a bases de dados — inteiramente offline.

A postura de segurança é diferente da cloud, mas não está ausente: um servidor MCP local corre com as permissões do seu utilizador, por isso controle o que pode aceder (por exemplo, uma pasta de projeto, não toda a sua pasta pessoal) e trate as suas saídas como entradas para validar.

## Padrões Híbridos Cloud e Local

Local-primeiro não significa local-só. Sistemas maduros fazem rotações segundo sensibilidade e dificuldade:

| Situação | Onde corre |
| --- | --- |
| Código/dados sensíveis, ou offline | **SLM Local** |
| Tarefa simples e delimitada | **SLM Local** (barato, rápido) |
| Raciocínio multi-hop difícil em dados não sensíveis | **Modelo Cloud** |
| Tudo, durante uma falha | **SLM Local** (degradação elegante) |

Isso espelha a ideia de **roteamento de modelo** da Lição 16 — exceto que um dos "modelos" é agora a sua própria máquina. Um design robusto recorre ao local quando a cloud não está disponível, para que o agente degrade em qualidade em vez de falhar completamente.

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

Abra [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e faça o exercício. Vai construir um **assistente de engenharia local** que corre inteiramente na sua estação de trabalho e pode:

1. **Chamar ferramentas** — via chamadas a funções Qwen através do Foundry Local.
2. **Executar operações locais de ficheiros** — listar e ler ficheiros numa pasta de projeto.
3. **Analisar código** — reportar métricas básicas num ficheiro de código fonte.
4. **Pesquisar documentação** — RAG local sobre uma pasta de docs com Chroma.
5. **Usar MCP** — ligar a um servidor MCP local (saltando elegantemente se nenhum estiver configurado).

Em nenhum momento se usa inferência na cloud.

### Explicação Passo a Passo

O assistente liga-se ao Foundry Local através do endpoint compatível com OpenAI, por isso o código do agente parece quase idêntico às lições da cloud — só o cliente muda:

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

As ferramentas são funções Python comuns confinadas a uma pasta de projeto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Note a verificação da sandbox — mesmo localmente, uma ferramenta que lê caminhos arbitrários é uma responsabilidade. O notebook restringe cada ferramenta a uma única raiz de projeto.

## Verificação de Conhecimentos

Teste a sua compreensão antes de avançar para o exercício.

**1. Dê duas razões concretas para correr um agente localmente em vez da cloud.**

<details>
<summary>Resposta</summary>

Qualquer duas: **privacidade** (código e dados nunca saem da máquina), **custo** (sem factura por token de inferência) e **capacidade offline** (funciona sem rede — num avião, num local seguro ou durante uma falha). Restrições regulatórias/compliance que proibem enviar dados para fora do dispositivo são um motor comum da razão de privacidade.
</details>

**2. Qual é a divisão de trabalho recomendada entre um SLM e as suas ferramentas num agente local, e porquê?**

<details>
<summary>Resposta</summary>

Deixe o SLM **orquestrar** (decidir que ferramenta chamar e com que argumentos) e deixe as **ferramentas fazerem o trabalho pesado** (ler ficheiros, recuperar docs, calcular resultados). SLMs são fortes em decisões delimitadas como a seleção de ferramentas mas mais fracos em conhecimento amplo e raciocínio multi-hop longo, por isso apoiar-se nas ferramentas joga para os seus pontos fortes.
</details>

**3. O que torna possível reutilizar código de agentes cloud com Foundry Local?**

<details>
<summary>Resposta</summary>

Foundry Local expõe um **endpoint HTTP compatível com OpenAI**. O SDK OpenAI e o cliente OpenAI do Agent Framework funcionam contra ele mudando apenas o `base_url` (e usando uma chave API a zero local). Tudo o resto do código do agente permanece igual.
</details>

**4. Porque é que usamos especificamente um modelo Qwen de chamadas a funções em vez de qualquer SLM?**

<details>
<summary>Resposta</summary>

Porque um agente deve produzir chamadas a ferramentas fiáveis e bem formadas. Muitos SLMs conseguem conversar mas emitem estruturas de chamadas a ferramentas mal formadas ou inconsistentes. Os modelos Qwen são treinados para chamadas de funções e produzem chamadas consistentes, que é o que transforma um modelo de chat local num agente local funcional.
</details>

**5. No pipeline RAG local, quais os componentes que correm na máquina?**

<details>
<summary>Resposta</summary>

Todos eles: o modelo de embedding, a base de dados vetorial (Chroma, no disco), o passo de recuperação, e o SLM. Os documentos são embebidos localmente, armazenados localmente, recuperados localmente, e raciocinados por um modelo local — nenhum componente toca a cloud.
</details>

**6. Um servidor MCP local corre na sua máquina. Isso tornam-no automaticamente seguro? Que precaução deve ainda tomar?**

<details>
<summary>Resposta</summary>

Não. Um servidor MCP local corre com as permissões do seu utilizador, por isso pode aceder a tudo o que você pode. Limite-o ao que necessita (por exemplo, uma única pasta de projeto em vez de toda a pasta pessoal) e trate as suas saídas como entradas para validar antes de agir sobre elas.
</details>

**7. Descreva uma regra sensata de roteamento híbrido que inclui um modelo local.**

<details>
<summary>Resposta</summary>

Roteie pedidos sensíveis ou offline para o SLM local; roteie tarefas delimidas simples para o SLM local para velocidade e custo; roteie raciocínios multi-hop difíceis em dados não sensíveis para um modelo cloud; e recorra ao SLM local se a cloud estiver indisponível para que o agente degrade de forma elegante em vez de falhar. Isto é roteamento de modelos (Lição 16) com a máquina local como um dos modelos.
</details>

**8. Qual é uma cifra realista mínima de RAM para correr o agente local nesta lição, e o que mais RAM lhe traz?**

<details>
<summary>Resposta</summary>

Cerca de **8 GB** é um mínimo realista; 16 GB+ é confortável. Mais RAM permite-lhe correr modelos maiores, mais capazes, e manter mais contexto em memória. Uma GPU ou NPU acelera a inferência mas não é necessária — o Foundry Local selecciona uma build para CPU quando não há acelerador disponível.
</details>

## Exercício

Expanda o assistente de engenharia local num **revisor local de documentação** para um pequeno projeto à sua escolha (use uma das pastas de lição deste reposítório se desejar).

A sua entrega deverá:

1. **Indexar uma pasta real de docs/código** no Chroma (pelo menos cinco ficheiros).
2. **Adicione uma ferramenta `find_todos`** que percorra o projeto à procura de comentários `TODO`/`FIXME` e os devolva com o arquivo e número da linha — mantendo a mesma verificação de sandbox que `read_file`.
3. **Faça três perguntas ao agente** que o obriguem a combinar ferramentas: uma pergunta puramente RAG, uma que exija a leitura de um ficheiro específico, e uma que exija encontrar TODOs.
4. **Meça-o**: cronometre cada uma das três respostas e indique-as numa célula markdown. Comente se a latência é aceitável para o seu fluxo de trabalho pretendido.

Depois escreva um parágrafo curto sobre **o que moveria para a cloud e o que manteria localmente** para este revisor, e porquê. Será avaliado se os componentes locais estão corretamente ligados e se o seu raciocínio híbrido é sólido — não pela qualidade do modelo.

## Resumo

Nesta lição construiu um agente que corre inteiramente na sua própria máquina:

- **SLMs** trocam amplitude por privacidade, custo e funcionamento offline — e destacam-se quando **orquestram ferramentas** em vez de conter todo o conhecimento eles próprios.
- **Foundry Local** serve modelos no dispositivo atrás de um **endpoint compatível com OpenAI**, de modo que o seu código de agente na cloud é transferido com uma alteração de uma linha.
- **Modelos Qwen com function-calling** tornam possível chamadas de ferramentas locais fiáveis — e portanto agentes *locais*.
- **Local RAG** (Chroma) e **MCP local** dão ao agente capacidade sem sair da máquina.
- **Padrões híbridos** permitem-lhe encaminhar por sensibilidade e dificuldade, com o local como um fallback elegante.

Isto completa o arco de deployment: a Lição 16 aumentou os agentes para o Microsoft Foundry, e esta lição reduziu-os para uma única estação de trabalho. A próxima lição foca-se em manter os agentes deployados seguros.

## Recursos Adicionais

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Documentação Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentação Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentação Qwen function calling</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto de Modelo (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de dados vetorial Chroma</a>

## Lição Anterior

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Próxima Lição

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->