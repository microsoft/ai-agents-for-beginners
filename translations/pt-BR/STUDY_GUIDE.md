# Agentes de IA para Iniciantes - Guia de Estudo

Use este guia como um companheiro prático enquanto avança no curso. Ele
não pretende substituir as aulas. Ele ajuda você a decidir por onde começar, o que
observar em cada aula e como conectar as ideias em uma pequena demonstração funcional
de um agente.

Se esta é sua primeira vez aqui, comece pelo básico:

1. Leia a [Configuração do Curso](./00-course-setup/README.md).
2. Conclua as aulas 01 a 06 em ordem.
3. Tenha em mente uma pequena ideia de demonstração enquanto aprende.
4. Depois de cada aula, pergunte: "O que meu agente consegue fazer agora que não conseguia
   antes?"

## Uma demonstração simples para ter em mente

Uma boa maneira de aprender sobre agentes é acompanhar uma ideia de demonstração ao longo do curso.

Exemplo de demonstração: **um agente auxiliar para o curso**.

O usuário pergunta:

> "Quero aprender como os agentes usam ferramentas. Encontre as aulas certas, resuma o que
> devo ler primeiro e me dê uma breve tarefa prática."

Um chatbot comum pode responder com base no que já sabe. Um agente pode fazer mais:

1. **Ler ou pesquisar arquivos do curso** para encontrar as aulas certas.
2. **Usar ferramentas** para obter links de aulas, exemplos ou material de apoio.
3. **Planejar** um breve percurso de aprendizado em vez de dar uma única resposta longa.
4. **Usar o contexto** da conversa atual para manter o foco no objetivo
   do aluno.
5. **Lembrar preferências úteis** se o aplicativo oferecer suporte a memória.
6. **Mostrar rastreamentos, citações ou logs** para que o usuário entenda o que aconteceu.
7. **Aplicar salvaguardas** antes de executar ações arriscadas ou usar dados sensíveis.

Ao estudar cada aula, volte a essa demonstração e pergunte: que nova capacidade
esta aula acrescentaria?

## O que você está construindo

Ao final do curso, você deverá ser capaz de explicar e construir sistemas de agentes
que combinem estas partes:

| Parte | Significado em linguagem simples | Na demonstração |
|------|------------------------|-------------|
| Modelo | O mecanismo de raciocínio que interpreta a solicitação do usuário | Entende que o aluno quer aulas sobre uso de ferramentas |
| Ferramentas | Funções, APIs, arquivos, navegadores ou serviços que o agente pode usar | Pesquisa no repositório ou obtém o conteúdo das aulas |
| Conhecimento | Documentos ou dados usados para fundamentar a resposta | Arquivos README do curso e material das aulas |
| Contexto | Informações incluídas na próxima chamada ao modelo | O objetivo do usuário e os resultados das ferramentas |
| Memória | Informações salvas para uso posterior | O aluno prefere exemplos práticos em Python |
| Planejamento | Dividir um objetivo maior em etapas menores | Encontrar aulas, resumi-las e sugerir exercícios |
| Orquestração | Distribuir o trabalho entre ferramentas, etapas ou agentes | Um planejador chama uma ferramenta de pesquisa e depois um resumidor |
| Confiança | Segurança, proteção, avaliação e observabilidade | Registra chamadas de ferramentas e pede autorização antes de ações de alto impacto |

## Modelos, provedores e autenticação

A maioria dos exemplos Python na nuvem usa o **Microsoft Agent Framework (MAF)** com
`FoundryChatClient` e uma implantação de modelo em um projeto do **Microsoft Foundry** .
O código e as ferramentas do agente são executados no aplicativo ou no kernel do notebook; chamar
`as_agent()` não cria um agente salvo no Foundry. Algumas aulas chamam o Azure
OpenAI diretamente pela Responses API, enquanto a aula 17 é executada localmente com
o Foundry Local. Siga os pré-requisitos de cada aula e a [Configuração do Curso](./00-course-setup/README.md).

Para o Foundry, autentique-se com `az login` no mesmo ambiente que o kernel
do Jupyter. Uma conta pessoal da Microsoft com uma assinatura do Azure é aceita;
você não precisa de uma conta corporativa ou escolar nem de um novo tenant. O projeto do Foundry
deve estar no tenant e na assinatura selecionados, e o usuário autenticado precisa ter
a função **Foundry User** no projeto (anteriormente **Azure AI User**) ou permissões equivalentes no plano de dados
do projeto. A Configuração do Curso explica a seleção do tenant, o
`AZURE_TENANT_ID`opcional, a atribuição de funções e a verificação da configuração.

