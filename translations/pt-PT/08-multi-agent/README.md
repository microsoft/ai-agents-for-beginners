[![Conceção multiagente](../../../translated_images/pt-PT/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Padrões de conceção multiagente

Assim que começar a trabalhar num projeto que envolva vários agentes, terá de considerar o padrão de conceção multiagente. No entanto, pode não ser imediatamente claro quando mudar para vários agentes e quais são as vantagens.

## Introdução

O [bloco de notas multiagente](./code_samples/08-python-agent-framework.ipynb) utiliza uma implementação do Foundry para todos os agentes. Conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup); não é necessária uma ligação ao Bing para este bloco de notas.

Nesta lição, procuramos responder às seguintes perguntas:

- Em que cenários se aplica a utilização de vários agentes?
- Quais são as vantagens de utilizar vários agentes em vez de um único agente a realizar várias tarefas?
- Quais são os blocos de construção para implementar o padrão de conceção multiagente?
- Como podemos ver de que forma os vários agentes interagem entre si?

## Objetivos de aprendizagem

No final desta lição, deverá ser capaz de:

- Identificar cenários em que se aplica a utilização de vários agentes
- Reconhecer as vantagens de utilizar vários agentes em vez de um único agente.
- Compreender os blocos de construção para implementar o padrão de conceção multiagente.

Qual é o contexto mais amplo?

*Os sistemas multiagente são um padrão de conceção que permite que vários agentes trabalhem em conjunto para alcançar um objetivo comum*.

Este padrão é amplamente utilizado em vários domínios, incluindo a robótica, os sistemas autónomos e a computação distribuída.

## Cenários em que se aplica a utilização de vários agentes

Então, em que cenários é útil utilizar vários agentes? A resposta é que há muitos cenários em que a utilização de vários agentes é benéfica, especialmente nos seguintes casos:

- **Grandes volumes de trabalho**: Os grandes volumes de trabalho podem ser divididos em tarefas mais pequenas e atribuídos a diferentes agentes, permitindo o processamento paralelo e uma conclusão mais rápida. Um exemplo é o processamento de um grande volume de dados.
- **Tarefas complexas**: As tarefas complexas, tal como os grandes volumes de trabalho, podem ser divididas em subtarefas mais pequenas e atribuídas a diferentes agentes, cada um especializado num aspeto específico da tarefa. Um bom exemplo é o dos veículos autónomos, em que diferentes agentes gerem a navegação, a deteção de obstáculos e a comunicação com outros veículos.
- **Conhecimentos especializados diversos**: Diferentes agentes podem ter conhecimentos especializados diversos, o que lhes permite tratar os diferentes aspetos de uma tarefa de forma mais eficaz do que um único agente. Um bom exemplo neste caso é o setor da saúde, onde os agentes podem gerir diagnósticos, planos de tratamento e a monitorização de pacientes.

## Vantagens da utilização de vários agentes em vez de um único agente

Um sistema com um único agente pode funcionar bem para tarefas simples, mas, para tarefas mais complexas, a utilização de vários agentes pode proporcionar várias vantagens:

- **Especialização**: Cada agente pode ser especializado numa tarefa específica. A falta de especialização de um único agente significa que tem um agente capaz de fazer tudo, mas que poderá ficar confuso sobre o que fazer perante uma tarefa complexa. Por exemplo, pode acabar por realizar uma tarefa para a qual não é o mais indicado.
- **Escalabilidade**: É mais fácil dimensionar os sistemas adicionando mais agentes do que sobrecarregando um único agente.
- **Tolerância a falhas**: Se um agente falhar, os outros podem continuar a funcionar, garantindo a fiabilidade do sistema.

Vejamos um exemplo: reservar uma viagem para um utilizador. Um sistema com um único agente teria de tratar todos os aspetos do processo de reserva da viagem, desde encontrar voos até reservar hotéis e carros de aluguer. Para conseguir fazê-lo com um único agente, este teria de dispor de ferramentas para tratar todas estas tarefas. Isto poderia resultar num sistema complexo e monolítico, difícil de manter e dimensionar. Por outro lado, um sistema multiagente poderia ter diferentes agentes especializados em encontrar voos, reservar hotéis e carros de aluguer. Desta forma, o sistema seria mais modular, mais fácil de manter e escalável.

Compare esta situação com uma agência de viagens gerida como um pequeno negócio familiar em vez de uma agência de viagens gerida como uma franquia. O pequeno negócio familiar teria um único agente a tratar todos os aspetos do processo de reserva da viagem, enquanto a franquia teria diferentes agentes a tratar os diferentes aspetos do processo de reserva da viagem.

## Blocos de construção para implementar o padrão de conceção multiagente

Antes de poder implementar o padrão de conceção multiagente, tem de compreender os blocos de construção que o compõem.

Para tornar isto mais concreto, voltemos ao exemplo de reservar uma viagem para um utilizador. Neste caso, os blocos de construção incluiriam:

- **Comunicação entre agentes**: Os agentes que procuram voos, reservam hotéis e carros de aluguer têm de comunicar e partilhar informações sobre as preferências e restrições do utilizador. Tem de decidir quais os protocolos e métodos a utilizar para esta comunicação. Concretamente, isto significa que o agente que procura voos tem de comunicar com o agente que reserva hotéis para garantir que o hotel é reservado para as mesmas datas do voo. Isto significa que os agentes têm de partilhar informações sobre as datas da viagem do utilizador, pelo que tem de decidir *quais os agentes que partilham informações e como as partilham*.
- **Mecanismos de coordenação**: Os agentes têm de coordenar as suas ações para garantir que as preferências e restrições do utilizador são respeitadas. Uma preferência do utilizador pode ser querer um hotel perto do aeroporto, ao passo que uma restrição pode ser a disponibilidade de carros de aluguer apenas no aeroporto. Isto significa que o agente que reserva hotéis tem de coordenar-se com o agente que reserva carros de aluguer para garantir que as preferências e restrições do utilizador são respeitadas. Assim, tem de decidir *como é que os agentes coordenam as suas ações*.
- **Arquitetura dos agentes**: Os agentes têm de possuir uma estrutura interna que lhes permita tomar decisões e aprender com as interações com o utilizador. Isto significa que o agente que procura voos tem de possuir uma estrutura interna que lhe permita decidir quais os voos a recomendar ao utilizador. Assim, tem de decidir *como é que os agentes tomam decisões e aprendem com as interações com o utilizador*. Um exemplo de como um agente pode aprender e melhorar é o agente que procura voos utilizar um modelo de aprendizagem automática para recomendar voos ao utilizador com base nas suas preferências anteriores.
- **Visibilidade das interações multiagente**: Tem de conseguir ver de que forma os vários agentes interagem entre si. Isto significa que precisa de ferramentas e técnicas para acompanhar as atividades e interações dos agentes. Estas podem incluir ferramentas de registo e monitorização, ferramentas de visualização e métricas de desempenho.
- **Padrões multiagente**: Existem diferentes padrões para implementar sistemas multiagente, como arquiteturas centralizadas, descentralizadas e híbridas. Tem de decidir qual o padrão que melhor se adequa ao seu caso de utilização.
- **Intervenção humana**: Na maioria dos casos, haverá uma pessoa no circuito e terá de indicar aos agentes quando devem solicitar a intervenção humana. Isto pode acontecer quando um utilizador pede um hotel ou voo específico que os agentes não recomendaram, ou quando pede uma confirmação antes de reservar um voo ou hotel.

## Visibilidade das interações multiagente

É importante conseguir ver de que forma os vários agentes interagem entre si. Esta visibilidade é essencial para depurar, otimizar e garantir a eficácia global do sistema. Para tal, precisa de ferramentas e técnicas que permitam acompanhar as atividades e interações dos agentes. Estas podem incluir ferramentas de registo e monitorização, ferramentas de visualização e métricas de desempenho.

Por exemplo, no caso de reservar uma viagem para um utilizador, poderia ter um painel que mostrasse o estado de cada agente, as preferências e restrições do utilizador e as interações entre os agentes. Este painel poderia mostrar as datas da viagem do utilizador, os voos recomendados pelo agente de voos, os hotéis recomendados pelo agente de hotéis e os carros de aluguer recomendados pelo agente de carros de aluguer. Isto dar-lhe-ia uma visão clara da forma como os agentes interagem entre si e de se as preferências e restrições do utilizador estão a ser respeitadas.

Vejamos cada um destes aspetos com mais pormenor.

- **Ferramentas de registo e monitorização**: É conveniente manter um registo de cada ação realizada por um agente. Uma entrada de registo poderia armazenar informações sobre o agente que realizou a ação, a ação realizada, o momento em que foi realizada e o respetivo resultado. Estas informações podem depois ser utilizadas para depuração, otimização e muito mais.

- **Ferramentas de visualização**: As ferramentas de visualização podem ajudar a ver as interações entre agentes de uma forma mais intuitiva. Por exemplo, poderia ter um gráfico que mostrasse o fluxo de informações entre agentes. Isto poderia ajudar a identificar estrangulamentos, ineficiências e outros problemas no sistema.

- **Métricas de desempenho**: As métricas de desempenho podem ajudar a acompanhar a eficácia do sistema multiagente. Por exemplo, poderia acompanhar o tempo necessário para concluir uma tarefa, o número de tarefas concluídas por unidade de tempo e a precisão das recomendações feitas pelos agentes. Estas informações podem ajudar a identificar áreas a melhorar e a otimizar o sistema.

## Padrões multiagente

Vejamos alguns padrões concretos que podemos utilizar para criar aplicações multiagente. Eis alguns padrões interessantes a considerar:

### Conversa de grupo

Este padrão é útil quando pretende criar uma aplicação de conversa de grupo em que vários agentes podem comunicar entre si. Os casos de utilização típicos deste padrão incluem a colaboração em equipa, o apoio ao cliente e as redes sociais.

Neste padrão, cada agente representa um utilizador na conversa de grupo e as mensagens são trocadas entre agentes através de um protocolo de mensagens. Os agentes podem enviar mensagens para a conversa de grupo, receber mensagens da conversa de grupo e responder às mensagens de outros agentes.

Este padrão pode ser implementado através de uma arquitetura centralizada, em que todas as mensagens são encaminhadas através de um servidor central, ou de uma arquitetura descentralizada, em que as mensagens são trocadas diretamente.

![Conversa de grupo](../../../translated_images/pt-PT/multi-agent-group-chat.ec10f4cde556babd.webp)

### Transferência

Este padrão é útil quando pretende criar uma aplicação em que vários agentes podem transferir tarefas entre si.

Os casos de utilização típicos deste padrão incluem o apoio ao cliente, a gestão de tarefas e a automatização de fluxos de trabalho.

Neste padrão, cada agente representa uma tarefa ou uma etapa de um fluxo de trabalho, e os agentes podem transferir tarefas para outros agentes com base em regras predefinidas.

![Transferência](../../../translated_images/pt-PT/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtragem colaborativa

Este padrão é útil quando pretende criar uma aplicação em que vários agentes podem colaborar para fazer recomendações aos utilizadores.

A razão para querer vários agentes a colaborar é que cada agente pode ter conhecimentos especializados diferentes e contribuir de formas diferentes para o processo de recomendação.

Vejamos um exemplo em que um utilizador pretende uma recomendação sobre as melhores ações para comprar na bolsa.

- **Especialista do setor**:. Um agente poderia ser especialista num setor específico.
- **Análise técnica**: Outro agente poderia ser especialista em análise técnica.
- **Análise fundamental**: e outro agente poderia ser especialista em análise fundamental. Ao colaborarem, estes agentes podem apresentar uma recomendação mais abrangente ao utilizador.

![Recomendação](../../../translated_images/pt-PT/multi-agent-filtering.d959cb129dc9f608.webp)

## Cenário: Processo de reembolso

Considere um cenário em que um cliente está a tentar obter o reembolso de um produto. Este processo pode envolver vários agentes, mas vamos dividi-los entre agentes específicos deste processo e agentes gerais que podem ser utilizados noutros processos.

**Agentes específicos do processo de reembolso**:

Seguem-se alguns agentes que poderiam estar envolvidos no processo de reembolso:

- **Agente do cliente**: Este agente representa o cliente e é responsável por iniciar o processo de reembolso.
- **Agente do vendedor**: Este agente representa o vendedor e é responsável por processar o reembolso.
- **Agente de pagamento**: Este agente representa o processo de pagamento e é responsável por reembolsar o pagamento do cliente.
- **Agente de resolução**: Este agente representa o processo de resolução e é responsável por resolver quaisquer problemas que surjam durante o processo de reembolso.
- **Agente de conformidade**: Este agente representa o processo de conformidade e é responsável por garantir que o processo de reembolso cumpre os regulamentos e as políticas.

**Agentes gerais**:

Estes agentes podem ser utilizados noutras áreas da sua empresa.

- **Agente de expedição**: Este agente representa o processo de expedição e é responsável por enviar o produto de volta ao vendedor. Este agente pode ser utilizado tanto no processo de reembolso como na expedição geral de um produto, por exemplo, após uma compra.
- **Agente de feedback**: Este agente representa o processo de feedback e é responsável por recolher feedback do cliente. O feedback pode ser recolhido em qualquer momento, não apenas durante o processo de reembolso.
- **Agente de escalamento**: Este agente representa o processo de escalamento e é responsável por encaminhar os problemas para um nível de apoio superior. Pode utilizar este tipo de agente em qualquer processo em que seja necessário escalar um problema.
- **Agente de notificações**: Este agente representa o processo de notificações e é responsável por enviar notificações ao cliente nas várias fases do processo de reembolso.
- **Agente de análise**: Este agente representa o processo de análise e é responsável por analisar os dados relacionados com o processo de reembolso.
- **Agente de auditoria**: Este agente representa o processo de auditoria e é responsável por auditar o processo de reembolso para garantir que está a ser realizado corretamente.
- **Agente de relatórios**: Este agente representa o processo de elaboração de relatórios e é responsável por gerar relatórios sobre o processo de reembolso.
- **Agente de conhecimento**: Este agente representa o processo de gestão do conhecimento e é responsável por manter uma base de conhecimentos com informações relacionadas com o processo de reembolso. Este agente pode ter conhecimentos sobre reembolsos e outras áreas da sua empresa.
- **Agente de segurança**: Este agente representa o processo de segurança e é responsável por garantir a segurança do processo de reembolso.
- **Agente de qualidade**: Este agente representa o processo de qualidade e é responsável por garantir a qualidade do processo de reembolso.

Foram enumerados vários agentes, tanto para o processo específico de reembolso como para as funções gerais que podem ser utilizadas noutras áreas da sua empresa. Esperamos que isto lhe dê uma ideia de como decidir quais os agentes a utilizar no seu sistema multiagente.

## Tarefa

Conceba um sistema multiagente para um processo de apoio ao cliente. Identifique os agentes envolvidos no processo, as suas funções e responsabilidades, e a forma como interagem entre si. Considere tanto os agentes específicos do processo de apoio ao cliente como os agentes gerais que podem ser utilizados noutras áreas da sua empresa.

> Pense um pouco antes de ler a solução seguinte; poderá precisar de mais agentes do que pensa.

> DICA: Pense nas diferentes etapas do processo de apoio ao cliente e considere também os agentes necessários para qualquer sistema.

## Solução

[Solução](./solution/solution.md)

## Verificação de conhecimentos

### Pergunta 1

Que cenário se adequa melhor a um sistema multiagente?

- [ ] A1: Um bot de apoio responde a perguntas frequentes utilizando uma base de conhecimentos e um pequeno conjunto de ferramentas.
- [ ] A2: Um fluxo de trabalho de reembolsos requer funções distintas para fraude, pagamentos e conformidade, cada uma com as suas próprias ferramentas, e os respetivos resultados têm de ser coordenados.
- [ ] A3: O mesmo pedido simples de classificação chega milhares de vezes por hora.

### Pergunta 2

Quando é que um agente único costuma ser a melhor opção?

- [ ] A1: A tarefa pode ser realizada com um único conjunto de instruções e ferramentas, sem transferências para especialistas.
- [ ] A2: O agente tem acesso a mais do que uma ferramenta.
- [ ] A3: O fluxo de trabalho requer funções distintas com permissões diferentes e registos de auditoria independentes.

[Questionário de soluções](./solution/solution-quiz.md)

## Resumo

Nesta lição, analisámos o padrão de conceção multiagente, incluindo os cenários em que os sistemas multiagente são aplicáveis, as vantagens de utilizar sistemas multiagente em vez de um agente único, os elementos fundamentais da implementação do padrão de conceção multiagente e como obter visibilidade sobre a forma como os vários agentes interagem entre si.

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