# Guia de estudos de IA para iniciantes

Use este guia como um complemento prático enquanto avança pelo curso. Ele
não tem a intenção de substituir as aulas. Ele ajuda você a decidir por onde começar, o que
observar em cada aula e como conectar as ideias em uma pequena demonstração funcional de agente
.

Se esta é sua primeira vez aqui, comece de forma simples:

1. Leia a [Configuração do curso](./00-course-setup/README.md).
2. Conclua as aulas 01 a 06 na ordem.
3. Tenha em mente uma pequena ideia de demonstração enquanto aprende.
4. Depois de cada aula, pergunte: "O que meu agente consegue fazer agora que não conseguia fazer
   antes?"

## Uma demonstração simples para ter em mente

Uma boa forma de aprender sobre agentes é acompanhar uma ideia de demonstração ao longo do curso.

Exemplo de demonstração: **um agente assistente do curso**.

O usuário pergunta:

> "Quero aprender como os agentes usam ferramentas. Encontre as aulas certas, resuma o que
> devo ler primeiro e me passe uma tarefa prática curta."

Um chatbot comum pode responder com base no que já sabe. Um agente pode fazer mais:

1. **Ler ou pesquisar arquivos do curso** para encontrar as aulas certas.
2. **Usar ferramentas** para buscar links das aulas, exemplos ou materiais de apoio.
3. **Planejar** um caminho de aprendizagem curto em vez de dar uma resposta longa.
4. **Usar o contexto** da conversa atual para manter o foco no
   objetivo do aluno.
5. **Lembrar preferências úteis** se o aplicativo oferecer suporte à memória.
6. **Exibir rastros, citações ou registros** para que o usuário entenda o que aconteceu.
7. **Aplicar proteções** antes de realizar ações arriscadas ou usar dados confidenciais.

Ao estudar cada aula, volte a esta demonstração e pergunte: que nova capacidade
esta aula acrescentaria?

## O que você está se preparando para criar

Ao final do curso, você deverá conseguir explicar e criar sistemas de agentes
que combinem estes componentes:

| Componente | Significado em linguagem simples | Na demonstração |
|------|------------------------|-------------|
| Modelo | O mecanismo de raciocínio que interpreta a solicitação do usuário | Entende que o aluno quer aulas sobre o uso de ferramentas |
| Ferramentas | Funções, APIs, arquivos, navegadores ou serviços que o agente pode usar | Pesquisa o repositório ou recupera o conteúdo das aulas |
| Conhecimento | Documentos ou dados usados para fundamentar a resposta | Arquivos README do curso e materiais das aulas |
| Contexto | Informações incluídas na próxima chamada ao modelo | O objetivo do usuário e os resultados das ferramentas |
| Memória | Informações salvas para uso posterior | O aluno prefere exemplos práticos em Python |
| Planejamento | Divisão de um objetivo maior em etapas menores | Encontrar aulas, resumi-las e sugerir uma prática |
| Orquestração | Encaminhamento do trabalho entre ferramentas, etapas ou agentes | Um planejador chama uma ferramenta de pesquisa e, em seguida, um resumidor |
| Confiança | Segurança, proteção, avaliação e observabilidade | Registra as chamadas de ferramentas e pede confirmação antes de ações de grande impacto |

## Modelos, provedores e autenticação

A maioria dos exemplos em Python na nuvem usa o **Microsoft Agent Framework (MAF)** com
`FoundryChatClient` e uma implantação de modelo em um projeto do **Microsoft Foundry** .
O código e as ferramentas do agente são executados no aplicativo ou kernel do notebook; chamar
`as_agent()` não cria um agente salvo no Foundry. Algumas aulas chamam o Azure
OpenAI diretamente por meio da Responses API, enquanto a aula 17 é executada localmente com
Foundry Local. Siga os pré-requisitos de cada aula e as instruções de [Configuração do curso](./00-course-setup/README.md).

Para usar o Foundry, autentique-se com `az login` no mesmo ambiente do seu kernel do Jupyter
. É compatível com uma conta pessoal da Microsoft que tenha uma assinatura do Azure;
você não precisa de uma conta corporativa ou escolar nem de um novo locatário. O projeto do Foundry
deve estar no locatário e na assinatura selecionados, e o usuário autenticado precisa da
função **Foundry User** (Usuário do Foundry), (anteriormente chamada de **Azure AI User**) ou de permissões equivalentes no plano de dados
do projeto. A Configuração do curso explica a seleção do locatário, a atribuição opcional de
`AZURE_TENANT_ID`função e a verificação da configuração.

