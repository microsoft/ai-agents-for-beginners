[![Introdução aos agentes de IA](../../../translated_images/pt-BR/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Introdução aos agentes de IA e aos casos de uso de agentes

Boas-vindas ao curso **Agentes de IA para Iniciantes** !! Este curso oferece os conhecimentos fundamentais — e código funcional — para você começar a criar agentes de IA do zero.

Venha conversar com a gente na <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidade do Discord do Azure AI</a> — há muitos estudantes e criadores de soluções de IA dispostos a responder às suas perguntas.

Antes de começarmos a criar, vamos garantir que realmente entendemos o que é um agente de IA *e* quando faz sentido usar um.

---

## Introdução

Esta lição aborda:

- O que são agentes de IA e quais são os diferentes tipos existentes
- Para quais tipos de tarefas os agentes de IA são mais adequados
- Os principais componentes que você usará ao projetar uma solução agêntica

## Objetivos de aprendizagem

Ao final desta lição, você deverá ser capaz de:

- Explicar o que é um agente de IA e como ele difere de uma solução de IA convencional
- Saber quando recorrer a um agente de IA (e quando não recorrer)
- Esboçar o projeto de uma solução agêntica básica para um problema do mundo real

---

## Definição de agentes de IA e tipos de agentes de IA

### O que são agentes de IA?

Veja uma forma simples de entender:

> **Agentes de IA são sistemas que permitem que grandes modelos de linguagem (LLMs) realmente *façam coisas* — dando a eles ferramentas e conhecimento para agir no mundo, em vez de apenas responder a prompts.**

Vamos explicar isso melhor:

- **Sistema** — Um agente de IA não é uma coisa só. É um conjunto de partes que trabalham em conjunto. Em sua essência, todo agente tem três componentes:
  - **Ambiente** — O espaço em que o agente trabalha. No caso de um agente de reservas de viagem, seria a própria plataforma de reservas.
  - **Sensores** — Como o agente lê o estado atual do ambiente. Nosso agente de viagens poderia verificar a disponibilidade de hotéis ou os preços de voos.
  - **Atuadores** — Como o agente realiza ações. O agente de viagens poderia reservar um quarto, enviar uma confirmação ou cancelar uma reserva.

![O que são agentes de IA?](../../../translated_images/pt-BR/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grandes modelos de linguagem** — Os agentes já existiam antes dos LLMs, mas são os LLMs que tornam os agentes modernos tão poderosos. Eles conseguem entender a linguagem natural, raciocinar sobre o contexto e transformar uma solicitação vaga do usuário em um plano de ação concreto.

- **Executar ações** — Sem um sistema de agentes, um LLM apenas gera texto. Dentro de um sistema de agentes, o LLM pode realmente *executar* etapas — pesquisar em um banco de dados, chamar uma API, enviar uma mensagem.

- **Acesso a ferramentas** — As ferramentas que o agente pode usar dependem do (1) ambiente em que está sendo executado e (2) do que o desenvolvedor decidiu disponibilizar para ele. Um agente de viagens talvez possa pesquisar voos, mas não editar registros de clientes — tudo depende do que você configurar.

- **Memória + conhecimento** — Os agentes podem ter memória de curto prazo (a conversa atual) e memória de longo prazo (um banco de dados de clientes, interações anteriores). O agente de viagens pode “lembrar” que você prefere assentos na janela.

---

### Os diferentes tipos de agentes de IA

Nem todos os agentes são criados da mesma forma. Veja uma descrição dos principais tipos, usando como exemplo um agente de reservas de viagem:

| **Tipo de agente** | **O que faz** | **Exemplo de agente de viagens** |
|---|---|---|
| **Agentes de reflexo simples** | Seguem regras codificadas — sem memória nem planejamento. | Recebe um e-mail de reclamação → encaminha para o atendimento ao cliente. Só isso. |
| **Agentes de reflexo baseados em modelo** | Mantêm um modelo interno do mundo e o atualizam conforme as coisas mudam. | Acompanham os preços históricos de voos e sinalizam rotas que ficaram subitamente caras. |
| **Agentes baseados em objetivos** | Têm um objetivo em mente e descobrem como alcançá-lo passo a passo. | Reservam uma viagem completa (voos, carro, hotel) partindo da sua localização atual para levar você ao destino. |
| **Agentes baseados em utilidade** | Não encontram apenas *uma* solução — encontram a *melhor* ao ponderar as compensações. | Equilibram custo e conveniência para encontrar a viagem com a melhor pontuação de acordo com suas preferências. |
| **Agentes de aprendizagem** | Melhoram com o tempo ao aprender com o feedback. | Ajustam as recomendações de reservas futuras com base nos resultados de pesquisas feitas após a viagem. |
| **Agentes hierárquicos** | Um agente de alto nível divide o trabalho em subtarefas e as delega a agentes de nível inferior. | Uma solicitação para “cancelar viagem” é dividida em: cancelar voo, cancelar hotel, cancelar aluguel de carro — cada tarefa fica a cargo de um subagente. |
| **Sistemas multiagentes (MAS)** | Vários agentes independentes trabalhando juntos (ou competindo). | Cooperativos: agentes separados cuidam de hotéis, voos e entretenimento. Competitivos: vários agentes disputam quartos de hotel para obter o melhor preço. |

As plataformas da Microsoft também classificam os agentes de acordo com quem executa a orquestração — a lógica que decide qual etapa acontece em seguida. Essas opções de plataforma são distintas dos tipos baseados em comportamento apresentados acima: seu assistente de viagens pode usar a orquestração da Microsoft ou seu próprio código. Compare as opções em [Tipos de agentes da Microsoft: uma visão geral na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando usar agentes de IA

Só porque você *pode* usar um agente de IA, não significa que sempre *deve*. Veja em quais situações os agentes realmente se destacam:

![Quando usar agentes de IA?](../../../translated_images/pt-BR/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas abertos** — Quando as etapas para resolver um problema não podem ser pré-programadas. Você precisa que o LLM descubra o caminho dinamicamente.
- **Processos com várias etapas** — Tarefas que exigem o uso de ferramentas ao longo de várias interações, e não apenas uma única consulta ou geração.
- **Melhoria ao longo do tempo** — Quando você quer que o sistema fique mais inteligente com base no feedback dos usuários ou em sinais do ambiente.

Vamos nos aprofundar em quando (e quando *não*) usar agentes de IA na lição **Criação de agentes de IA confiáveis** mais adiante no curso.

---

## Noções básicas de soluções agênticas

### Desenvolvimento de agentes

A primeira coisa a fazer ao criar um agente é definir *o que ele pode fazer* — suas ferramentas, ações e comportamentos.

Neste curso, usamos o **Microsoft Foundry Agent Service** como nossa plataforma principal. Ele oferece suporte a:

- Modelos de provedores como OpenAI, Mistral e Meta (Llama)
- Dados licenciados de provedores como Tripadvisor
- Definições padronizadas de ferramentas OpenAPI 3.0

### Padrões agênticos

Você se comunica com LLMs por meio de prompts. Com agentes, nem sempre é possível elaborar manualmente cada prompt — o agente precisa agir ao longo de muitas etapas. É aí que entram os **padrões agênticos** . São estratégias reutilizáveis para criar prompts e orquestrar LLMs de forma mais escalável e confiável.

Este curso é estruturado em torno dos padrões agênticos mais comuns e úteis.

### Frameworks agênticos

Frameworks agênticos oferecem aos desenvolvedores modelos, ferramentas e infraestrutura prontos para criar agentes. Eles facilitam:

- Conectar ferramentas e recursos
- Observar o que o agente está fazendo (e depurar quando algo dá errado)
- Colaborar entre vários agentes

Neste curso, nosso foco é o **Microsoft Agent Framework (MAF)** para criar agentes prontos para produção.

---

## Exemplos de código

Antes de executar o notebook do Python, conclua [a configuração do curso e as verificações de entrada](../00-course-setup/README.md#verify-your-setup). Uma conta pessoal da Microsoft com acesso ao projeto Foundry é suficiente.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Ficou com dúvidas?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas da comunidade às suas dúvidas sobre agentes de IA.


---

## Teste rápido deste agente (Opcional)

Depois de aprender a implantar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), você poderá adicionar uma verificação rápida de integridade após a implantação para o `TravelAgent` com o catálogo pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Veja [`tests/README.md`](../tests/README.md) como executá-lo.

---

## Lição anterior

[Configuração do curso](../00-course-setup/README.md)

## Próxima lição

[Explorando frameworks agênticos](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->