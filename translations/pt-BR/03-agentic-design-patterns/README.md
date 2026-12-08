[![Como projetar bons agentes de IA](../../../translated_images/pt-BR/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_
# Princípios de design de sistemas agênticos de IA

## Introdução

Há muitas maneiras de pensar na criação de sistemas agênticos de IA. Como a ambiguidade é uma característica, e não um defeito, no design de IA generativa, às vezes é difícil para os engenheiros saberem por onde começar. Criamos um conjunto de princípios de design de UX centrados nas pessoas para permitir que os desenvolvedores criem sistemas agênticos centrados no cliente e capazes de atender às necessidades dos negócios. Esses princípios de design não são uma arquitetura prescritiva, mas sim um ponto de partida para as equipes que estão definindo e desenvolvendo experiências com agentes.

Em geral, os agentes devem:

- Ampliar e expandir as capacidades humanas (brainstorming, resolução de problemas, automação etc.)
- Preencher lacunas de conhecimento (me atualizar sobre áreas de conhecimento, tradução etc.)
- Facilitar e apoiar a colaboração das formas como nós, individualmente, preferimos trabalhar com outras pessoas
- Nos tornar versões melhores de nós mesmos (por exemplo, coach de vida/mestre de tarefas, ajudando-nos a desenvolver habilidades de regulação emocional e atenção plena, a criar resiliência etc.)

## O que esta lição abordará

- O que são os princípios de design agêntico
- Quais diretrizes seguir ao implementar esses princípios de design
- Alguns exemplos de uso dos princípios de design

## Objetivos de aprendizagem

Ao concluir esta lição, você será capaz de:

1. Explicar o que são os princípios de design agêntico
2. Explicar as diretrizes para usar os princípios de design agêntico
3. Entender como criar um agente usando os princípios de design agêntico

## Os princípios de design agêntico

![Princípios de design agêntico](../../../translated_images/pt-BR/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agente (espaço)

Este é o ambiente em que o agente opera. Esses princípios orientam como projetamos agentes para interagir com mundos físicos e digitais.

- **Conectar, não isolar** – ajudar a conectar pessoas a outras pessoas, eventos e conhecimentos acionáveis para viabilizar a colaboração e a conexão.
- Os agentes ajudam a conectar eventos, conhecimentos e pessoas.
- Os agentes aproximam as pessoas. Eles não foram projetados para substituir nem menosprezar as pessoas.
- **Facilmente acessível, mas ocasionalmente invisível** – o agente opera em grande parte em segundo plano e só nos dá um toque quando isso é relevante e apropriado.
  - O agente é fácil de encontrar e acessível a usuários autorizados em qualquer dispositivo ou plataforma.
  - O agente oferece suporte a entradas e saídas multimodais (som, voz, texto etc.).
  - O agente pode alternar perfeitamente entre o primeiro e o segundo plano, e entre os modos proativo e reativo, dependendo da percepção das necessidades do usuário.
  - O agente pode operar de forma invisível, mas seu fluxo de processos em segundo plano e sua colaboração com outros agentes são transparentes e controláveis pelo usuário.

### Agente (tempo)

É assim que o agente opera ao longo do tempo. Esses princípios orientam como projetamos agentes que interagem com o passado, o presente e o futuro.

- **Passado**: refletir sobre o histórico, incluindo estado e contexto.
  - O agente fornece resultados mais relevantes com base na análise de dados históricos mais ricos, que vão além do evento, das pessoas ou dos estados.
  - O agente cria conexões a partir de eventos passados e reflete ativamente sobre a memória para interagir com situações atuais.
- **Agora**: dar toques, em vez de apenas enviar notificações.
  - O agente adota uma abordagem abrangente para interagir com as pessoas. Quando ocorre um evento, o agente vai além de uma notificação estática ou de outra formalidade estática. O agente pode simplificar fluxos ou gerar dicas dinamicamente para direcionar a atenção do usuário no momento certo.
  - O agente fornece informações com base no contexto do ambiente e nas mudanças sociais e culturais, adaptadas à intenção do usuário.
  - A interação com o agente pode ser gradual, evoluindo/crescendo em complexidade para capacitar os usuários a longo prazo.
- **Futuro**: adaptar-se e evoluir.
  - O agente se adapta a vários dispositivos, plataformas e modalidades.
  - O agente se adapta ao comportamento e às necessidades de acessibilidade do usuário, e pode ser personalizado livremente.
  - O agente é moldado e evolui por meio da interação contínua com o usuário.

### Agente (núcleo)

Estes são os elementos-chave do núcleo do design de um agente.

- **Aceitar a incerteza, mas estabelecer confiança**.
  - É esperado um certo nível de incerteza do agente. A incerteza é um elemento-chave do design de agentes.
  - Confiança e transparência são camadas fundamentais do design de agentes.
  - Os humanos controlam quando o agente está ligado/desligado, e o status do agente fica claramente visível o tempo todo.

## Diretrizes para implementar esses princípios

Ao usar os princípios de design anteriores, siga estas diretrizes:

1. **Transparência**: informe ao usuário que há IA envolvida, como ela funciona (incluindo ações anteriores) e como dar feedback e modificar o sistema.
2. **Controle**: permita que o usuário personalize, especifique preferências e controle o sistema e seus atributos (incluindo a capacidade de esquecer).
3. **Consistência**: busque experiências consistentes e multimodais em dispositivos e pontos de acesso. Use elementos de UI/UX conhecidos sempre que possível (por exemplo, um ícone de microfone para interação por voz) e reduza ao máximo a carga cognitiva do cliente (por exemplo, busque respostas concisas, recursos visuais e conteúdo de “Saiba mais”).

## Como projetar um agente de viagens usando estes princípios e diretrizes

Imagine que você está projetando um agente de viagens; veja como poderia pensar em usar os princípios e as diretrizes de design:

1. **Transparência** – informe ao usuário que o agente de viagens é um agente com IA. Forneça algumas instruções básicas para começar (por exemplo, uma mensagem de “Olá” e prompts de exemplo). Documente isso claramente na página do produto. Mostre a lista de prompts que o usuário fez no passado. Deixe claro como dar feedback (polegares para cima e para baixo, botão Enviar feedback etc.). Explique claramente se o agente tem restrições de uso ou de tópicos.
2. **Controle** – deixe claro como o usuário pode modificar o agente depois de criá-lo, com elementos como o prompt do sistema. Permita que o usuário escolha o nível de detalhamento do agente, seu estilo de escrita e quaisquer ressalvas sobre o que o agente não deve abordar. Permita que o usuário visualize e exclua quaisquer arquivos ou dados associados, prompts e conversas anteriores.
3. **Consistência** – use ícones padrão e reconhecíveis para Compartilhar prompt, adicionar um arquivo ou uma foto e marcar alguém ou algo. Use o ícone de clipe de papel para indicar o carregamento/compartilhamento de arquivos com o agente, e um ícone de imagem para indicar o carregamento de imagens.

## Códigos de exemplo

Use o mesmo login da CLI, projeto do Foundry e implantação de modelo das lições 01 e 02. Se ocorrer um erro de credencial, verifique a [função de locatário, assinatura e projeto](../00-course-setup/README.md#verify-your-setup) antes de trocar de conta.

- Python: [Estrutura de agentes](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Estrutura de agentes](./code_samples/03-dotnet-agent-framework.md)


## Tem mais perguntas sobre padrões de design agêntico de IA?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://openai.com" target="_blank">Práticas para governar sistemas de IA agêntica | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projeto HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Caixa de ferramentas de IA responsável</a>

## Lição anterior

[Explorando estruturas de agentes](../02-explore-agentic-frameworks/README.md)

## Próxima lição

[Padrão de design de uso de ferramentas](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->