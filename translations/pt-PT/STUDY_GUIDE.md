# Agentes de IA para principiantes - Guia de estudo

Use este guia como um apoio prático ao longo do curso. Não se destina
a substituir as lições. Ajuda-o a decidir por onde começar, a que deve
prestar atenção em cada lição e como ligar as ideias para criar uma pequena demonstração
funcional de um agente.

Se é a primeira vez que está aqui, comece pelo mais simples:

1. Leia a [Configuração do curso](./00-course-setup/README.md).
2. Conclua as lições 01-06 por ordem.
3. Tenha em mente uma pequena ideia para uma demonstração enquanto aprende.
4. Após cada lição, pergunte: «O que é que o meu agente consegue fazer agora que não conseguia fazer
   antes?»

## Uma demonstração simples a ter em mente

Uma boa forma de aprender sobre agentes é acompanhar uma ideia de demonstração ao longo do curso.

Exemplo de demonstração: **um agente de apoio ao curso**.

O utilizador pergunta:

> «Quero aprender como os agentes usam ferramentas. Encontra as lições certas, resume o que
> devo ler primeiro e dá-me uma pequena tarefa prática.»

Um chatbot normal pode responder com base no que já sabe. Um agente pode fazer mais:

1. **Ler ou pesquisar ficheiros do curso** para encontrar as lições certas.
2. **Usar ferramentas** para obter ligações para lições, exemplos ou materiais de apoio.
3. **Planear** um percurso de aprendizagem curto em vez de dar uma resposta longa.
4. **Usar o contexto** da conversa atual para se manter focado no objetivo
   do formando.
5. **Recordar preferências úteis** se a aplicação suportar memória.
6. **Mostrar rastos, citações ou registos** para que o utilizador possa compreender o que aconteceu.
7. **Aplicar salvaguardas** antes de realizar ações arriscadas ou utilizar dados sensíveis.

À medida que estuda cada lição, volte a esta demonstração e pergunte: que nova capacidade
acrescentaria esta lição?

## O que está a aprender a construir

No final do curso, deverá ser capaz de explicar e construir sistemas de agentes
que combinem estas componentes:

| Componente | Significado em linguagem simples | Na demonstração |
|------|------------------------|-------------|
| Modelo | O motor de raciocínio que interpreta o pedido do utilizador | Compreende que o formando quer lições sobre o uso de ferramentas |
| Ferramentas | Funções, APIs, ficheiros, browsers ou serviços que o agente pode usar | Pesquisa no repositório ou obtém conteúdos das lições |
| Conhecimento | Documentos ou dados usados para fundamentar a resposta | Ficheiros README do curso e material das lições |
| Contexto | Informação incluída na próxima chamada ao modelo | O objetivo do utilizador e os resultados das ferramentas |
| Memória | Informação guardada para utilização posterior | O formando prefere exemplos práticos em Python |
| Planeamento | Divisão de um objetivo maior em passos mais pequenos | Encontrar lições, resumi-las e sugerir exercícios práticos |
| Orquestração | Encaminhamento do trabalho entre ferramentas, passos ou agentes | Um planeador chama uma ferramenta de pesquisa e depois um agente de resumo |
| Confiança | Segurança, proteção, avaliação e observabilidade | Regista as chamadas às ferramentas e pede confirmação antes de ações de grande impacto |

## Modelos, fornecedores e início de sessão

A maioria dos exemplos Python na cloud usa o **Microsoft Agent Framework (MAF)** com
`FoundryChatClient` e uma implementação de modelo num projeto **Microsoft Foundry** .
O código do agente e as ferramentas são executados na sua aplicação ou no kernel do notebook; chamar
`as_agent()` não cria um agente Foundry guardado. Algumas lições chamam o Azure
OpenAI diretamente através da Responses API, enquanto a lição 17 é executada localmente com
o Foundry Local. Siga os pré-requisitos de cada lição e a [Configuração do curso](./00-course-setup/README.md).

Para o Foundry, inicie sessão com `az login` no mesmo ambiente que o seu kernel
Jupyter. É suportada uma conta Microsoft pessoal com uma subscrição do Azure;
não precisa de uma conta profissional ou escolar nem de um novo tenant. O projeto Foundry
tem de estar no tenant e na subscrição selecionados, e o utilizador com sessão iniciada precisa
da função **Foundry User** no projeto (anteriormente **Azure AI User**) ou de permissões equivalentes no plano de dados
do projeto. A Configuração do curso explica a seleção do tenant, o elemento opcional
`AZURE_TENANT_ID`, a atribuição de funções e a verificação da configuração.

