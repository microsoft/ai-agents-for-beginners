[![Introdução aos agentes de IA](../../../translated_images/pt-BR/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_

# Introdução a agentes de IA e casos de uso de agentes

Boas-vindas ao curso **Agentes de IA para iniciantes**! Este curso oferece os conhecimentos fundamentais — e código funcional — para começar a criar agentes de IA do zero.

Venha dar um oi na <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidade do Discord do Azure AI</a> — ela está cheia de estudantes e desenvolvedores de IA que terão prazer em responder às suas perguntas.

Antes de começar a criar, vamos garantir que entendemos o que é um *agente de IA* e quando faz sentido usar um.

---

## Introdução

Esta aula aborda:

- O que são agentes de IA e os diferentes tipos existentes
- Para quais tipos de tarefas os agentes de IA são mais indicados
- Os componentes básicos que você usará ao projetar uma solução agêntica

## Objetivos de aprendizagem

Ao final desta aula, você deverá ser capaz de:

- Explicar o que é um agente de IA e como ele se diferencia de uma solução de IA comum
- Saber quando recorrer a um agente de IA (e quando não recorrer)
- Esboçar o projeto de uma solução agêntica básica para um problema do mundo real

---

## Definição de agentes de IA e tipos de agentes de IA

### O que são agentes de IA?

Uma maneira simples de pensar sobre isso:

> **Agentes de IA são sistemas que permitem que Grandes Modelos de Linguagem (LLMs) realmente *façam coisas* — fornecendo ferramentas e conhecimento para que atuem no mundo, em vez de apenas responder a prompts.**

Vamos detalhar um pouco:

- **Sistema** — Um agente de IA não é apenas uma coisa. É um conjunto de partes que trabalham juntas. Em sua essência, todo agente tem três componentes:
  - **Ambiente** — O espaço em que o agente trabalha. Para um agente de reservas de viagens, seria a própria plataforma de reservas.
  - **Sensores** — Como o agente lê o estado atual do ambiente. Nosso agente de viagens pode verificar a disponibilidade de hotéis ou os preços de voos.
  - **Atuadores** — Como o agente executa ações. O agente de viagens pode reservar um quarto, enviar uma confirmação ou cancelar uma reserva.

![O que são agentes de IA?](../../../translated_images/pt-BR/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grandes Modelos de Linguagem** — Os agentes já existiam antes dos LLMs, mas são os LLMs que tornam os agentes modernos tão poderosos. Eles conseguem entender a linguagem natural, raciocinar sobre o contexto e transformar uma solicitação vaga do usuário em um plano de ação concreto.

- **Executar ações** — Sem um sistema de agentes, um LLM apenas gera texto. Em um sistema de agentes, o LLM pode realmente *executar* etapas — pesquisar em um banco de dados, chamar uma API, enviar uma mensagem.

- **Acesso a ferramentas** — As ferramentas que o agente pode usar dependem de (1) o ambiente em que está sendo executado e (2) o que o desenvolvedor escolheu disponibilizar. Um agente de viagens pode pesquisar voos, mas não editar registros de clientes — tudo depende do que você conectar.

- **Memória + conhecimento** — Os agentes podem ter memória de curto prazo (a conversa atual) e memória de longo prazo (um banco de dados de clientes, interações anteriores). O agente de viagens pode "lembrar" que você prefere assentos na janela.

---

### Os diferentes tipos de agentes de IA

Nem todos os agentes são criados da mesma forma. Veja uma descrição dos principais tipos, usando um agente de reservas de viagens como exemplo:

| **Tipo de agente** | **O que faz** | **Exemplo de agente de viagens** |
|---|---|---|
| **Agentes de reflexo simples** | Seguem regras codificadas — sem memória, sem planejamento. | Recebem um e-mail de reclamação → encaminham para o atendimento ao cliente. Só isso. |
| **Agentes de reflexo baseados em modelo** | Mantêm um modelo interno do mundo e o atualizam conforme as coisas mudam. | Acompanham os preços históricos de voos e sinalizam rotas que ficaram caras de repente. |
| **Agentes baseados em objetivos** | Têm um objetivo em mente e descobrem como alcançá-lo passo a passo. | Reservam uma viagem completa (voos, carro, hotel) partindo da sua localização atual para levar você ao destino. |
| **Agentes baseados em utilidade** | Não encontram apenas *uma* solução — encontram a *melhor*, ponderando as vantagens e desvantagens. | Equilibram custo e conveniência para encontrar a viagem com a melhor pontuação de acordo com suas preferências. |
| **Agentes de aprendizagem** | Melhoram com o tempo ao aprender com o feedback. | Ajustam futuras recomendações de reservas com base nos resultados de pesquisas pós-viagem. |
| **Agentes hierárquicos** | Um agente de alto nível divide o trabalho em subtarefas e as delega a agentes de nível inferior. | Uma solicitação para "cancelar viagem" é dividida em: cancelar voo, cancelar hotel, cancelar aluguel de carro — cada etapa fica a cargo de um subagente. |
| **Sistemas multiagentes (MAS)** | Vários agentes independentes trabalham juntos (ou competem). | Cooperativo: agentes separados cuidam de hotéis, voos e entretenimento. Competitivo: vários agentes competem para preencher quartos de hotel pelo melhor preço. |

As plataformas da Microsoft também classificam os agentes de acordo com quem executa a orquestração — a lógica que decide qual etapa acontece em seguida. Essas opções de plataforma são distintas dos tipos baseados em comportamento acima: seu assistente de viagens pode usar a orquestração da Microsoft ou seu próprio código. Compare as opções em [Tipos de agentes da Microsoft em resumo na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando usar agentes de IA

Só porque você *pode* usar um agente de IA, não significa que sempre *deve*. Veja as situações em que os agentes realmente se destacam:

![Quando usar agentes de IA?](../../../translated_images/pt-BR/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas em aberto** — Quando não é possível pré-programar as etapas para resolver um problema. Você precisa que o LLM descubra o caminho dinamicamente.
- **Processos com várias etapas** — Tarefas que exigem o uso de ferramentas ao longo de várias interações, não apenas uma única consulta ou geração.
- **Melhoria ao longo do tempo** — Quando você quer que o sistema fique mais inteligente com base no feedback dos usuários ou em sinais do ambiente.

Vamos nos aprofundar em quando (e quando *não*) usar agentes de IA na aula **Criando agentes de IA confiáveis**, mais adiante no curso.

---

## Noções básicas sobre soluções agênticas

### Desenvolvimento de agentes

A primeira coisa a fazer ao criar um agente é definir *o que ele pode fazer* — suas ferramentas, ações e comportamentos.

Neste curso, usamos o **Microsoft Foundry Agent Service** como nossa plataforma principal. Ele oferece suporte a:

- Modelos de provedores como OpenAI, Mistral e Meta (Llama)
- Dados licenciados de provedores como Tripadvisor
- Definições padronizadas de ferramentas do OpenAPI 3.0

### Padrões agênticos

Você se comunica com LLMs por meio de prompts. Com agentes, nem sempre é possível criar manualmente cada prompt — o agente precisa agir ao longo de várias etapas. É aí que entram os **padrões agênticos**. Eles são estratégias reutilizáveis para criar prompts e orquestrar LLMs de uma forma mais escalável e confiável.

Este curso está estruturado em torno dos padrões agênticos mais comuns e úteis.

### Frameworks agênticos

Os frameworks agênticos oferecem aos desenvolvedores modelos, ferramentas e infraestrutura prontos para criar agentes. Eles facilitam:

- Conectar ferramentas e funcionalidades
- Observar o que o agente está fazendo (e depurar quando algo dá errado)
- Colaborar entre vários agentes

Neste curso, vamos nos concentrar no **Microsoft Agent Framework (MAF)** para criar agentes prontos para produção.

---

## Exemplos de código

Antes de executar o notebook do Python, conclua as [etapas de configuração do curso e verificações de entrada](../00-course-setup/README.md#verify-your-setup). Uma conta pessoal da Microsoft com acesso ao projeto do Foundry é suficiente.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Tem dúvidas?

Entre no [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para se conectar com outros estudantes, participar de horários de atendimento e obter respostas da comunidade para suas dúvidas sobre agentes de IA.


---

## Teste rápido deste agente (opcional)

Depois de aprender a implantar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), você pode adicionar uma verificação rápida de integridade após a implantação para o `TravelAgent` desta aula usando o catálogo pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como executá-lo.

---

## Aula anterior

[Configuração do curso](../00-course-setup/README.md)

## Próxima aula

[Explorando frameworks agênticos](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->