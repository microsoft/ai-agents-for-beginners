[![Introdução aos Agentes de IA](../../../translated_images/pt-PT/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Introdução aos Agentes de IA e Casos de Utilização de Agentes

Bem-vindo ao curso **Agentes de IA para Principiantes**! Este curso oferece-lhe o conhecimento fundamental — e código funcional real — para começar a construir Agentes de IA desde o início.

Venha dizer olá na <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidade Discord Azure AI</a> — está cheia de aprendizes e construtores de IA que ficam felizes em responder às suas perguntas.

Antes de começarmos a construir, vamos garantir que compreendemos realmente o que é um Agente de IA e quando faz sentido usar um.

---

## Introdução

Esta lição cobre:

- O que são Agentes de IA e os diferentes tipos que existem
- Que tipos de tarefas são mais adequadas para Agentes de IA
- Os blocos de construção essenciais que utilizará ao desenhar uma solução Agentic

## Objetivos de Aprendizagem

No final desta lição, deverá ser capaz de:

- Explicar o que é um Agente de IA e como se diferencia de uma solução de IA comum
- Saber quando utilizar um Agente de IA (e quando não)
- Esboçar um desenho básico de uma solução Agentic para um problema do mundo real

---

## Definição de Agentes de IA e Tipos de Agentes de IA

### O que são Agentes de IA?

Aqui está uma forma simples de pensar nisso:

> **Agentes de IA são sistemas que permitem que Modelos de Linguagem Grande (LLMs) realmente *façam coisas* — dando-lhes ferramentas e conhecimento para agir no mundo, não apenas responder a comandos.**

Vamos explorar isso um pouco:

- **Sistema** — Um Agente de IA não é apenas uma coisa. É uma coleção de partes a trabalhar em conjunto. No seu núcleo, cada agente tem três componentes:
  - **Ambiente** — O espaço em que o agente trabalha. Para um agente de reserva de viagens, este seria a própria plataforma de reservas.
  - **Sensores** — Como o agente lê o estado atual do seu ambiente. O nosso agente de viagens pode verificar disponibilidade de hotéis ou preços de voos.
  - **Atuadores** — Como o agente toma ações. O agente de viagens pode reservar um quarto, enviar uma confirmação ou cancelar uma reserva.

![O que são Agentes de IA?](../../../translated_images/pt-PT/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelos de Linguagem Grande** — Os agentes existiam antes dos LLMs, mas são estes que tornam os agentes modernos tão poderosos. Eles conseguem entender linguagem natural, raciocinar sobre o contexto e transformar um pedido vago do utilizador num plano concreto de ação.

- **Executar Ações** — Sem um sistema de agente, um LLM apenas gera texto. Dentro de um sistema de agente, o LLM pode realmente *executar* passos — pesquisar numa base de dados, chamar uma API, enviar uma mensagem.

- **Acesso a Ferramentas** — As ferramentas que o agente pode usar dependem (1) do ambiente em que está a correr e (2) do que o programador decidiu dar-lhe. Um agente de viagens pode pesquisar voos mas não editar registos de clientes — depende tudo do que configurou.

- **Memória + Conhecimento** — Os agentes podem ter memória de curto prazo (a conversa atual) e memória de longo prazo (uma base de dados de clientes, interações passadas). O agente de viagens pode "lembrar-se" que prefere assentos junto à janela.

---

### Os Diferentes Tipos de Agentes de IA

Nem todos os agentes são construídos da mesma forma. Aqui está um resumo dos principais tipos, usando um agente de reserva de viagens como exemplo contínuo:

| **Tipo de Agente** | **O que Faz** | **Exemplo de Agente de Viagens** |
|---|---|---|
| **Agentes Reflexos Simples** | Seguem regras codificadas — sem memória, sem planeamento. | Vê um email de reclamação → encaminha para o serviço ao cliente. Só isso. |
| **Agentes Reflexos Baseados em Modelo** | Mantém um modelo interno do mundo e atualiza-o à medida que as coisas mudam. | Acompanha preços históricos de voos e sinaliza rotas que estão subitamente caras. |
| **Agentes Baseados em Objetivos** | Tem um objetivo em mente e encontra passo a passo como alcançá-lo. | Reserva uma viagem completa (voos, carro, hotel) começando da sua localização atual para o seu destino. |
| **Agentes Baseados em Utilidade** | Não encontra apenas *uma* solução — encontra a *melhor* pesando as compensações. | Equilibra custo vs. conveniência para encontrar a viagem que melhor se ajusta às suas preferências. |
| **Agentes de Aprendizagem** | Melhora ao longo do tempo aprendendo com o feedback. | Ajusta recomendações futuras de reservas com base em resultados de inquéritos pós-viagem. |
| **Agentes Hierárquicos** | Um agente de alto nível divide o trabalho em subtarefas e delega a agentes de nível inferior. | Um pedido de "cancelar viagem" é dividido em: cancelar voo, cancelar hotel, cancelar aluguer de carro — cada um tratado por um sub-agente. |
| **Sistemas Multi-Agentes (MAS)** | Múltiplos agentes independentes a trabalhar juntos (ou competir). | Cooperativo: agentes separados tratam hotéis, voos e entretenimento. Competitivo: múltiplos agentes competem para preencher quartos de hotel ao melhor preço. |

As plataformas Microsoft também classificam agentes pela entidade que gere a orquestração — a lógica que decide qual passo acontece a seguir. Essas escolhas da plataforma são separadas dos tipos baseados em comportamento acima: seu assistente de viagens pode usar a orquestração da Microsoft ou o seu próprio código. Compare as opções em [Tipos de agentes Microsoft em resumo na Lição 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-microsoft-de-um-olhar).

---

## Quando Usar Agentes de IA

Só porque *pode* usar um Agente de IA não significa que deva sempre *usar*. Aqui estão as situações onde os agentes realmente se destacam:

![Quando usar Agentes de IA?](../../../translated_images/pt-PT/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas Abertos** — Quando os passos para resolver um problema não podem ser pré-programados. Precisa que o LLM descubra o caminho dinamicamente.
- **Processos em Vários Passos** — Tarefas que requerem usar ferramentas ao longo de vários turnos, não apenas uma consulta ou geração única.
- **Melhoria ao Longo do Tempo** — Quando quer que o sistema se torne mais inteligente com base no feedback do utilizador ou sinais do ambiente.

Vamos aprofundar quando (e quando *não*) usar Agentes de IA na lição **Construir Agentes de IA Confiáveis** mais à frente no curso.

---

## Noções Básicas de Soluções Agentic

### Desenvolvimento de Agentes

A primeira coisa que faz ao criar um agente é definir *o que pode fazer* — as suas ferramentas, ações e comportamentos.

Neste curso, usamos o **Microsoft Foundry Agent Service** como nossa plataforma principal. Suporta:

- Modelos de fornecedores como OpenAI, Mistral e Meta (Llama)
- Dados licenciados de fornecedores como Tripadvisor
- Definições padronizadas de ferramentas OpenAPI 3.0

### Padrões Agentic

Comunica-se com LLMs através de prompts. Com agentes, não consegue sempre criar manualmente cada prompt — o agente precisa agir em muitos passos. É aqui que entram os **Padrões Agentic**. São estratégias reutilizáveis para promptar e orquestrar LLMs de uma forma mais escalável e fiável.

Este curso está estruturado em torno dos padrões agentic mais comuns e úteis.

### Estruturas Agentic

Estruturas Agentic dão aos programadores modelos, ferramentas e infraestrutura prontos para construir agentes. Tornam mais fácil:

- Ligar ferramentas e capacidades
- Observar o que o agente está a fazer (e depurar quando algo corre mal)
- Colaborar entre múltiplos agentes

Neste curso, focamo-nos na **Microsoft Agent Framework (MAF)** para construir agentes prontos para produção.

---

## Exemplos de Código

Pronto para ver isto em ação? Aqui estão os exemplos de código para esta lição:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Tem Perguntas?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conectar-se com outros aprendizes, participar em horas de atendimento e obter respostas às suas perguntas sobre Agentes de IA pela comunidade.


---

## Teste Rápido deste Agente (Opcional)

Depois de aprender a implementar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), pode adicionar uma verificação rápida de saúde após o deploy deste `TravelAgent` da lição com o catálogo pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Veja [`tests/README.md`](../tests/README.md) para saber como executar.

---

## Lição Anterior

[Configuração do Curso](../00-course-setup/README.md)

## Próxima Lição

[Explorando Estruturas Agentic](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->