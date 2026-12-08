[![Introdução aos agentes de IA](../../../translated_images/pt-PT/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Introdução aos agentes de IA e casos de utilização de agentes

Bem-vindo ao curso **Agentes de IA para principiantes**! Este curso fornece-lhe os conhecimentos fundamentais — e código funcional — de que precisa para começar a criar agentes de IA de raiz.

Venha dizer olá na <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidade do Discord do Azure AI</a> — está repleta de pessoas que estão a aprender e a criar soluções de IA, e que terão todo o gosto em responder às suas perguntas.

Antes de começarmos a criar, vamos garantir que compreendemos realmente o que *é* um agente de IA e em que situações faz sentido utilizar um.

---

## Introdução

Esta lição aborda:

- O que são agentes de IA e os diferentes tipos existentes
- Os tipos de tarefas para os quais os agentes de IA são mais adequados
- Os elementos fundamentais que irá utilizar ao conceber uma solução agêntica

## Objetivos de aprendizagem

No final desta lição, deverá ser capaz de:

- Explicar o que é um agente de IA e em que difere de uma solução de IA normal
- Saber quando utilizar um agente de IA (e quando não o fazer)
- Esboçar a conceção de uma solução agêntica básica para um problema do mundo real

---

## Definição de agentes de IA e tipos de agentes de IA

### O que são agentes de IA?

Eis uma forma simples de pensar sobre o assunto:

> **Os agentes de IA são sistemas que permitem aos modelos de linguagem de grande dimensão (LLMs) *fazer coisas* — dando-lhes ferramentas e conhecimentos para agirem no mundo, em vez de apenas responderem a instruções.**

Vamos analisar isto com um pouco mais de detalhe:

- **Sistema** — Um agente de IA não é apenas uma coisa. É um conjunto de componentes que trabalham em conjunto. No seu núcleo, todos os agentes têm três elementos:
  - **Ambiente** — O espaço em que o agente trabalha. No caso de um agente de reservas de viagens, seria a própria plataforma de reservas.
  - **Sensores** — A forma como o agente lê o estado atual do seu ambiente. O nosso agente de viagens poderá verificar a disponibilidade de hotéis ou os preços dos voos.
  - **Atuadores** — A forma como o agente atua. O agente de viagens poderá reservar um quarto, enviar uma confirmação ou cancelar uma reserva.

![O que são agentes de IA?](../../../translated_images/pt-PT/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelos de linguagem de grande dimensão** — Os agentes já existiam antes dos LLMs, mas são os LLMs que tornam os agentes modernos tão poderosos. Conseguem compreender a linguagem natural, raciocinar sobre o contexto e transformar um pedido vago do utilizador num plano de ação concreto.

- **Executar ações** — Sem um sistema de agentes, um LLM limita-se a gerar texto. Num sistema de agentes, o LLM pode *executar* passos — pesquisar numa base de dados, chamar uma API, enviar uma mensagem.

- **Acesso a ferramentas** — As ferramentas que o agente pode utilizar dependem de (1) o ambiente em que está a ser executado e (2) aquilo que o programador escolheu disponibilizar-lhe. Um agente de viagens poderá pesquisar voos, mas não editar registos de clientes — tudo depende do que configurar.

- **Memória + conhecimento** — Os agentes podem ter memória de curto prazo (a conversa atual) e memória de longo prazo (uma base de dados de clientes, interações anteriores). O agente de viagens poderá «lembrar-se» de que prefere lugares à janela.

---

### Os diferentes tipos de agentes de IA

Nem todos os agentes são criados da mesma forma. Eis uma descrição dos principais tipos, usando como exemplo contínuo um agente de reservas de viagens:

| **Tipo de agente** | **O que faz** | **Exemplo de agente de viagens** |
|---|---|---|
| **Agentes de reflexo simples** | Seguem regras codificadas — sem memória nem planeamento. | Recebem um e-mail de reclamação → reencaminham-no para o serviço de apoio ao cliente. E pronto. |
| **Agentes de reflexo baseados em modelos** | Mantêm um modelo interno do mundo e atualizam-no à medida que as coisas mudam. | Acompanham os preços históricos dos voos e assinalam rotas que se tornam subitamente caras. |
| **Agentes baseados em objetivos** | Têm um objetivo em mente e determinam como o alcançar passo a passo. | Reservam uma viagem completa (voos, carro, hotel), partindo da sua localização atual, para o levar ao seu destino. |
| **Agentes baseados na utilidade** | Não se limitam a encontrar *uma* solução — encontram a *melhor*, ponderando as vantagens e desvantagens. | Equilibram o custo e a conveniência para encontrar a viagem com a melhor pontuação de acordo com as suas preferências. |
| **Agentes de aprendizagem** | Melhoram com o tempo através da aprendizagem com base no feedback. | Ajustam as recomendações de reservas futuras com base nos resultados dos inquéritos após a viagem. |
| **Agentes hierárquicos** | Um agente de alto nível divide o trabalho em subtarefas e delega-as em agentes de nível inferior. | Um pedido para «cancelar a viagem» é dividido em: cancelar o voo, cancelar o hotel, cancelar o aluguer do carro — cada tarefa é tratada por um subagente. |
| **Sistemas multiagente (MAS)** | Vários agentes independentes trabalham em conjunto (ou competem entre si). | Cooperativos: agentes separados tratam dos hotéis, voos e atividades de lazer. Competitivos: vários agentes competem para preencher quartos de hotel ao melhor preço. |

As plataformas Microsoft também classificam os agentes de acordo com quem executa a orquestração — a lógica que decide qual o passo seguinte. Estas opções de plataforma são distintas dos tipos baseados no comportamento acima: o seu assistente de viagens pode utilizar a orquestração da Microsoft ou o seu próprio código. Compare as opções em [Tipos de agentes da Microsoft num relance na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando utilizar agentes de IA

O facto de *poder* utilizar um agente de IA não significa que deva sempre *fazê-lo*. Eis as situações em que os agentes se destacam:

![Quando utilizar agentes de IA?](../../../translated_images/pt-PT/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas abertos** — Quando os passos para resolver um problema não podem ser pré-programados. É necessário que o LLM determine o percurso dinamicamente.
- **Processos com vários passos** — Tarefas que exigem a utilização de ferramentas ao longo de várias interações, não apenas uma única consulta ou geração.
- **Melhoria ao longo do tempo** — Quando pretende que o sistema se torne mais inteligente com base no feedback dos utilizadores ou em sinais do ambiente.

Iremos aprofundar quando (e quando *não*) utilizar agentes de IA na lição **Criar agentes de IA fidedignos**, mais adiante no curso.

---

## Noções básicas de soluções agênticas

### Desenvolvimento de agentes

A primeira coisa a fazer ao criar um agente é definir *o que pode fazer* — as suas ferramentas, ações e comportamentos.

Neste curso, utilizamos o **Microsoft Foundry Agent Service** como plataforma principal. Suporta:

- Modelos de fornecedores como OpenAI, Mistral e Meta (Llama)
- Dados licenciados de fornecedores como Tripadvisor
- Definições de ferramentas OpenAPI 3.0 normalizadas

### Padrões agênticos

Comunica com os LLMs através de instruções. Com agentes, nem sempre é possível preparar manualmente cada instrução — o agente tem de agir ao longo de muitos passos. É aqui que entram os **padrões agênticos**. São estratégias reutilizáveis para criar instruções e orquestrar LLMs de forma mais escalável e fiável.

Este curso está estruturado em torno dos padrões agênticos mais comuns e úteis.

### Estruturas agênticas

As estruturas agênticas fornecem aos programadores modelos, ferramentas e infraestrutura prontos a utilizar para criar agentes. Facilitam:

- A ligação de ferramentas e capacidades
- A observação do que o agente está a fazer (e a depuração quando algo corre mal)
- A colaboração entre vários agentes

Neste curso, concentramo-nos no **Microsoft Agent Framework (MAF)** para criar agentes prontos para produção.

---

## Exemplos de código

Antes de executar o notebook Python, conclua as [verificações de configuração do curso e de início de sessão](../00-course-setup/README.md#verify-your-setup). É suficiente ter uma conta Microsoft pessoal com acesso ao projeto Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Tem perguntas?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para contactar outras pessoas que estão a aprender, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA junto da comunidade.


---

## Testar rapidamente este agente (opcional)

Depois de aprender a implementar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), pode adicionar uma verificação rápida do estado após a implementação para o `TravelAgent` desta lição, utilizando o catálogo pronto a usar [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como o executar.

---

## Lição anterior

[Configuração do curso](../00-course-setup/README.md)

## Lição seguinte

[Explorar estruturas agênticas](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->