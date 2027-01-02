# Agentes de IA para principiantes — Guia de estudo

Utilize este guia como um complemento prático à medida que avança no curso. Não
se destina a substituir as aulas. Ajuda-o a decidir por onde começar, o que
procurar em cada aula e como ligar as ideias num pequeno agente de demonstração
.

Se é a sua primeira vez aqui, comece pelo mais simples:

1. Leia a [Configuração do curso](./00-course-setup/README.md).
2. Conclua as aulas 01 a 06 pela ordem indicada.
3. Mantenha em mente uma pequena ideia para uma demonstração enquanto aprende.
4. Depois de cada aula, pergunte: «O que pode o meu agente fazer agora que antes
   não podia?»

## Uma demonstração simples para ter em mente

Uma boa forma de aprender sobre agentes é acompanhar uma ideia de demonstração ao longo do curso.

Exemplo de demonstração: **um agente assistente para o curso**.

O utilizador pergunta:

> «Quero aprender como os agentes utilizam ferramentas. Encontre as aulas certas, resuma o que
> devo ler primeiro e proponha-me uma tarefa prática curta.»

Um chatbot normal pode responder com base no que já sabe. Um agente pode fazer mais:

1. **Ler ou pesquisar ficheiros do curso** para encontrar as aulas certas.
2. **Utilizar ferramentas** para obter ligações para aulas, exemplos ou material complementar.
3. **Planear** um percurso de aprendizagem curto em vez de dar uma resposta longa.
4. **Utilizar o contexto** da conversa atual para se manter focado no
   objetivo do aluno.
5. **Memorizar preferências úteis** se a aplicação suportar memória.
6. **Mostrar rastos, citações ou registos** para que o utilizador possa perceber o que aconteceu.
7. **Aplicar mecanismos de proteção** antes de realizar ações arriscadas ou utilizar dados sensíveis.

Ao estudar cada aula, volte a esta demonstração e pergunte: que nova capacidade
acrescentaria esta aula?

## Aquilo que irá construir

No final do curso, deverá conseguir explicar e criar sistemas de agentes
que combinam estes componentes:

| Componente | Significado em linguagem corrente | Na demonstração |
|------|------------------------|-------------|
| Modelo | O motor de raciocínio que interpreta o pedido do utilizador | Percebe que o aluno quer aulas sobre a utilização de ferramentas |
| Ferramentas | Funções, APIs, ficheiros, navegadores ou serviços que o agente pode utilizar | Pesquisa no repositório ou obtém conteúdo das aulas |
| Conhecimento | Documentos ou dados utilizados para fundamentar a resposta | Ficheiros README do curso e material das aulas |
| Contexto | Informação incluída na chamada seguinte ao modelo | O objetivo do utilizador e os resultados das ferramentas |
| Memória | Informação guardada para utilização posterior | O aluno prefere exemplos práticos em Python |
| Planeamento | Dividir um objetivo maior em passos mais pequenos | Encontrar aulas, resumi-las e sugerir exercícios |
| Orquestração | Encaminhar o trabalho entre ferramentas, etapas ou agentes | Um planeador chama uma ferramenta de pesquisa e, em seguida, um resumidor |
| Confiança | Segurança, avaliação e observabilidade | Regista as chamadas às ferramentas e pede autorização antes de ações com impacto significativo |

## Modelos, fornecedores e início de sessão

A maioria dos exemplos Python na cloud utiliza o **Microsoft Agent Framework (MAF)** com
`FoundryChatClient` e uma implementação de modelo num projeto do **Microsoft Foundry** .
O código do agente e as ferramentas são executados na sua aplicação ou no kernel do notebook; chamar
`as_agent()` não cria um agente do Foundry guardado. Algumas aulas chamam diretamente o Azure
OpenAI através da Responses API, enquanto a aula 17 é executada localmente com
o Foundry Local. Siga os pré-requisitos de cada aula e a [Configuração do curso](./00-course-setup/README.md).

Para utilizar o Foundry, inicie sessão com `az login` no mesmo ambiente que o seu kernel do Jupyter
. É suportada uma conta Microsoft pessoal com uma subscrição do Azure;
não precisa de uma conta profissional ou escolar, nem de um novo inquilino. O projeto do Foundry
tem de estar no inquilino e na subscrição selecionados, e o utilizador com sessão iniciada precisa da
função **Foundry User** — (anteriormente **Azure AI User**) — ou de permissões equivalentes no plano de dados
no projeto. A Configuração do curso explica a seleção do inquilino, a atribuição opcional
`AZURE_TENANT_ID`de funções e a verificação da configuração.

