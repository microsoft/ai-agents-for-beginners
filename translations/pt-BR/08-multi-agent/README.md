[![Design multiagente](../../../translated_images/pt-BR/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Padrões de design multiagente

Assim que você começar a trabalhar em um projeto que envolva vários agentes, será necessário considerar o padrão de design multiagente. No entanto, talvez não fique imediatamente claro quando passar a usar vários agentes nem quais são as vantagens.

## Introdução

O [notebook multiagente](./code_samples/08-python-agent-framework.ipynb) usa uma implantação do Foundry para todos os agentes. Conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup); não é necessária uma conexão com o Bing para este notebook.

Nesta lição, vamos responder às seguintes perguntas:

- Em quais cenários o uso de vários agentes é adequado?
- Quais são as vantagens de usar vários agentes em vez de um único agente realizando várias tarefas?
- Quais são os componentes básicos para implementar o padrão de design multiagente?
- Como podemos acompanhar as interações entre os vários agentes?

## Objetivos de aprendizagem

Após esta lição, você deverá ser capaz de:

- Identificar cenários em que o uso de vários agentes é adequado
- Reconhecer as vantagens de usar vários agentes em vez de um único agente.
- Compreender os componentes básicos para implementar o padrão de design multiagente.

Qual é o panorama geral?

*Os sistemas multiagentes são um padrão de design que permite que vários agentes trabalhem juntos para alcançar um objetivo comum*.

Esse padrão é amplamente utilizado em diversas áreas, incluindo robótica, sistemas autônomos e computação distribuída.

## Cenários adequados para o uso de vários agentes

Então, em quais cenários é vantajoso usar vários agentes? Há muitos cenários em que o uso de vários agentes é benéfico, especialmente nos seguintes casos:

- **Grandes volumes de trabalho**: Grandes volumes de trabalho podem ser divididos em tarefas menores e atribuídos a diferentes agentes, permitindo o processamento paralelo e uma conclusão mais rápida. Um exemplo disso é uma tarefa de processamento de grandes volumes de dados.
- **Tarefas complexas**: Assim como grandes volumes de trabalho, tarefas complexas podem ser divididas em subtarefas menores e atribuídas a diferentes agentes, cada um especializado em um aspecto específico da tarefa. Um bom exemplo disso são os veículos autônomos, nos quais diferentes agentes gerenciam a navegação, a detecção de obstáculos e a comunicação com outros veículos.
- **Conhecimentos especializados diversos**: Diferentes agentes podem ter conhecimentos especializados diversos, o que lhes permite lidar com diferentes aspectos de uma tarefa com mais eficácia do que um único agente. Um bom exemplo é a área da saúde, na qual os agentes podem gerenciar diagnósticos, planos de tratamento e monitoramento de pacientes.

## Vantagens de usar vários agentes em vez de um único agente

Um sistema com um único agente pode funcionar bem para tarefas simples, mas, para tarefas mais complexas, o uso de vários agentes pode oferecer diversas vantagens:

- **Especialização**: Cada agente pode ser especializado em uma tarefa específica. A falta de especialização em um único agente significa que você terá um agente capaz de fazer tudo, mas que poderá ficar confuso sobre o que fazer diante de uma tarefa complexa. Por exemplo, ele pode acabar executando uma tarefa para a qual não é o mais adequado.
- **Escalabilidade**: É mais fácil escalar sistemas adicionando mais agentes do que sobrecarregando um único agente.
- **Tolerância a falhas**: Se um agente falhar, os outros poderão continuar funcionando, garantindo a confiabilidade do sistema.

Vamos considerar um exemplo: reservar uma viagem para um usuário. Um sistema com um único agente teria de lidar com todos os aspectos do processo de reserva da viagem, desde encontrar voos até reservar hotéis e carros de aluguel. Para fazer isso com um único agente, ele precisaria ter ferramentas para lidar com todas essas tarefas. Isso poderia resultar em um sistema complexo e monolítico, difícil de manter e escalar. Por outro lado, um sistema multiagente poderia ter agentes diferentes especializados em encontrar voos, reservar hotéis e alugar carros. Isso tornaria o sistema mais modular, fácil de manter e escalável.

Compare isso a uma agência de viagens administrada como uma pequena empresa familiar e a uma agência de viagens que funciona como uma franquia. Na pequena empresa familiar, um único agente cuidaria de todos os aspectos do processo de reserva da viagem, enquanto, na franquia, diferentes agentes cuidariam de diferentes aspectos desse processo.

## Componentes básicos para implementar o padrão de design multiagente

Antes de implementar o padrão de design multiagente, é necessário entender os componentes básicos que o compõem.

Vamos tornar isso mais concreto, voltando ao exemplo de reservar uma viagem para um usuário. Nesse caso, os componentes básicos incluiriam:

- **Comunicação entre agentes**: Os agentes responsáveis por encontrar voos, reservar hotéis e alugar carros precisam se comunicar e compartilhar informações sobre as preferências e restrições do usuário. É necessário decidir quais serão os protocolos e métodos dessa comunicação. Em termos concretos, isso significa que o agente responsável por encontrar voos precisa se comunicar com o agente responsável por reservar hotéis para garantir que o hotel seja reservado para as mesmas datas do voo. Isso significa que os agentes precisam compartilhar informações sobre as datas da viagem do usuário; portanto, é necessário decidir *quais agentes compartilharão informações e como elas serão compartilhadas*.
- **Mecanismos de coordenação**: Os agentes precisam coordenar suas ações para garantir que as preferências e restrições do usuário sejam atendidas. Uma preferência do usuário pode ser querer um hotel perto do aeroporto, enquanto uma restrição pode ser que os carros de aluguel só estejam disponíveis no aeroporto. Isso significa que o agente responsável por reservar hotéis precisa coordenar-se com o agente responsável por alugar carros para garantir que as preferências e restrições do usuário sejam atendidas. Isso significa que é necessário decidir *como os agentes coordenarão suas ações*.
- **Arquitetura dos agentes**: Os agentes precisam ter uma estrutura interna que lhes permita tomar decisões e aprender com as interações com o usuário. Isso significa que o agente responsável por encontrar voos precisa ter uma estrutura interna que lhe permita decidir quais voos recomendar ao usuário. Isso significa que é necessário decidir *como os agentes tomarão decisões e aprenderão com as interações com o usuário*. Um exemplo de como um agente pode aprender e melhorar é o agente responsável por encontrar voos usar um modelo de aprendizado de máquina para recomendar voos ao usuário com base em suas preferências anteriores.
- **Visibilidade das interações entre agentes**: É necessário ter visibilidade das interações entre os vários agentes. Isso significa que você precisa de ferramentas e técnicas para acompanhar as atividades e interações dos agentes. Isso pode ser feito com ferramentas de registro e monitoramento, ferramentas de visualização e métricas de desempenho.
- **Padrões multiagentes**: Há diferentes padrões para implementar sistemas multiagentes, como arquiteturas centralizadas, descentralizadas e híbridas. É necessário decidir qual padrão atende melhor ao seu caso de uso.
- **Participação humana no processo**: Na maioria dos casos, haverá uma pessoa participando do processo, e será necessário instruir os agentes sobre quando solicitar a intervenção humana. Isso pode ocorrer quando um usuário pedir um hotel ou voo específico que não tenha sido recomendado pelos agentes ou solicitar uma confirmação antes da reserva de um voo ou hotel.

## Visibilidade das interações entre agentes

É importante ter visibilidade das interações entre os vários agentes. Essa visibilidade é essencial para depurar e otimizar o sistema, além de garantir sua eficácia geral. Para isso, você precisa de ferramentas e técnicas para acompanhar as atividades e interações dos agentes. Isso pode ser feito com ferramentas de registro e monitoramento, ferramentas de visualização e métricas de desempenho.

Por exemplo, no caso da reserva de uma viagem para um usuário, você poderia ter um painel que mostrasse o status de cada agente, as preferências e restrições do usuário e as interações entre os agentes. Esse painel poderia mostrar as datas da viagem do usuário, os voos recomendados pelo agente de voos, os hotéis recomendados pelo agente de hotéis e os carros de aluguel recomendados pelo agente de aluguel de carros. Isso proporcionaria uma visão clara das interações entre os agentes e de como as preferências e restrições do usuário estão sendo atendidas.

Vamos analisar cada um desses aspectos com mais detalhes.

- **Ferramentas de registro e monitoramento**: É recomendável registrar cada ação realizada por um agente. Uma entrada de registro pode armazenar informações sobre o agente que realizou a ação, a ação executada, o horário em que foi realizada e o resultado. Essas informações podem ser usadas para depuração, otimização e muito mais.

- **Ferramentas de visualização**: As ferramentas de visualização podem ajudar você a observar as interações entre os agentes de forma mais intuitiva. Por exemplo, você poderia ter um gráfico que mostrasse o fluxo de informações entre os agentes. Isso poderia ajudar a identificar gargalos, ineficiências e outros problemas no sistema.

- **Métricas de desempenho**: As métricas de desempenho podem ajudar você a acompanhar a eficácia do sistema multiagente. Por exemplo, poderia ser monitorado o tempo necessário para concluir uma tarefa, o número de tarefas concluídas por unidade de tempo e a precisão das recomendações feitas pelos agentes. Essas informações podem ajudar a identificar áreas que precisam de melhorias e otimizar o sistema.

## Padrões multiagentes

Vamos conhecer alguns padrões concretos que podemos usar para criar aplicativos multiagentes. Confira alguns padrões interessantes que vale a pena considerar:

### Bate-papo em grupo

Esse padrão é útil quando você quer criar um aplicativo de bate-papo em grupo no qual vários agentes possam se comunicar entre si. Os casos de uso típicos desse padrão incluem colaboração em equipe, suporte ao cliente e redes sociais.

Nesse padrão, cada agente representa um usuário do bate-papo em grupo, e as mensagens são trocadas entre os agentes usando um protocolo de mensagens. Os agentes podem enviar mensagens para o bate-papo em grupo, receber mensagens dele e responder às mensagens de outros agentes.

Esse padrão pode ser implementado usando uma arquitetura centralizada, na qual todas as mensagens passam por um servidor central, ou uma arquitetura descentralizada, na qual as mensagens são trocadas diretamente.

![Bate-papo em grupo](../../../translated_images/pt-BR/multi-agent-group-chat.ec10f4cde556babd.webp)

### Transferência

Esse padrão é útil quando você quer criar um aplicativo em que vários agentes possam transferir tarefas uns para os outros.

Os casos de uso típicos desse padrão incluem suporte ao cliente, gerenciamento de tarefas e automação de fluxos de trabalho.

Nesse padrão, cada agente representa uma tarefa ou etapa de um fluxo de trabalho, e os agentes podem transferir tarefas para outros agentes com base em regras predefinidas.

![Transferência](../../../translated_images/pt-BR/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtragem colaborativa

Esse padrão é útil quando você quer criar um aplicativo em que vários agentes possam colaborar para fazer recomendações aos usuários.

O motivo para usar vários agentes em colaboração é que cada um pode ter conhecimentos especializados diferentes e contribuir de maneiras distintas para o processo de recomendação.

Vamos considerar um exemplo em que um usuário quer uma recomendação sobre a melhor ação para comprar no mercado de ações.

- **Especialista do setor**:. Um dos agentes poderia ser especialista em um setor específico.
- **Análise técnica**: Outro agente poderia ser especialista em análise técnica.
- **Análise fundamentalista**: e outro agente poderia ser especialista em análise fundamentalista. Ao colaborar, esses agentes podem oferecer ao usuário uma recomendação mais abrangente.

![Recomendação](../../../translated_images/pt-BR/multi-agent-filtering.d959cb129dc9f608.webp)

## Cenário: processo de reembolso

Considere um cenário em que um cliente está tentando obter o reembolso de um produto. Vários agentes podem participar desse processo, mas vamos dividi-los entre agentes específicos para esse processo e agentes gerais que podem ser usados em outros processos.

**Agentes específicos para o processo de reembolso**:

Veja a seguir alguns agentes que poderiam participar do processo de reembolso:

- **Agente do cliente**: Esse agente representa o cliente e é responsável por iniciar o processo de reembolso.
- **Agente do vendedor**: Esse agente representa o vendedor e é responsável por processar o reembolso.
- **Agente de pagamento**: Esse agente representa o processo de pagamento e é responsável por reembolsar o pagamento do cliente.
- **Agente de resolução**: Esse agente representa o processo de resolução e é responsável por resolver quaisquer problemas que surjam durante o processo de reembolso.
- **Agente de conformidade**: Esse agente representa o processo de conformidade e é responsável por garantir que o processo de reembolso esteja em conformidade com as regulamentações e políticas.

**Agentes gerais**:

Esses agentes podem ser usados por outras áreas da sua empresa.

- **Agente de envio**: Esse agente representa o processo de envio e é responsável por enviar o produto de volta ao vendedor. Ele pode ser usado tanto no processo de reembolso quanto no envio geral de um produto, por exemplo, após uma compra.
- **Agente de feedback**: Esse agente representa o processo de feedback e é responsável por coletar comentários do cliente. O feedback pode ser coletado a qualquer momento, não apenas durante o processo de reembolso.
- **Agente de escalonamento**: Esse agente representa o processo de escalonamento e é responsável por encaminhar problemas para um nível de suporte superior. Você pode usar esse tipo de agente em qualquer processo que exija o escalonamento de um problema.
- **Agente de notificações**: Esse agente representa o processo de notificações e é responsável por enviar notificações ao cliente em várias etapas do processo de reembolso.
- **Agente de análise**: Esse agente representa o processo de análise e é responsável por analisar os dados relacionados ao processo de reembolso.
- **Agente de auditoria**: Esse agente representa o processo de auditoria e é responsável por auditar o processo de reembolso para garantir que ele esteja sendo realizado corretamente.
- **Agente de relatórios**: Esse agente representa o processo de geração de relatórios e é responsável por gerar relatórios sobre o processo de reembolso.
- **Agente de conhecimento**: Esse agente representa o processo de gestão do conhecimento e é responsável por manter uma base de conhecimento com informações relacionadas ao processo de reembolso. Ele pode ter conhecimento tanto sobre reembolsos quanto sobre outras áreas da sua empresa.
- **Agente de segurança**: Esse agente representa o processo de segurança e é responsável por garantir a segurança do processo de reembolso.
- **Agente de qualidade**: Esse agente representa o processo de qualidade e é responsável por garantir a qualidade do processo de reembolso.

Há vários agentes listados acima, tanto para o processo específico de reembolso quanto entre os agentes gerais que podem ser usados em outras áreas da sua empresa. Esperamos que isso dê uma ideia de como decidir quais agentes usar no seu sistema multiagente.

## Tarefa

Projete um sistema multiagente para um processo de suporte ao cliente. Identifique os agentes envolvidos no processo, seus papéis e responsabilidades e como eles interagem entre si. Considere tanto os agentes específicos do processo de suporte ao cliente quanto os agentes gerais que podem ser usados em outras áreas da sua empresa.

> Pense um pouco antes de ler a solução a seguir; talvez você precise de mais agentes do que imagina.

> DICA: pense nas diferentes etapas do processo de suporte ao cliente e também considere os agentes necessários para qualquer sistema.

## Solução

[Solução](./solution/solution.md)

## Verificação de conhecimentos

### Pergunta 1

Qual cenário é mais adequado para um sistema multiagente?

- [ ] A1: Um bot de suporte responde a perguntas comuns usando uma base de conhecimento e um pequeno conjunto de ferramentas.
- [ ] A2: Um fluxo de trabalho de reembolso exige funções separadas de prevenção a fraudes, pagamentos e conformidade, cada uma com suas próprias ferramentas, e os resultados precisam ser coordenados.
- [ ] A3: A mesma solicitação simples de classificação chega milhares de vezes por hora.

### Pergunta 2

Quando um agente único costuma ser a melhor opção?

- [ ] A1: A tarefa pode ser realizada com um conjunto de instruções e ferramentas, sem transferências entre especialistas.
- [ ] A2: O agente tem acesso a mais de uma ferramenta.
- [ ] A3: O fluxo de trabalho exige funções separadas, com permissões diferentes e trilhas de auditoria independentes.

[Soluções do questionário](./solution/solution-quiz.md)

## Resumo

Nesta lição, analisamos o padrão de design multiagente, incluindo os cenários em que ele é aplicável, as vantagens de usar vários agentes em vez de um único agente, os componentes básicos para implementar esse padrão de design e como ter visibilidade sobre a interação entre os vários agentes.

### Tem mais dúvidas sobre o padrão de design multiagente?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e tirar suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentação do Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Padrões de design agêntico</a>


## Lição anterior

[Design de planejamento](../07-planning-design/README.md)

## Próxima lição

[Metacognição em agentes de IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->