O curso fixa as dependências principais do SDK em [`requirements.txt`](../../requirements.txt).
Algumas aulas têm pré-requisitos próprios. Por exemplo, o fluxo de trabalho da aula 11
demonstra colaboração no mesmo processo e não exige o SDK A2A; instale os requisitos opcionais
do A2A fixados separadamente [requisitos opcionais do A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
somente ao se conectar a um agente A2A remoto.

Escolha um provedor de acordo com a aula e o seu ambiente:

- **Microsoft Foundry** — o caminho principal na nuvem para os notebooks do agent-framework.
- **Azure OpenAI** — usado diretamente por exemplos específicos; o endpoint e as configurações de implantação
  são separados das configurações do projeto do Foundry.
- **Foundry Local** — executa modelos no dispositivo por meio de uma API compatível com OpenAI,
  sem um projeto na nuvem. Consulte a [Configuração do curso](./00-course-setup/README.md).
- **MiniMax** — um provedor opcional compatível com OpenAI para exemplos selecionados.

Os exemplos do curso não usam mais o GitHub Models, que foi descontinuado em julho de 2026 e
não oferece suporte à Responses API. As notas de versões anteriores ainda podem mencionar
a migração.

Para comparar **agentes de prompt do Foundry**, **agentes hospedados**, e o ambiente de execução opcional do
**Microsoft Copilot harness** , comece pela [visão geral dos tipos de agente
da aula 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
O harness é uma opção de ambiente de execução para um agente de prompt, não um tipo de agente separado;
ele continua em versão prévia e não é recomendado para cargas de trabalho de produção.

## Escolha seu caminho de aprendizagem

Você pode fazer o curso completo na ordem ou ir direto a um caminho com base no que deseja
criar.

| Se seu objetivo é... | Comece com | Depois estude |
|-----------------------|------------|------------|
| Entender o que são agentes | 01, 02, 03 | 04, 05, 06 |
| Criar um agente que usa ferramentas | 04 | 05, 07, 14 |
| Criar um agente baseado em RAG | 05 | 04, 06, 12 |
| Projetar fluxos de trabalho com várias etapas | 07 | 08, 09, 14 |
| Entender sistemas multiagentes | 08 | 07, 09, 11 |
| Preparar agentes para produção | 06, 10 | 12, 13, 16, 18 |
| Implantar e dimensionar agentes no Foundry | 10, 16 | 06, 13, 18 |
| Criar agentes locais / que priorizam o uso offline | 17 | 04, 05, 11 |
| Explorar protocolos e automação de navegador | 11, 15 | 10, 18 |

Dica: se você está começando a aprender sobre agentes, não pule as aulas 01 a 06. Elas oferecem o
vocabulário necessário para o restante do curso.

## Guia aula por aula

| Aula | O que você aprende | Experimente isto depois da aula |
|--------|----------------|---------------------------|
| [01 - Introdução a agentes de IA](./01-intro-to-ai-agents/README.md) | O que diferencia um agente de um chatbot básico. | Explique sua ideia de demonstração como um agente, não apenas como um aplicativo de bate-papo. |
| [02 - Frameworks agentivos](./02-explore-agentic-frameworks/README.md) | Como os frameworks ajudam com modelos, ferramentas, estado e fluxos de trabalho, e quais são as diferenças entre os tipos de agente da Microsoft. | Escolha se sua demonstração precisa de um agente no mesmo processo, de um agente de prompt salvo, do ambiente de execução de harness em versão prévia ou de um agente hospedado. |
| [03 - Padrões de design agentivo](./03-agentic-design-patterns/README.md) | Padrões comuns para projetar o comportamento de agentes. | Esboce a jornada do usuário antes de escrever código. |
| [04 - Uso de ferramentas](./04-tool-use/README.md) | Como os agentes chamam ferramentas para obter dados ou realizar ações. | Defina uma ferramenta de que seu agente de demonstração precisaria. |
| [05 - RAG agentivo](./05-agentic-rag/README.md) | Como a recuperação fundamenta as respostas dos agentes em documentos ou dados. | Decida em qual fonte de conhecimento sua demonstração deve pesquisar. |
| [06 - Agentes confiáveis](./06-building-trustworthy-agents/README.md) | Como adicionar proteções, supervisão e comportamentos mais seguros. | Adicione uma regra para definir quando o agente deve perguntar primeiro ao usuário. |
| [07 - Design de planejamento](./07-planning-design/README.md) | Como os agentes dividem objetivos maiores em etapas menores. | Escreva um plano de três etapas para a solicitação da sua demonstração. |
| [08 - Design multiagente](./08-multi-agent/README.md) | Como dependências sequenciais e fluxos de ramificação concorrente/e consolidação coordenam agentes especializados. | Decida se os agentes podem trabalhar de forma independente ou se um precisa receber a saída de outro. |
| [09 - Metacognição](./09-metacognition/README.md) | Como os agentes podem revisar e aprimorar as próprias respostas. | Adicione uma verificação final antes de o agente responder. |
| [10 - Agentes de IA em produção](./10-ai-agents-production/README.md) | O que muda quando um agente passa da demonstração para a produção. | Liste o que você monitoraria: qualidade, custo, latência e falhas. |
| [11 - Protocolos agentivos](./11-agentic-protocols/README.md) | Como MCP, A2A e NLWeb conectam agentes a ferramentas, dados e outros agentes. Os exemplos de MCP usam o SDK Python 2.x atual; o fluxo de trabalho do notebook é executado no mesmo processo, e as dependências de A2A remoto são opcionais. | Identifique onde um protocolo padrão poderia simplificar a integração e diferencie a colaboração local da comunicação A2A remota. |
| [12 - Engenharia de contexto](./12-context-engineering/README.md) | Como selecionar, reduzir, isolar e gerenciar o contexto. | Decida o que deve entrar no prompt e o que deve ficar de fora. |
| [13 - Memória de agentes](./13-agent-memory/README.md) | Como os agentes podem salvar informações úteis entre interações. | Escolha uma preferência segura que sua demonstração poderia lembrar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes específicos do framework para agentes e fluxos de trabalho, além da hospedagem de agentes LangChain/e LangGraph no Microsoft Foundry. | Associe as etapas da sua demonstração aos conceitos do framework. |
| [15 - Agentes com uso do computador](./15-browser-use/README.md) | Como os agentes podem interagir com interfaces de navegador ou de usuário, incluindo exemplos do mundo real, como o Microsoft Project Opal. | Escolha uma tarefa no navegador que ainda exija confirmação do usuário. |
| [16 - Implantação de agentes escaláveis](./16-deploying-scalable-agents/README.md) | Como levar um agente do protótipo a uma implantação escalável e observável em produção no Microsoft Foundry (agentes hospedados, roteamento de modelos, armazenamento em cache, critérios de avaliação e testes básicos). | Liste as necessidades de produção que ainda faltam à sua demonstração: hospedagem, roteamento, custo e avaliação. |
| [17 - Criação de agentes de IA locais](./17-creating-local-ai-agents/README.md) | Como criar agentes que priorizam o uso local e são executados inteiramente na sua máquina com Foundry Local e Qwen (ferramentas locais, RAG local, MCP local). | Decida quais partes da sua demonstração devem permanecer privadas e ser executadas localmente. |
| [18 - Proteção de agentes de IA](./18-securing-ai-agents/README.md) | Como tornar as ações dos agentes mais auditáveis e invioláveis. | Decida quais ações da sua demonstração devem ser registradas ou gerar comprovantes. |

## Validação de agentes implantados com testes básicos

Ao implantar um agente (a aula 16), um **teste básico** é a verificação inicial mais barata para
confirmar que a implantação realmente responde. Este repositório inclui catálogos prontos para execução em
nos diretórios [tests/](./tests/README.md) para os agentes implantáveis das aulas
01, 04, 05 e 16, conectados à
[ação do GitHub](https://github.com/marketplace/actions/ai-smoke-test) AI Smoke Test
. Execute-os na guia **Actions** depois de implantar o agente da aula.
Os testes básicos são uma primeira etapa — a avaliação offline e online (das aulas 10 e 16)
mostra o quão *bom* é o agente.

## Ideias-chave em linguagem simples

### Ferramentas

Uma ferramenta é algo que o agente pode chamar para realizar tarefas fora do modelo. Uma boa ferramenta
tem um nome claro, uma função específica, entradas tipadas, saída previsível e uma forma segura
de falhar.

Para a demonstração do assistente do curso, uma ferramenta poderia ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conhecimento

O RAG ajuda o agente a responder com base em materiais de origem, em vez de fazer suposições. Neste
curso, esse material pode incluir arquivos README das aulas, exemplos de código ou recursos externos
vinculados às aulas.

Use RAG quando a resposta precisar se basear em documentos, dados ou arquivos atuais
do projeto.

### Planejamento

O planejamento é útil quando a solicitação tem mais de uma etapa. Mantenha os planos curtos e
visíveis o suficiente para que um desenvolvedor ou usuário possa analisá-los.

Para a demonstração, um plano poderia ser:

1. Encontre aulas relacionadas ao uso de ferramentas.
2. Resuma as aulas mais relevantes.
3. Recomende uma tarefa prática.

### Contexto

Contexto é o que o modelo vê naquele momento. Pouco contexto pode fazer o agente
deixar passar detalhes importantes. Contexto demais pode tornar o agente mais lento, mais caro
ou mais fácil de confundir.

Uma boa engenharia de contexto consiste em escolher as informações certas para a próxima
chamada ao modelo.

### Memória

Memória são informações salvas para uso posterior. Não salve tudo. Salve informações
somente quando forem úteis, seguras e fáceis de atualizar ou excluir.

Por exemplo, pode ser útil lembrar que "o aluno prefere exemplos em Python".
Em geral, não é recomendável lembrar dados pessoais sensíveis.

### Avaliação e observabilidade

A avaliação pergunta: o agente fez a coisa certa?

A observabilidade pergunta: conseguimos ver como isso aconteceu?

Em agentes de produção, acompanhe chamadas de modelo, chamadas de ferramentas, contexto recuperado,
latência, custo, falhas e feedback dos usuários.

### Confiança e segurança

Agentes confiáveis precisam de mais do que um prompt útil. Use ferramentas com o menor nível de privilégio necessário,
aprovação humana para ações de alto impacto, redação de dados quando necessário e logs ou
comprovantes das ações que precisam ser auditadas.

## Uma rotina de revisão de 15 minutos

Siga esta rotina após cada lição:

1. **Resuma a lição em uma frase.**
2. **Nomeie a nova capacidade do agente.** Por exemplo: uso de ferramentas, recuperação de informações,
   planejamento, memória, observabilidade ou segurança.
3. **Adicione-a à demonstração do assistente do curso.** O que muda na demonstração agora?
4. **Identifique o risco.** O que pode dar errado se essa capacidade for usada indevidamente?
5. **Escreva uma pergunta de teste.** Como você verificaria se o agente se comporta bem?

## Autoavaliação rápida

Antes de continuar, tente responder a estas perguntas:

1. O que um agente pode fazer por conta própria que um chatbot comum não pode?
2. De qual ferramenta seu agente precisaria primeiro e por quê?
3. Que fonte de conhecimento deve fundamentar a resposta do agente?
4. Que contexto deve ser incluído na próxima chamada de modelo?
5. Do que o agente deve se lembrar e o que deve evitar armazenar?
6. Quando o agente deve pedir aprovação humana?
7. Que logs, rastreamentos ou comprovantes ajudariam você a depurar ou auditar o agente mais tarde?

## Exercício final sugerido

No fim do curso, crie um pequeno agente que ajude um aluno a navegar neste
repositório.

Versão mínima:

- Aceite um tópico do usuário.
- Encontre as lições mais relevantes.
- Resuma o que ler primeiro.
- Sugira uma atividade prática.
- Mostre quais arquivos de lição ou links foram usados.

Versão ampliada:

- Lembre-se do idioma de programação preferido do aluno.
- Use um plano simples antes de responder.
- Adicione uma etapa de autoavaliação antes da resposta final.
- Registre as chamadas de ferramentas e as fontes recuperadas.
- Peça confirmação antes de iniciar tarefas de navegação no browser ou de automação da interface do usuário.

Isso oferece uma maneira simples, mas realista, de praticar ferramentas, RAG, planejamento,
contexto, memória, observabilidade e confiança em um único projeto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->