O curso fixa as dependências essenciais do SDK em [`requirements.txt`](../../requirements.txt).
Algumas aulas têm pré-requisitos próprios. Por exemplo, o fluxo de trabalho da aula 11
demonstra a colaboração no mesmo processo e não requer o SDK A2A; instale
os requisitos opcionais do A2A [fixados separadamente](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
apenas quando estabelecer ligação a um agente A2A remoto.

Escolha um fornecedor com base na aula e no seu ambiente:

- **Microsoft Foundry** — o percurso principal na cloud para notebooks do agent-framework.
- **Azure OpenAI** — utilizado diretamente em exemplos específicos; as respetivas definições de ponto final e implementação
  são independentes das definições do projeto do Foundry.
- **Foundry Local** — executa modelos no dispositivo através de uma API compatível com OpenAI,
  sem um projeto na cloud. Consulte a [Configuração do curso](./00-course-setup/README.md).
- **MiniMax** — um fornecedor opcional compatível com OpenAI para alguns exemplos.

Os exemplos do curso já não utilizam o GitHub Models, descontinuado em julho de 2026 e
sem suporte para a Responses API. As notas de versões antigas ainda podem mencionar
a migração.

Para comparar **agentes de prompt do Foundry**, **agentes alojados**, e o runtime opcional do
**Microsoft Copilot harness** , comece pela [visão geral dos tipos de agente da aula 02
A](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
harness é uma opção de runtime para um agente de prompt, não um tipo de agente separado;
continua em pré-visualização e não é recomendada para cargas de trabalho de produção.

## Escolha o seu percurso de aprendizagem

Pode fazer o curso completo pela ordem indicada ou avançar para um percurso consoante aquilo que pretende
criar.

| Se o seu objetivo é... | Comece por | Depois estude |
|-----------------------|------------|------------|
| Compreender o que são agentes | 01, 02, 03 | 04, 05, 06 |
| Criar um agente que utiliza ferramentas | 04 | 05, 07, 14 |
| Criar um agente baseado em RAG | 05 | 04, 06, 12 |
| Conceber fluxos de trabalho com várias etapas | 07 | 08, 09, 14 |
| Compreender sistemas multiagente | 08 | 07, 09, 11 |
| Preparar agentes para produção | 06, 10 | 12, 13, 16, 18 |
| Implementar e escalar agentes no Foundry | 10, 16 | 06, 13, 18 |
| Criar agentes locais / que funcionam primeiro sem ligação à Internet | 17 | 04, 05, 11 |
| Explorar protocolos e automação de navegadores | 11, 15 | 10, 18 |

Sugestão: se é novo no mundo dos agentes, não salte as aulas 01 a 06. Estas fornecem-lhe o
vocabulário de que precisará no resto do curso.

## Guia aula a aula

| Aula | O que aprende | Experimente isto depois da aula |
|--------|----------------|---------------------------|
| [01 - Introdução aos agentes de IA](./01-intro-to-ai-agents/README.md) | O que distingue um agente de um chatbot básico. | Explique a sua ideia de demonstração como um agente, não apenas como uma aplicação de chat. |
| [02 - Frameworks agênticos](./02-explore-agentic-frameworks/README.md) | Como os frameworks ajudam com modelos, ferramentas, estado e fluxos de trabalho, e quais as diferenças entre os tipos de agentes da Microsoft. | Escolha se a sua demonstração precisa de um agente no mesmo processo, de um agente de prompt guardado, do runtime harness em pré-visualização ou de um agente alojado. |
| [03 - Padrões de conceção agêntica](./03-agentic-design-patterns/README.md) | Padrões comuns para conceber o comportamento de agentes. | Esboce a experiência do utilizador antes de escrever código. |
| [04 - Utilização de ferramentas](./04-tool-use/README.md) | Como os agentes chamam ferramentas para obter dados ou realizar ações. | Defina uma ferramenta de que o agente da sua demonstração precisaria. |
| [05 - RAG agêntico](./05-agentic-rag/README.md) | Como a recuperação fundamenta as respostas dos agentes em documentos ou dados. | Decida que fonte de conhecimento a sua demonstração deve pesquisar. |
| [06 - Agentes fiáveis](./06-building-trustworthy-agents/README.md) | Como acrescentar mecanismos de proteção, supervisão e um comportamento mais seguro. | Acrescente uma regra que determine quando o agente deve primeiro perguntar ao utilizador. |
| [07 - Conceção do planeamento](./07-planning-design/README.md) | Como os agentes dividem objetivos maiores em passos mais pequenos. | Escreva um plano de três passos para o pedido da sua demonstração. |
| [08 - Conceção multiagente](./08-multi-agent/README.md) | Como as dependências sequenciais e os fluxos de distribuição concorrente/e agregação coordenam agentes especializados. | Decida se os agentes podem trabalhar de forma independente ou se um tem de receber o resultado de outro. |
| [09 - Metacognição](./09-metacognition/README.md) | Como os agentes podem rever e melhorar os seus próprios resultados. | Acrescente uma verificação final antes de o agente responder. |
| [10 - Agentes de IA em produção](./10-ai-agents-production/README.md) | O que muda quando um agente passa da demonstração à produção. | Enumere aquilo que monitorizaria: qualidade, custo, latência e falhas. |
| [11 - Protocolos agênticos](./11-agentic-protocols/README.md) | Como o MCP, o A2A e o NLWeb ligam agentes a ferramentas, dados e outros agentes. Os exemplos de MCP utilizam a versão atual 2.x do SDK Python; o fluxo de trabalho do notebook é executado no mesmo processo e as dependências para A2A remoto são opcionais. | Identifique onde um protocolo padrão poderia simplificar a integração e distinga a colaboração local da comunicação A2A remota. |
| [12 - Engenharia de contexto](./12-context-engineering/README.md) | Como selecionar, reduzir, isolar e gerir o contexto. | Decida o que deve estar no prompt e o que deve ficar de fora. |
| [13 - Memória dos agentes](./13-agent-memory/README.md) | Como os agentes podem guardar informação útil entre interações. | Escolha uma preferência segura que a sua demonstração poderia memorizar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes específicos do framework para agentes e fluxos de trabalho, além do alojamento de agentes LangChain/e LangGraph no Microsoft Foundry. | Associe os passos da sua demonstração aos conceitos do framework. |
| [15 - Agentes que utilizam o computador](./15-browser-use/README.md) | Como os agentes podem interagir com navegadores ou interfaces de utilizador, incluindo exemplos do mundo real como o Microsoft Project Opal. | Escolha uma tarefa de navegador que ainda deva exigir a confirmação do utilizador. |
| [16 - Implementação de agentes escaláveis](./16-deploying-scalable-agents/README.md) | Como transformar um agente de protótipo numa implementação escalável e observável em produção no Microsoft Foundry (— agentes alojados, encaminhamento de modelos, colocação em cache, etapas de avaliação e testes de fumo). | Enumere os aspetos de produção ainda necessários para a sua demonstração: alojamento, encaminhamento, custo e avaliação. |
| [17 - Criar agentes de IA locais](./17-creating-local-ai-agents/README.md) | Como criar agentes concebidos para funcionar primeiro localmente, inteiramente na sua máquina, com o Foundry Local e o Qwen (— ferramentas locais, RAG local e MCP local). | Decida que componentes da sua demonstração devem permanecer privados e ser executados localmente. |
| [18 - Proteger agentes de IA](./18-securing-ai-agents/README.md) | Como tornar as ações dos agentes mais auditáveis e invioláveis. | Decida que ações da sua demonstração devem ser registadas ou ter um comprovativo. |

## Validar agentes implementados com testes de fumo

Quando implementar um agente (na aula 16), um **teste de fumo** é a primeira verificação mais económica para
confirmar que a implementação responde efetivamente. Este repositório inclui catálogos prontos a executar
em [tests/](./tests/README.md) para os agentes implementáveis das aulas
01, 04, 05 e 16, integrados com a
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ação do GitHub
. Execute-os no separador **Actions** depois de implementar o agente da aula.
Os testes de fumo são uma primeira etapa — a avaliação offline e online das (aulas 10 e 16)
indica-lhe quão *bom* é o agente.

## Conceitos-chave explicados de forma simples

### Ferramentas

Uma ferramenta é algo que o agente pode chamar para realizar trabalho fora do modelo. Uma boa ferramenta
tem um nome claro, uma função específica, entradas tipadas, resultados previsíveis e uma forma segura
de falhar.

Para a demonstração do assistente do curso, uma ferramenta poderia ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conhecimento

O RAG ajuda o agente a responder com base em material de referência, em vez de adivinhar. Neste
curso, esse material poderia incluir ficheiros README das aulas, exemplos de código ou recursos externos
ligados a partir das aulas.

Utilize RAG quando a resposta tiver de se basear em documentos, dados ou ficheiros atuais
do projeto.

### Planeamento

O planeamento é útil quando o pedido tem mais do que uma etapa. Mantenha os planos curtos e
suficientemente visíveis para que um programador ou utilizador os possa analisar.

Para a demonstração, um plano poderia ser:

1. Encontrar aulas relacionadas com a utilização de ferramentas.
2. Resumir as aulas mais relevantes.
3. Recomendar uma tarefa prática.

### Contexto

Contexto é aquilo que o modelo vê neste momento. Um contexto demasiado reduzido pode fazer com que o agente
não detete detalhes importantes. Um contexto demasiado extenso pode tornar o agente mais lento, mais caro
ou mais fácil de confundir.

Uma boa engenharia de contexto consiste em escolher a informação certa para a chamada seguinte
ao modelo.

### Memória

A memória é informação guardada para utilização posterior. Não guarde tudo. Guarde informação
apenas quando for útil e segura, e quando for fácil atualizá-la ou eliminá-la.

Por exemplo, pode ser útil lembrar que «o aluno prefere exemplos em Python».
Normalmente, não é necessário memorizar dados pessoais sensíveis.

### Avaliação e observabilidade

A avaliação pergunta: o agente fez o que devia?

A observabilidade pergunta: conseguimos ver como aconteceu?

Em agentes de produção, acompanhe as chamadas ao modelo, as chamadas a ferramentas, o contexto recuperado,
a latência, os custos, as falhas e o feedback dos utilizadores.

### Confiança e segurança

Agentes fiáveis precisam de mais do que um prompt útil. Use ferramentas com o mínimo de privilégios,
aprovação humana para ações de grande impacto, ocultação de dados quando necessário e registos ou
comprovativos de ações que tenham de ser auditadas.

## Uma rotina de revisão de 15 minutos

Use esta rotina após cada lição:

1. **Resuma a lição numa frase.**
2. **Identifique a nova capacidade do agente.** Por exemplo: utilização de ferramentas, recuperação,
   planeamento, memória, observabilidade ou segurança.
3. **Adicione-a à demonstração do assistente do curso.** O que muda agora na demonstração?
4. **Identifique o risco.** O que poderia correr mal se esta capacidade fosse utilizada indevidamente?
5. **Escreva uma pergunta de teste.** Como verificaria se o agente se comporta bem?

## Autoavaliação rápida

Antes de avançar, tente responder a estas perguntas:

1. O que pode fazer um agente que um chatbot normal não consegue fazer por si só?
2. De que ferramenta precisaria primeiro o seu agente e porquê?
3. Que fonte de conhecimento deverá fundamentar a resposta do agente?
4. Que contexto deverá ser incluído na próxima chamada ao modelo?
5. De que deverá o agente lembrar-se e o que deverá evitar guardar?
6. Quando deverá o agente pedir aprovação humana?
7. Que registos, rastos ou comprovativos ajudariam a depurar ou auditar o agente mais tarde?

## Exercício final sugerido

No final do curso, crie um pequeno agente que ajude um formando a navegar neste
repositório.

Versão mínima:

- Aceitar um tópico do utilizador.
- Encontrar as lições mais relevantes.
- Resumir o que ler primeiro.
- Sugerir uma tarefa prática.
- Mostrar que ficheiros de lições ou ligações foram utilizados.

Versão avançada:

- Lembrar-se da linguagem de programação preferida do formando.
- Utilizar um plano simples antes de responder.
- Adicionar uma etapa de autoavaliação antes da resposta final.
- Registar as chamadas a ferramentas e as fontes recuperadas.
- Pedir confirmação antes de iniciar tarefas de navegação no browser ou de automatização da interface do utilizador.

Isto proporciona-lhe uma forma pequena, mas realista, de praticar ferramentas, RAG, planeamento,
contexto, memória, observabilidade e confiança num único projeto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->