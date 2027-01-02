[![Conceção multiagente](../../../translated_images/pt-PT/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Padrões de conceção multiagente

Assim que começar a trabalhar num projeto que envolva vários agentes, terá de considerar o padrão de conceção multiagente. No entanto, pode não ser imediatamente claro quando deve passar a utilizar vários agentes nem quais são as vantagens.

## Introdução

O [caderno multiagente](./code_samples/08-python-agent-framework.ipynb) utiliza uma implementação do Foundry para todos os agentes. Conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup); não é necessária qualquer ligação ao Bing para este caderno.

Nesta lição, procuramos responder às seguintes perguntas:

- Em que cenários se aplica a utilização de vários agentes?
- Quais são as vantagens de utilizar vários agentes em vez de um único agente para realizar várias tarefas?
- Quais são os elementos fundamentais para implementar o padrão de conceção multiagente?
- Como podemos acompanhar a forma como os vários agentes interagem entre si?

## Objetivos de aprendizagem

No final desta lição, deverá ser capaz de:

- Identificar cenários em que se aplica a utilização de vários agentes
- Reconhecer as vantagens de utilizar vários agentes em vez de um único agente.
- Compreender os elementos fundamentais para implementar o padrão de conceção multiagente.

Qual é o panorama geral?

*Os sistemas multiagente são um padrão de conceção que permite a vários agentes trabalharem em conjunto para alcançar um objetivo comum*.

Este padrão é amplamente utilizado em vários domínios, incluindo a robótica, os sistemas autónomos e a computação distribuída.

## Cenários em que se aplica a utilização de vários agentes

Então, em que cenários é recomendável utilizar vários agentes? Existem muitos cenários em que a utilização de vários agentes é vantajosa, especialmente nos seguintes casos:

- **Grandes volumes de trabalho**: Os grandes volumes de trabalho podem ser divididos em tarefas mais pequenas e atribuídos a diferentes agentes, permitindo o processamento em paralelo e uma conclusão mais rápida. Um exemplo é uma tarefa de processamento de grandes volumes de dados.
- **Tarefas complexas**: Tal como os grandes volumes de trabalho, as tarefas complexas podem ser divididas em subtarefas mais pequenas e atribuídas a diferentes agentes, cada um especializado num aspeto específico da tarefa. Um bom exemplo são os veículos autónomos, nos quais diferentes agentes gerem a navegação, a deteção de obstáculos e a comunicação com outros veículos.
- **Conhecimentos especializados diversos**: Os diferentes agentes podem ter conhecimentos especializados diversos, o que lhes permite tratar diferentes aspetos de uma tarefa de forma mais eficaz do que um único agente. Um bom exemplo é o setor da saúde, onde os agentes podem gerir diagnósticos, planos de tratamento e a monitorização dos doentes.

## Vantagens da utilização de vários agentes em vez de um único agente

Um sistema com um único agente pode funcionar bem em tarefas simples, mas, para tarefas mais complexas, a utilização de vários agentes pode oferecer várias vantagens:

- **Especialização**: Cada agente pode ser especializado numa tarefa específica. A falta de especialização num único agente significa que terá um agente capaz de fazer tudo, mas que poderá ficar confuso sobre o que fazer perante uma tarefa complexa. Por exemplo, poderá acabar por realizar uma tarefa para a qual não é o mais indicado.
- **Escalabilidade**: É mais fácil aumentar a escala dos sistemas adicionando mais agentes do que sobrecarregando um único agente.
- **Tolerância a falhas**: Se um agente falhar, os outros podem continuar a funcionar, garantindo a fiabilidade do sistema.

Vejamos um exemplo: reservar uma viagem para um utilizador. Um sistema com um único agente teria de tratar de todos os aspetos do processo de reserva da viagem, desde encontrar voos até reservar hotéis e automóveis de aluguer. Para o conseguir, o agente teria de dispor de ferramentas para tratar de todas estas tarefas. Isto poderia dar origem a um sistema complexo e monolítico, difícil de manter e de escalar. Por outro lado, um sistema multiagente poderia ter diferentes agentes especializados em encontrar voos, reservar hotéis e automóveis de aluguer. Isso tornaria o sistema mais modular, mais fácil de manter e escalável.

Compare isto com uma agência de viagens familiar e uma agência de viagens gerida como uma franquia. Na agência familiar, um único agente trataria de todos os aspetos do processo de reserva da viagem, enquanto na franquia haveria diferentes agentes a tratar de diferentes aspetos do processo.

## Elementos fundamentais para implementar o padrão de conceção multiagente

Antes de poder implementar o padrão de conceção multiagente, tem de compreender os elementos fundamentais que o compõem.

Vamos tornar isto mais concreto, voltando ao exemplo de reservar uma viagem para um utilizador. Neste caso, os elementos fundamentais incluiriam:

- **Comunicação entre agentes**: Os agentes que procuram voos e reservam hotéis e automóveis de aluguer têm de comunicar e partilhar informações sobre as preferências e restrições do utilizador. Tem de decidir quais os protocolos e métodos a utilizar nesta comunicação. Concretamente, isto significa que o agente responsável por encontrar voos tem de comunicar com o agente responsável por reservar hotéis, para garantir que o hotel é reservado para as mesmas datas do voo. Isto significa que os agentes têm de partilhar informações sobre as datas da viagem do utilizador, pelo que tem de decidir *quais os agentes que partilham informações e como as partilham*.
- **Mecanismos de coordenação**: Os agentes têm de coordenar as suas ações para garantir que as preferências e restrições do utilizador são respeitadas. O utilizador pode preferir um hotel perto do aeroporto, enquanto uma restrição pode ser o facto de os automóveis de aluguer só estarem disponíveis no aeroporto. Isto significa que o agente responsável por reservar hotéis tem de coordenar-se com o agente responsável por reservar automóveis de aluguer, para garantir que as preferências e restrições do utilizador são respeitadas. Isto significa que tem de decidir *como os agentes coordenam as suas ações*.
- **Arquitetura dos agentes**: Os agentes têm de dispor de uma estrutura interna que lhes permita tomar decisões e aprender com as interações com o utilizador. Isto significa que o agente responsável por encontrar voos tem de ter uma estrutura interna que lhe permita decidir quais os voos a recomendar ao utilizador. Isto significa que tem de decidir *como os agentes tomam decisões e aprendem com as interações com o utilizador*. Por exemplo, o agente responsável por encontrar voos pode utilizar um modelo de aprendizagem automática para recomendar voos ao utilizador com base nas preferências anteriores deste.
- **Visibilidade das interações entre agentes**: Tem de conseguir acompanhar a forma como os vários agentes interagem entre si. Para isso, precisa de ferramentas e técnicas para monitorizar as atividades e interações dos agentes. Isto pode incluir ferramentas de registo e monitorização, ferramentas de visualização e métricas de desempenho.
- **Padrões multiagente**: Existem diferentes padrões para implementar sistemas multiagente, como arquiteturas centralizadas, descentralizadas e híbridas. Tem de decidir qual o padrão mais adequado ao seu caso de utilização.
- **Intervenção humana**: Na maioria dos casos, haverá intervenção humana e terá de instruir os agentes sobre quando devem pedir essa intervenção. Por exemplo, um utilizador pode pedir um hotel ou voo específico que os agentes não recomendaram, ou pedir uma confirmação antes de reservar um voo ou hotel.

## Visibilidade das interações entre agentes

É importante conseguir acompanhar a forma como os vários agentes interagem entre si. Esta visibilidade é essencial para depurar e otimizar o sistema, bem como para garantir a sua eficácia global. Para tal, precisa de ferramentas e técnicas para monitorizar as atividades e interações dos agentes. Isto pode incluir ferramentas de registo e monitorização, ferramentas de visualização e métricas de desempenho.

Por exemplo, no caso de reservar uma viagem para um utilizador, poderia ter um painel de controlo que mostrasse o estado de cada agente, as preferências e restrições do utilizador e as interações entre os agentes. Este painel poderia mostrar as datas da viagem do utilizador, os voos recomendados pelo agente de voos, os hotéis recomendados pelo agente de hotéis e os automóveis de aluguer recomendados pelo agente de aluguer de automóveis. Isto permitir-lhe-ia ver claramente como os agentes interagem entre si e se as preferências e restrições do utilizador estão a ser respeitadas.

Vejamos cada um destes aspetos com mais detalhe.

- **Ferramentas de registo e monitorização**: Deve registar cada ação realizada por um agente. Uma entrada de registo pode armazenar informações sobre o agente que realizou a ação, a ação realizada, a hora em que foi realizada e o respetivo resultado. Estas informações podem depois ser utilizadas para depurar, otimizar e muito mais.

- **Ferramentas de visualização**: As ferramentas de visualização podem ajudar a ver as interações entre os agentes de forma mais intuitiva. Por exemplo, poderia ter um gráfico que mostrasse o fluxo de informações entre os agentes. Isto poderia ajudar a identificar estrangulamentos, ineficiências e outros problemas no sistema.

- **Métricas de desempenho**: As métricas de desempenho podem ajudar a acompanhar a eficácia do sistema multiagente. Por exemplo, poderia monitorizar o tempo necessário para concluir uma tarefa, o número de tarefas concluídas por unidade de tempo e a precisão das recomendações feitas pelos agentes. Estas informações podem ajudar a identificar áreas a melhorar e a otimizar o sistema.

## Padrões multiagente

Vamos explorar alguns padrões concretos que podemos utilizar para criar aplicações multiagente. Eis alguns padrões interessantes a considerar:

### Chat de grupo

Este padrão é útil quando pretende criar uma aplicação de chat de grupo onde vários agentes podem comunicar entre si. Entre os casos de utilização típicos deste padrão contam-se a colaboração em equipa, o apoio ao cliente e as redes sociais.

Neste padrão, cada agente representa um utilizador no chat de grupo e as mensagens são trocadas entre agentes através de um protocolo de mensagens. Os agentes podem enviar mensagens para o chat de grupo, receber mensagens do chat de grupo e responder a mensagens de outros agentes.

Este padrão pode ser implementado através de uma arquitetura centralizada, em que todas as mensagens passam por um servidor central, ou de uma arquitetura descentralizada, em que as mensagens são trocadas diretamente.

![Chat de grupo](../../../translated_images/pt-PT/multi-agent-group-chat.ec10f4cde556babd.webp)

### Transferência de tarefas

Este padrão é útil quando pretende criar uma aplicação em que vários agentes podem transferir tarefas entre si.

Entre os casos de utilização típicos deste padrão contam-se o apoio ao cliente, a gestão de tarefas e a automatização de fluxos de trabalho.

Neste padrão, cada agente representa uma tarefa ou uma etapa de um fluxo de trabalho, e os agentes podem transferir tarefas para outros agentes com base em regras predefinidas.

![Transferência de tarefas](../../../translated_images/pt-PT/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtragem colaborativa

Este padrão é útil quando pretende criar uma aplicação em que vários agentes podem colaborar para fazer recomendações aos utilizadores.

A colaboração entre vários agentes é útil porque cada agente pode ter conhecimentos especializados diferentes e contribuir de formas diferentes para o processo de recomendação.

Vejamos um exemplo em que um utilizador pretende uma recomendação sobre as melhores ações para comprar no mercado bolsista.

- **Especialista do setor**:. Um agente poderia ser especialista num setor específico.
- **Análise técnica**: Outro agente poderia ser especialista em análise técnica.
- **Análise fundamental**: e outro agente poderia ser especialista em análise fundamental. Ao colaborarem, estes agentes podem apresentar ao utilizador uma recomendação mais abrangente.

![Recomendação](../../../translated_images/pt-PT/multi-agent-filtering.d959cb129dc9f608.webp)

## Cenário: processo de reembolso

Considere um cenário em que um cliente tenta obter o reembolso de um produto. Poderá haver vários agentes envolvidos neste processo, mas vamos dividi-los entre agentes específicos deste processo e agentes gerais, que podem ser utilizados noutros processos.

**Agentes específicos do processo de reembolso**:

Seguem-se alguns agentes que poderiam estar envolvidos no processo de reembolso:

- **Agente do cliente**: Este agente representa o cliente e é responsável por iniciar o processo de reembolso.
- **Agente do vendedor**: Este agente representa o vendedor e é responsável por processar o reembolso.
- **Agente de pagamentos**: Este agente representa o processo de pagamento e é responsável por reembolsar o pagamento do cliente.
- **Agente de resolução**: Este agente representa o processo de resolução e é responsável por resolver quaisquer problemas que surjam durante o processo de reembolso.
- **Agente de conformidade**: Este agente representa o processo de conformidade e é responsável por garantir que o processo de reembolso cumpre os regulamentos e as políticas.

**Agentes gerais**:

Estes agentes podem ser utilizados noutras áreas da sua empresa.

- **Agente de expedição**: Este agente representa o processo de expedição e é responsável por enviar o produto de volta ao vendedor. Este agente pode ser utilizado tanto no processo de reembolso como na expedição geral de um produto, por exemplo, após uma compra.
- **Agente de feedback**: Este agente representa o processo de recolha de feedback e é responsável por recolher as opiniões do cliente. O feedback pode ser recolhido em qualquer altura, não apenas durante o processo de reembolso.
- **Agente de escalamento**: Este agente representa o processo de escalamento e é responsável por encaminhar os problemas para um nível superior de apoio. Pode utilizar este tipo de agente em qualquer processo que exija o escalamento de um problema.
- **Agente de notificações**: Este agente representa o processo de notificação e é responsável por enviar notificações ao cliente nas várias etapas do processo de reembolso.
- **Agente de análise**: Este agente representa o processo de análise e é responsável por analisar os dados relacionados com o processo de reembolso.
- **Agente de auditoria**: Este agente representa o processo de auditoria e é responsável por auditar o processo de reembolso, para garantir que está a ser realizado corretamente.
- **Agente de relatórios**: Este agente representa o processo de criação de relatórios e é responsável por gerar relatórios sobre o processo de reembolso.
- **Agente de conhecimento**: Este agente representa o processo de gestão do conhecimento e é responsável por manter uma base de conhecimentos com informações relacionadas com o processo de reembolso. Este agente pode ter conhecimentos tanto sobre reembolsos como sobre outras áreas da sua empresa.
- **Agente de segurança**: Este agente representa o processo de segurança e é responsável por garantir a segurança do processo de reembolso.
- **Agente de qualidade**: Este agente representa o processo de qualidade e é responsável por garantir a qualidade do processo de reembolso.

Foram enumerados vários agentes, tanto para o processo específico de reembolso como agentes gerais que podem ser utilizados noutras áreas da sua empresa. Esperamos que isto lhe dê uma ideia de como decidir quais os agentes a utilizar no seu sistema multiagente.

## Tarefa

Crie um sistema multiagente para um processo de apoio ao cliente. Identifique os agentes envolvidos no processo, as respetivas funções e responsabilidades e a forma como interagem entre si. Considere tanto os agentes específicos do processo de apoio ao cliente como os agentes gerais que podem ser utilizados noutras áreas da sua empresa.

> Pense um pouco antes de ler a solução seguinte; poderá precisar de mais agentes do que pensa.

> DICA: Pense nas diferentes etapas do processo de apoio ao cliente e considere também os agentes necessários para qualquer sistema.

## Solução

[Solução](./solution/solution.md)

## Verificação dos conhecimentos

### Pergunta 1

Qual dos cenários é o mais adequado para um sistema multiagente?

- [ ] A1: Um bot de apoio responde a perguntas frequentes utilizando uma base de conhecimento e um pequeno conjunto de ferramentas.
- [ ] A2: Um processo de reembolso requer funções distintas para fraude, pagamentos e conformidade, cada uma com as suas próprias ferramentas, e os respetivos resultados têm de ser coordenados.
- [ ] A3: O mesmo pedido simples de classificação é recebido milhares de vezes por hora.

### Pergunta 2

Em que situações é normalmente preferível utilizar um único agente?

- [ ] A1: A tarefa pode ser realizada com um único conjunto de instruções e ferramentas, sem transferências para especialistas.
- [ ] A2: O agente tem acesso a mais do que uma ferramenta.
- [ ] A3: O fluxo de trabalho requer funções distintas, com permissões diferentes e registos de auditoria independentes.

[Soluções do questionário](./solution/solution-quiz.md)

## Resumo

Nesta lição, analisámos o padrão de conceção multiagente, incluindo os cenários em que os sistemas multiagente são adequados, as vantagens de utilizar vários agentes em vez de um único agente, os elementos fundamentais da implementação do padrão de conceção multiagente e como obter visibilidade sobre a interação entre os vários agentes.

### Tem mais perguntas sobre o padrão de conceção multiagente?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentação do Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Padrões de conceção agentiva</a>


## Lição anterior

[Conceção do planeamento](../07-planning-design/README.md)

## Lição seguinte

[Metacognição em agentes de IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->