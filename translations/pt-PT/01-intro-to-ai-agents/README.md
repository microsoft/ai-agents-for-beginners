[![Introdução aos agentes de IA](../../../translated_images/pt-PT/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Introdução aos agentes de IA e casos de utilização de agentes

Bem-vindo ao **AI Agents for Beginners** curso! Este curso proporciona-lhe os conhecimentos fundamentais — e código funcional — para começar a criar agentes de IA de raiz.

Venha dizer olá na <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidade Azure AI Discord</a> — está repleta de pessoas a aprender e de criadores de IA que terão todo o gosto em responder às suas perguntas.

Antes de começarmos a criar, vamos garantir que compreendemos realmente o que um agente de IA *é* e quando faz sentido utilizá-lo.

---

## Introdução

Esta lição aborda:

- O que são agentes de IA e os diferentes tipos existentes
- Os tipos de tarefas para os quais os agentes de IA são mais adequados
- Os elementos fundamentais que utilizará ao conceber uma solução baseada em agentes

## Objetivos de aprendizagem

No final desta lição, deverá ser capaz de:

- Explicar o que é um agente de IA e em que difere de uma solução de IA convencional
- Saber quando recorrer a um agente de IA (e quando não o fazer)
- Esboçar uma conceção básica de uma solução baseada em agentes para um problema do mundo real

---

## Definir agentes de IA e os seus tipos

### O que são agentes de IA?

Eis uma forma simples de pensar no assunto:

> **Os agentes de IA são sistemas que permitem que os grandes modelos de linguagem (LLM) realmente *façam coisas* — dando-lhes ferramentas e conhecimentos para agirem no mundo, em vez de apenas responderem a pedidos.**

Vamos analisar isto melhor:

- **Sistema** — Um agente de IA não é apenas uma coisa. É um conjunto de componentes que trabalham em conjunto. No seu núcleo, todos os agentes têm três elementos:
  - **Ambiente** — O espaço em que o agente trabalha. Para um agente de reservas de viagens, seria a própria plataforma de reservas.
  - **Sensores** — A forma como o agente lê o estado atual do seu ambiente. O nosso agente de viagens poderia verificar a disponibilidade de hotéis ou os preços dos voos.
  - **Atuadores** — A forma como o agente executa ações. O agente de viagens poderia reservar um quarto, enviar uma confirmação ou cancelar uma reserva.

![O que são agentes de IA?](../../../translated_images/pt-PT/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grandes modelos de linguagem** — Os agentes já existiam antes dos LLM, mas são os LLM que tornam os agentes modernos tão poderosos. Conseguem compreender linguagem natural, raciocinar sobre o contexto e transformar um pedido vago do utilizador num plano de ação concreto.

- **Executar ações** — Sem um sistema de agentes, um LLM limita-se a gerar texto. Num sistema de agentes, o LLM pode realmente *executar* passos — pesquisar numa base de dados, chamar uma API, enviar uma mensagem.

- **Acesso a ferramentas** — As ferramentas que o agente pode utilizar dependem do (1) ambiente em que é executado e daquilo que (2) o programador decidiu disponibilizar-lhe. Um agente de viagens poderá pesquisar voos, mas não editar registos de clientes — tudo depende do que configurar.

- **Memória + conhecimento** — Os agentes podem ter memória de curto prazo (a conversa atual) e memória de longo prazo (uma base de dados de clientes, interações anteriores). O agente de viagens poderá «lembrar-se» de que prefere lugares à janela.

---

### Os diferentes tipos de agentes de IA

Nem todos os agentes são construídos da mesma forma. Eis uma descrição dos principais tipos, usando como exemplo um agente de reservas de viagens:

| **Tipo de agente** | **O que faz** | **Exemplo de agente de viagens** |
|---|---|---|
| **Agentes de reflexo simples** | Seguem regras codificadas — sem memória nem planeamento. | Recebe um e-mail de reclamação → reencaminha-o para o serviço de apoio ao cliente. E pronto. |
| **Agentes de reflexo baseados em modelos** | Mantêm um modelo interno do mundo e atualizam-no à medida que as coisas mudam. | Acompanham os preços históricos dos voos e assinalam rotas cujos preços aumentam subitamente. |
| **Agentes baseados em objetivos** | Têm um objetivo em mente e determinam, passo a passo, como o alcançar. | Reservam uma viagem completa (voos, carro, hotel) partindo da sua localização atual para o levar ao destino. |
| **Agentes baseados na utilidade** | Não se limitam a encontrar *uma* solução — encontram a *melhor* ponderando as vantagens e desvantagens. | Equilibram o custo e a conveniência para encontrar a viagem com a melhor pontuação de acordo com as suas preferências. |
| **Agentes de aprendizagem** | Melhoram com o tempo ao aprenderem com o feedback. | Ajustam as recomendações de reservas futuras com base nos resultados dos inquéritos após a viagem. |
| **Agentes hierárquicos** | Um agente de nível superior divide o trabalho em subtarefas e delega-as em agentes de nível inferior. | Um pedido para «cancelar viagem» é dividido em: cancelar o voo, cancelar o hotel e cancelar o aluguer de carro — cada tarefa é tratada por um subagente. |
| **Sistemas multiagente (SMA)** | Vários agentes independentes a trabalhar em conjunto (ou em competição). | Cooperativa: agentes distintos tratam de hotéis, voos e entretenimento. Competitiva: vários agentes competem para reservar quartos de hotel ao melhor preço. |

As plataformas Microsoft também classificam os agentes de acordo com quem executa a orquestração — a lógica que determina o passo seguinte. Estas opções de plataforma são distintas dos tipos acima, que se baseiam no comportamento: o seu assistente de viagens poderia utilizar a orquestração da Microsoft ou o seu próprio código. Compare as opções em [Panorâmica dos tipos de agentes da Microsoft na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando utilizar agentes de IA

Só porque *pode* utilizar um agente de IA, não significa que o deva *sempre*. Eis as situações em que os agentes se destacam realmente:

![Quando utilizar agentes de IA?](../../../translated_images/pt-PT/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas sem solução predefinida** — Quando não é possível programar antecipadamente os passos para resolver um problema. É necessário que o LLM determine dinamicamente o percurso a seguir.
- **Processos com várias etapas** — Tarefas que exigem a utilização de ferramentas ao longo de várias interações, e não apenas uma única consulta ou geração.
- **Melhoria ao longo do tempo** — Quando pretende que o sistema se torne mais inteligente com base no feedback dos utilizadores ou em sinais do ambiente.

Iremos aprofundar quando (e quando *não*) utilizar agentes de IA na lição **Criar agentes de IA fiáveis** mais adiante no curso.

---

## Fundamentos das soluções baseadas em agentes

### Desenvolvimento de agentes

A primeira coisa a fazer ao criar um agente é definir *o que pode fazer* — as suas ferramentas, ações e comportamentos.

Neste curso, utilizamos o **Microsoft Foundry Agent Service** como plataforma principal. Suporta:

- Modelos de fornecedores como OpenAI, Mistral e Meta (Llama)
- Dados licenciados de fornecedores como Tripadvisor
- Definições padronizadas de ferramentas OpenAPI 3.0

### Padrões baseados em agentes

A comunicação com os LLM é feita através de pedidos. Com agentes, nem sempre é possível criar manualmente cada pedido — o agente tem de agir ao longo de várias etapas. É aqui que entram os **padrões baseados em agentes** . São estratégias reutilizáveis para criar pedidos e orquestrar LLM de forma mais escalável e fiável.

Este curso está organizado em torno dos padrões baseados em agentes mais comuns e úteis.

### Estruturas de agentes

As estruturas de agentes fornecem aos programadores modelos, ferramentas e infraestrutura prontos a utilizar para criar agentes. Facilitam:

- A integração de ferramentas e capacidades
- A observação do que o agente está a fazer (e a depuração quando algo corre mal)
- A colaboração entre vários agentes

Neste curso, concentrar-nos-emos no **Microsoft Agent Framework (MAF)** para criar agentes prontos para produção.

---

## Exemplos de código

Antes de executar o bloco de notas Python, conclua as [verificações de configuração do curso e de início de sessão](../00-course-setup/README.md#verify-your-setup). Basta ter uma conta Microsoft pessoal com acesso ao projeto Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Tem perguntas?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para contactar com outras pessoas que estão a aprender, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA por parte da comunidade.


---

## Testar este agente (Opcional)

Depois de aprender a implementar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), pode adicionar uma verificação rápida do estado após a implementação para esta lição `TravelAgent` com o catálogo pronto a utilizar [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como o executar.

---

## Lição anterior

[Configuração do curso](../00-course-setup/README.md)

## Lição seguinte

[Explorar estruturas de agentes](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->