O curso fixa as versões das dependências principais de SDK em [`requirements.txt`](../../requirements.txt).
Algumas aulas têm pré-requisitos próprios. Por exemplo, o fluxo de trabalho da aula 11
demonstra a colaboração no mesmo processo e não exige o A2A SDK; instale
as [dependências opcionais do A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
cujas versões são fixadas separadamente, somente ao se conectar a um agente A2A remoto.

Escolha um provedor com base na aula e no seu ambiente:

- **Microsoft Foundry** — a principal opção em nuvem para notebooks do agent-framework.
- **Azure OpenAI** — usado diretamente por exemplos específicos; suas configurações de endpoint e implantação
  são separadas das configurações do projeto do Foundry.
- **Foundry Local** — executa modelos no dispositivo por meio de uma API compatível com OpenAI,
  sem um projeto na nuvem. Consulte [Configuração do Curso](./00-course-setup/README.md).
- **MiniMax** — um provedor opcional compatível com OpenAI para exemplos selecionados.

Os exemplos do curso não usam mais o GitHub Models, que foi descontinuado em julho de 2026 e
não oferece suporte à Responses API. Notas de versão antigas ainda podem mencionar
a migração.

Para comparar **agentes de prompt do Foundry**, **agentes hospedados**, e o ambiente de execução opcional
**Microsoft Copilot harness** , comece pela [visão geral dos tipos de agentes
da aula 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
O harness é uma opção de ambiente de execução para um agente de prompt, não um tipo de agente separado;
ele continua em versão prévia e não é recomendado para cargas de trabalho em produção.

## Escolha seu percurso de aprendizado

Você pode fazer o curso completo em ordem ou escolher um percurso com base no que deseja
construir.

| Se seu objetivo é... | Comece por | Depois estude |
|-----------------------|------------|------------|
| Entender o que são agentes | 01, 02, 03 | 04, 05, 06 |
| Construir um agente que usa ferramentas | 04 | 05, 07, 14 |
| Construir um agente baseado em RAG | 05 | 04, 06, 12 |
| Projetar fluxos de trabalho com várias etapas | 07 | 08, 09, 14 |
| Entender sistemas multiagentes | 08 | 07, 09, 11 |
| Preparar agentes para produção | 06, 10 | 12, 13, 16, 18 |
| Implantar e escalar agentes no Foundry | 10, 16 | 06, 13, 18 |
| Construir agentes locais / com prioridade para operação offline | 17 | 04, 05, 11 |
| Explorar protocolos e automação de navegador | 11, 15 | 10, 18 |

Dica: se você está começando com agentes, não pule as aulas 01 a 06. Elas fornecem o
vocabulário necessário para o restante do curso.

## Guia aula por aula

| Aula | O que você aprende | Experimente após a aula |
|--------|----------------|---------------------------|
| [01 - Introdução aos Agentes de IA](./01-intro-to-ai-agents/README.md) | O que diferencia um agente de um chatbot básico. | Explique sua ideia de demonstração como um agente, não apenas como um aplicativo de chat. |
| [02 - Frameworks para Agentes](./02-explore-agentic-frameworks/README.md) | Como os frameworks ajudam com modelos, ferramentas, estado e fluxos de trabalho, e as diferenças entre os tipos de agentes da Microsoft. | Escolha se sua demonstração precisa de um agente no mesmo processo, um agente de prompt salvo, o ambiente de execução harness em versão prévia ou um agente hospedado. |
| [03 - Padrões de Design para Agentes](./03-agentic-design-patterns/README.md) | Padrões comuns para projetar o comportamento de agentes. | Esboce a jornada do usuário antes de escrever código. |
| [04 - Uso de Ferramentas](./04-tool-use/README.md) | Como os agentes chamam ferramentas para obter dados ou executar ações. | Defina uma ferramenta de que seu agente de demonstração precisaria. |
| [05 - RAG para Agentes](./05-agentic-rag/README.md) | Como a recuperação de informações fundamenta as respostas dos agentes em documentos ou dados. | Decida em qual fonte de conhecimento sua demonstração deve pesquisar. |
| [06 - Agentes Confiáveis](./06-building-trustworthy-agents/README.md) | Como adicionar salvaguardas, supervisão e comportamentos mais seguros. | Adicione uma regra que determine quando o agente deve perguntar ao usuário antes de agir. |
| [07 - Design de Planejamento](./07-planning-design/README.md) | Como os agentes dividem objetivos maiores em etapas menores. | Escreva um plano de três etapas para a solicitação da sua demonstração. |
| [08 - Design Multiagente](./08-multi-agent/README.md) | Como dependências sequenciais e fluxos de trabalho concorrentes de fan-out/fan-in coordenam agentes especializados. | Decida se os agentes podem trabalhar de forma independente ou se um deve receber a saída de outro. |
| [09 - Metacognição](./09-metacognition/README.md) | Como os agentes podem revisar e melhorar suas próprias respostas. | Adicione uma autoverificação final antes de o agente responder. |
| [10 - Agentes de IA em Produção](./10-ai-agents-production/README.md) | O que muda quando um agente passa da demonstração para a produção. | Liste o que você monitoraria: qualidade, custo, latência e falhas. |
| [11 - Protocolos para Agentes](./11-agentic-protocols/README.md) | Como MCP, A2A e NLWeb conectam agentes a ferramentas, dados e outros agentes. Os exemplos de MCP usam o Python SDK 2.x atual; o fluxo de trabalho do notebook ocorre no mesmo processo, e as dependências para A2A remoto são opcionais. | Identifique onde um protocolo padrão poderia simplificar a integração e diferencie a colaboração local da comunicação A2A remota. |
| [12 - Engenharia de Contexto](./12-context-engineering/README.md) | Como selecionar, reduzir, isolar e gerenciar o contexto. | Decida o que deve entrar no prompt e o que deve ficar de fora. |
| [13 - Memória de Agentes](./13-agent-memory/README.md) | Como os agentes podem salvar informações úteis entre interações. | Escolha uma preferência segura que sua demonstração poderia lembrar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes específicos do framework para agentes e fluxos de trabalho, além da hospedagem de agentes LangChain/LangGraph no Microsoft Foundry. | Relacione as etapas da sua demonstração aos conceitos do framework. |
| [15 - Agentes de Uso de Computador](./15-browser-use/README.md) | Como os agentes podem interagir com navegadores ou interfaces de usuário, incluindo exemplos reais como o Microsoft Project Opal. | Escolha uma tarefa no navegador que ainda deva exigir confirmação do usuário. |
| [16 - Implantação de Agentes Escaláveis](./16-deploying-scalable-agents/README.md) | Como levar um agente do protótipo a uma implantação de produção escalável e observável no Microsoft Foundry (agentes hospedados, roteamento de modelos, cache, etapas de avaliação, testes de verificação). | Liste os aspectos de produção que sua demonstração ainda precisa considerar: hospedagem, roteamento, custo e avaliação. |
| [17 - Criação de Agentes de IA Locais](./17-creating-local-ai-agents/README.md) | Como construir agentes locais que são executados inteiramente na sua máquina com Foundry Local e Qwen (ferramentas locais, RAG local, MCP local). | Decida quais partes da sua demonstração devem permanecer privadas e ser executadas localmente. |
| [18 - Proteção de Agentes de IA](./18-securing-ai-agents/README.md) | Como tornar as ações dos agentes mais auditáveis e capazes de evidenciar adulterações. | Decida quais ações da sua demonstração devem ser registradas em logs ou comprovantes. |

## Validação de agentes implantados com testes de verificação

Ao implantar um agente (aula 16), um **teste de verificação** é a primeira verificação
mais barata para confirmar que a implantação realmente responde. Este repositório inclui
catálogos prontos para execução em [tests/](./tests/README.md) para os agentes implantáveis das aulas
01, 04, 05 e 16, integrados à GitHub Action
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Execute-os pela
aba **Actions** após implantar o agente da aula.
Os testes de verificação são uma primeira etapa — a avaliação offline e online (aulas 10 e 16)
mostra o quão *bom* é o agente.

## Ideias principais em termos acessíveis para iniciantes

### Ferramentas

Uma ferramenta é algo que o agente pode chamar para realizar trabalho fora do modelo. Uma boa ferramenta
tem um nome claro, uma função específica, entradas tipadas, saída previsível e uma maneira segura
de lidar com falhas.

Para a demonstração do auxiliar do curso, uma ferramenta poderia ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conhecimento

O RAG ajuda o agente a responder com base em material de referência em vez de fazer suposições. Neste
curso, esse material pode incluir READMEs das aulas, exemplos de código ou recursos externos
vinculados nas aulas.

Use RAG quando a resposta precisar ser fundamentada em documentos, dados ou arquivos atuais
do projeto.

### Planejamento

O planejamento é útil quando a solicitação tem mais de uma etapa. Mantenha os planos curtos e
suficientemente visíveis para que um desenvolvedor ou usuário possa examiná-los.

Para a demonstração, um plano poderia ser:

1. Encontrar aulas relacionadas ao uso de ferramentas.
2. Resumir as aulas mais relevantes.
3. Recomendar uma tarefa prática.

### Contexto

Contexto é o que o modelo vê naquele momento. Contexto insuficiente pode fazer o agente
deixar passar detalhes importantes. Contexto excessivo pode tornar o agente mais lento, mais caro
ou mais propenso a se confundir.

Uma boa engenharia de contexto significa escolher as informações certas para a próxima chamada
ao modelo.

### Memória

Memória é a informação salva para uso posterior. Não salve tudo. Salve informações
somente quando forem úteis, seguras e fáceis de atualizar ou excluir.

Por exemplo, pode ser útil lembrar que "o aluno prefere exemplos em Python".
Lembrar dados pessoais sensíveis geralmente não é.

### Avaliação e observabilidade

A avaliação pergunta: o agente fez a coisa certa?

A observabilidade pergunta: conseguimos ver como isso aconteceu?

Para agentes em produção, acompanhe chamadas ao modelo, chamadas a ferramentas, contexto recuperado,
latência, custo, falhas e feedback dos usuários.

### Confiança e segurança

Agentes confiáveis precisam de mais do que um prompt útil. Use ferramentas com privilégio mínimo,
aprovação humana para ações de alto impacto, mascaramento de dados quando necessário e logs ou
comprovantes para ações que precisam ser auditadas.

## Uma rotina de revisão de 15 minutos

Use esta rotina após cada lição:

1. **Resuma a lição em uma frase.**
2. **Dê nome à nova capacidade do agente.** Por exemplo: uso de ferramentas, recuperação,
   planejamento, memória, observabilidade ou segurança.
3. **Adicione-a à demonstração do assistente do curso.** O que muda agora na demonstração?
4. **Identifique o risco.** O que poderia dar errado se essa capacidade fosse usada indevidamente?
5. **Escreva uma pergunta de teste.** Como você verificaria se o agente se comporta bem?

## Autoavaliação rápida

Antes de prosseguir, tente responder a estas perguntas:

1. O que um agente pode fazer que um chatbot comum não consegue fazer sozinho?
2. De qual ferramenta seu agente precisaria primeiro, e por quê?
3. Qual fonte de conhecimento deve fundamentar a resposta do agente?
4. Que contexto deve ser incluído na próxima chamada ao modelo?
5. O que o agente deve lembrar e o que deve evitar armazenar?
6. Quando o agente deve pedir aprovação humana?
7. Que logs, rastros ou comprovantes ajudariam você a depurar ou auditar o agente mais tarde?

## Exercício final sugerido

No fim do curso, crie um pequeno agente que ajude um aluno a navegar por este
repositório.

Versão mínima:

- Aceitar um tópico do usuário.
- Encontrar as lições mais relevantes.
- Resumir o que ler primeiro.
- Sugerir uma tarefa prática.
- Mostrar quais arquivos de lição ou links foram usados.

Versão ampliada:

- Lembrar a linguagem de programação preferida do aluno.
- Usar um plano simples antes de responder.
- Adicionar uma etapa de autoavaliação antes da resposta final.
- Registrar chamadas a ferramentas e fontes recuperadas.
- Pedir confirmação antes de abrir tarefas de automação do navegador ou da interface.

Isso oferece uma maneira pequena, mas realista, de praticar ferramentas, RAG, planejamento,
contexto, memória, observabilidade e confiança em um único projeto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->