O curso fixa as versões das dependências principais do SDK em [`requirements.txt`](../../requirements.txt).
Algumas lições têm pré-requisitos distintos. Por exemplo, o fluxo de trabalho da lição 11
demonstra a colaboração no mesmo processo e não requer o SDK A2A; instale
os [requisitos opcionais de A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
com versões fixadas separadamente apenas ao ligar-se a um agente A2A remoto.

Escolha um fornecedor com base na lição e no seu ambiente:

- **Microsoft Foundry** — a opção principal na cloud para notebooks do agent-framework.
- **Azure OpenAI** — usado diretamente por exemplos específicos; as definições do respetivo endpoint e da implementação
  são independentes das definições do projeto Foundry.
- **Foundry Local** — executa modelos no dispositivo através de uma API compatível com OpenAI,
  sem um projeto na cloud. Consulte a [Configuração do curso](./00-course-setup/README.md).
- **MiniMax** — um fornecedor opcional compatível com OpenAI para determinados exemplos.

Os exemplos do curso já não usam o GitHub Models, que foi descontinuado em julho de 2026 e
não suporta a Responses API. As notas de versão antigas ainda podem mencionar
a migração.

Para comparar **agentes de prompt do Foundry**, **agentes alojados**, e o ambiente de execução opcional
**Microsoft Copilot harness** comece pela [visão geral dos tipos de agentes
da lição 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
O harness é uma opção de ambiente de execução para um agente de prompt, não um tipo de agente separado;
continua em pré-visualização e não é recomendado para cargas de trabalho de produção.

## Escolha o seu percurso de aprendizagem

Pode fazer o curso completo por ordem ou avançar para um percurso baseado no que pretende
construir.

| Se o seu objetivo é... | Comece por | Depois estude |
|-----------------------|------------|------------|
| Compreender o que são agentes | 01, 02, 03 | 04, 05, 06 |
| Criar um agente que usa ferramentas | 04 | 05, 07, 14 |
| Criar um agente baseado em RAG | 05 | 04, 06, 12 |
| Conceber fluxos de trabalho com vários passos | 07 | 08, 09, 14 |
| Compreender sistemas multiagente | 08 | 07, 09, 11 |
| Preparar agentes para produção | 06, 10 | 12, 13, 16, 18 |
| Implementar e dimensionar agentes no Foundry | 10, 16 | 06, 13, 18 |
| Criar agentes locais / agentes que privilegiem o funcionamento offline | 17 | 04, 05, 11 |
| Explorar protocolos e automação de browsers | 11, 15 | 10, 18 |

Sugestão: se está a começar a aprender sobre agentes, não salte as lições 01-06. Dão-lhe o
vocabulário de que precisará para o resto do curso.

## Guia lição a lição

| Lição | O que vai aprender | Experimente isto após a lição |
|--------|----------------|---------------------------|
| [01 - Introdução aos agentes de IA](./01-intro-to-ai-agents/README.md) | O que distingue um agente de um chatbot básico. | Explique a sua ideia de demonstração como um agente, e não apenas como uma aplicação de conversação. |
| [02 - Frameworks para agentes](./02-explore-agentic-frameworks/README.md) | Como as frameworks ajudam com modelos, ferramentas, estado e fluxos de trabalho, e as diferenças entre os tipos de agentes da Microsoft. | Escolha se a sua demonstração precisa de um agente no mesmo processo, de um agente de prompt guardado, do ambiente de execução harness em pré-visualização ou de um agente alojado. |
| [03 - Padrões de conceção de agentes](./03-agentic-design-patterns/README.md) | Padrões comuns para conceber o comportamento de agentes. | Esboce o percurso do utilizador antes de escrever código. |
| [04 - Uso de ferramentas](./04-tool-use/README.md) | Como os agentes chamam ferramentas para obter dados ou realizar ações. | Defina uma ferramenta de que o seu agente de demonstração precisaria. |
| [05 - RAG com agentes](./05-agentic-rag/README.md) | Como a recuperação de informação fundamenta as respostas dos agentes em documentos ou dados. | Decida que fonte de conhecimento a sua demonstração deve pesquisar. |
| [06 - Agentes fiáveis](./06-building-trustworthy-agents/README.md) | Como adicionar salvaguardas, supervisão e comportamentos mais seguros. | Adicione uma regra para determinar quando o agente deve perguntar primeiro ao utilizador. |
| [07 - Conceção do planeamento](./07-planning-design/README.md) | Como os agentes dividem objetivos maiores em passos mais pequenos. | Escreva um plano de três passos para o pedido da sua demonstração. |
| [08 - Conceção multiagente](./08-multi-agent/README.md) | Como as dependências sequenciais e os fluxos de trabalho concorrentes de distribuição/e agregação coordenam agentes especializados. | Decida se os agentes podem trabalhar independentemente ou se um tem de receber o resultado de outro. |
| [09 - Metacognição](./09-metacognition/README.md) | Como os agentes podem rever e melhorar os seus próprios resultados. | Adicione uma verificação final antes de o agente responder. |
| [10 - Agentes de IA em produção](./10-ai-agents-production/README.md) | O que muda quando um agente passa de demonstração a produção. | Liste o que monitorizaria: qualidade, custo, latência e falhas. |
| [11 - Protocolos para agentes](./11-agentic-protocols/README.md) | Como MCP, A2A e NLWeb ligam agentes a ferramentas, dados e outros agentes. Os exemplos MCP usam o SDK Python 2.x atual; o fluxo de trabalho do notebook decorre no mesmo processo e as dependências para A2A remoto são opcionais. | Identifique onde um protocolo normalizado poderia simplificar a integração e distinga a colaboração local da comunicação A2A remota. |
| [12 - Engenharia de contexto](./12-context-engineering/README.md) | Como selecionar, reduzir, isolar e gerir o contexto. | Decida o que deve fazer parte do prompt e o que deve ficar de fora. |
| [13 - Memória dos agentes](./13-agent-memory/README.md) | Como os agentes podem guardar informação útil entre interações. | Escolha uma preferência segura que a sua demonstração possa recordar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes específicos da framework para agentes e fluxos de trabalho, bem como o alojamento de agentes LangChain/LangGraph no Microsoft Foundry. | Associe os passos da sua demonstração aos conceitos da framework. |
| [15 - Agentes de utilização de computadores](./15-browser-use/README.md) | Como os agentes podem interagir com browsers ou interfaces de utilizador, incluindo exemplos reais como o Microsoft Project Opal. | Escolha uma tarefa no browser que deva continuar a exigir confirmação do utilizador. |
| [16 - Implementação de agentes escaláveis](./16-deploying-scalable-agents/README.md) | Como passar um agente de protótipo a uma implementação de produção escalável e observável no Microsoft Foundry (agentes alojados, encaminhamento de modelos, colocação em cache, pontos de controlo de avaliação, testes de verificação). | Liste os aspetos de produção de que a sua demonstração ainda precisa: alojamento, encaminhamento, custo e avaliação. |
| [17 - Criação de agentes de IA locais](./17-creating-local-ai-agents/README.md) | Como criar agentes que privilegiem a execução local e que sejam executados inteiramente na sua máquina com Foundry Local e Qwen (ferramentas locais, RAG local, MCP local). | Decida que partes da sua demonstração devem permanecer privadas e ser executadas localmente. |
| [18 - Proteção de agentes de IA](./18-securing-ai-agents/README.md) | Como tornar as ações dos agentes mais auditáveis e capazes de revelar adulterações. | Decida que ações da sua demonstração devem ser registadas ou ter um comprovativo. |

## Validar agentes implementados com testes de verificação

Quando implementa um agente (lição 16), um **teste de verificação** é a primeira verificação de menor custo
para confirmar que a implementação responde efetivamente. Este repositório inclui catálogos prontos a executar
em [tests/](./tests/README.md) para os agentes implementáveis das lições
01, 04, 05 e 16, ligados à ação
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) do GitHub
. Execute-os a partir do separador **Actions** depois de implementar o agente da lição.
Os testes de verificação são um primeiro ponto de controlo — a avaliação offline e online (lições 10 e 16)
permite-lhe saber *quão bom* é o agente.

## Ideias essenciais em termos acessíveis a principiantes

### Ferramentas

Uma ferramenta é algo que o agente pode chamar para realizar trabalho fora do modelo. Uma boa ferramenta
tem um nome claro, uma função bem delimitada, entradas tipadas, resultados previsíveis e uma forma segura
de falhar.

Para a demonstração do agente de apoio ao curso, uma ferramenta poderia ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conhecimento

O RAG ajuda o agente a responder com base em material de origem, em vez de adivinhar. Neste
curso, esse material pode consistir nos ficheiros README das lições, em exemplos de código ou em recursos externos
referenciados nas lições.

Use RAG quando a resposta deve ser fundamentada em documentos, dados ou ficheiros atuais
do projeto.

### Planeamento

O planeamento é útil quando o pedido tem mais do que um passo. Mantenha os planos curtos e
suficientemente visíveis para que um programador ou utilizador os possa inspecionar.

Para a demonstração, um plano poderia ser:

1. Encontrar lições relacionadas com o uso de ferramentas.
2. Resumir as lições mais relevantes.
3. Recomendar uma tarefa prática.

### Contexto

O contexto é o que o modelo vê neste momento. Demasiado pouco contexto pode fazer com que o agente
não detete detalhes importantes. Demasiado contexto pode tornar o agente mais lento, mais dispendioso
ou mais fácil de confundir.

Uma boa engenharia de contexto implica escolher a informação certa para a próxima chamada
ao modelo.

### Memória

A memória é informação guardada para mais tarde. Não guarde tudo. Guarde informação
apenas quando for útil, segura e fácil de atualizar ou eliminar.

Por exemplo, pode ser útil recordar que «o formando prefere exemplos em Python».
Memorizar dados pessoais sensíveis normalmente não é.

### Avaliação e Observabilidade

A avaliação pergunta: o agente fez a coisa certa?

A observabilidade pergunta: conseguimos ver como aconteceu?

No caso de agentes em produção, acompanhe as chamadas ao modelo, as chamadas às ferramentas, o contexto
recuperado, a latência, os custos, as falhas e o feedback dos utilizadores.

### Confiança e Segurança

Os agentes de confiança precisam de mais do que um prompt útil. Utilize ferramentas com o mínimo de privilégios,
aprovação humana para ações de grande impacto, ocultação de dados quando necessário e registos ou
comprovativos das ações que têm de ser auditadas.

## Uma Rotina de Revisão de 15 Minutos

Utilize esta rotina após cada lição:

1. **Resuma a lição numa frase.**
2. **Identifique a nova capacidade do agente.** Por exemplo: utilização de ferramentas, recuperação,
   planeamento, memória, observabilidade ou segurança.
3. **Acrescente-a à demonstração do assistente do curso.** O que muda agora na demonstração?
4. **Identifique o risco.** O que poderia correr mal se esta capacidade fosse utilizada indevidamente?
5. **Escreva uma pergunta de teste.** Como verificaria se o agente se comporta corretamente?

## Autoverificação Rápida

Antes de avançar, tente responder a estas perguntas:

1. O que consegue fazer um agente que um chatbot comum não consegue fazer sozinho?
2. De que ferramenta precisaria primeiro o seu agente e porquê?
3. Que fonte de conhecimento deve servir de base à resposta do agente?
4. Que contexto deve ser incluído na próxima chamada ao modelo?
5. De que se deve lembrar o agente e que informações deve evitar guardar?
6. Quando deve o agente pedir aprovação humana?
7. Que registos, rastos ou comprovativos o ajudariam a depurar ou auditar o agente mais tarde?

## Exercício Final Sugerido

No final do curso, crie um pequeno agente que ajude um formando a navegar neste
repositório.

Versão mínima:

- Aceitar um tópico indicado pelo utilizador.
- Encontrar as lições mais relevantes.
- Resumir o que deve ser lido primeiro.
- Sugerir uma tarefa prática.
- Indicar que ficheiros de lições ou ligações foram utilizados.

Versão alargada:

- Lembrar-se da linguagem de programação preferida do formando.
- Utilizar um plano simples antes de responder.
- Acrescentar uma etapa de autoverificação antes da resposta final.
- Registar as chamadas às ferramentas e as fontes recuperadas.
- Pedir confirmação antes de iniciar tarefas de navegação ou de automatização da interface.

Isto dá-lhe uma forma pequena, mas realista, de praticar ferramentas, RAG, planeamento,
contexto, memória, observabilidade e confiança num único projeto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->