[![Como criar bons agentes de IA](../../../translated_images/pt-BR/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_
# Princípios de design de agentes de IA

## Introdução

Há muitas maneiras de pensar na criação de sistemas de agentes de IA. Como a ambiguidade é um recurso, e não um defeito, no design de IA generativa, às vezes é difícil para os engenheiros saber por onde começar. Criamos um conjunto de princípios de design de UX centrados nas pessoas para ajudar desenvolvedores a criar sistemas de agentes centrados no cliente, capazes de atender às necessidades de negócios. Esses princípios de design não são uma arquitetura prescritiva, mas sim um ponto de partida para equipes que estão definindo e desenvolvendo experiências com agentes.

Em geral, os agentes devem:

- Ampliar e expandir as capacidades humanas (geração de ideias, resolução de problemas, automação etc.)
- Preencher lacunas de conhecimento (ajudar a me atualizar em áreas do conhecimento, tradução etc.)
- Facilitar e apoiar a colaboração da maneira como preferimos trabalhar com outras pessoas
- Nos tornar versões melhores de nós mesmos (por exemplo, orientador de vida/mentor de tarefas, ajudando a desenvolver habilidades de regulação emocional e atenção plena, a criar resiliência etc.)

## O que esta lição abordará

- O que são os princípios de design de agentes
- Quais diretrizes seguir ao implementar esses princípios de design
- Quais são alguns exemplos de uso dos princípios de design

## Objetivos de aprendizagem

Ao concluir esta lição, você poderá:

1. Explicar o que são os princípios de design de agentes
2. Explicar as diretrizes para usar os princípios de design de agentes
3. Entender como criar um agente usando os princípios de design de agentes

## Os princípios de design de agentes

![Princípios de design de agentes](../../../translated_images/pt-BR/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agente (Espaço)

Este é o ambiente em que o agente opera. Esses princípios orientam como projetamos agentes para interagir em mundos físicos e digitais.

- **Conectar, não substituir** – ajudar a conectar pessoas a outras pessoas, eventos e conhecimentos que possam ser colocados em prática, promovendo colaboração e conexão.
- Os agentes ajudam a conectar eventos, conhecimentos e pessoas.
- Os agentes aproximam as pessoas. Eles não foram projetados para substituir nem menosprezar as pessoas.
- **Facilmente acessível, mas às vezes invisível** – o agente opera, em grande parte, em segundo plano e só nos alerta quando é relevante e apropriado.
  - O agente é fácil de encontrar e acessar por usuários autorizados em qualquer dispositivo ou plataforma.
  - O agente oferece suporte a entradas e saídas multimodais (som, voz, texto etc.).
  - O agente pode alternar perfeitamente entre primeiro plano e segundo plano, e entre uma atuação proativa e reativa, de acordo com a percepção das necessidades do usuário.
  - O agente pode operar de forma invisível, mas o usuário pode ver e controlar o processo em segundo plano e a colaboração com outros agentes.

### Agente (Tempo)

Esta é a maneira como o agente opera ao longo do tempo. Esses princípios orientam como projetamos agentes que interagem com o passado, o presente e o futuro.

- **Passado**: Refletir sobre o histórico, incluindo estado e contexto.
  - O agente fornece resultados mais relevantes com base na análise de dados históricos mais abrangentes, que vão além de eventos, pessoas ou estados isolados.
  - O agente cria conexões a partir de eventos passados e reflete ativamente sobre as memórias para interagir com situações atuais.
- **Presente**: Alertar mais do que notificar.
  - O agente adota uma abordagem abrangente para interagir com as pessoas. Quando ocorre um evento, o agente vai além de uma notificação estática ou de outra formalidade estática. Ele pode simplificar fluxos ou gerar dicas dinamicamente para direcionar a atenção do usuário no momento certo.
  - O agente fornece informações com base no ambiente contextual e nas mudanças sociais e culturais, adaptadas à intenção do usuário.
  - A interação com o agente pode ser gradual e evoluir/tornando-se mais complexa para capacitar os usuários a longo prazo.
- **Futuro**: Adaptar-se e evoluir.
  - O agente se adapta a diferentes dispositivos, plataformas e modalidades.
  - O agente se adapta ao comportamento e às necessidades de acessibilidade do usuário, além de permitir personalização livre.
  - O agente é moldado e evolui por meio da interação contínua com o usuário.

### Agente (Núcleo)

Estes são os elementos fundamentais do design de um agente.

- **Aceitar a incerteza, mas estabelecer confiança**.
  - É esperado que o agente tenha certo nível de incerteza. A incerteza é um elemento essencial do design de agentes.
  - Confiança e transparência são fundamentos do design de agentes.
  - As pessoas controlam quando o agente está ativado/ou desativado, e o status do agente fica claramente visível o tempo todo.

## Diretrizes para implementar esses princípios

Ao usar os princípios de design anteriores, siga estas diretrizes:

1. **Transparência**: Informar ao usuário que há IA envolvida e como ela funciona (incluindo ações anteriores), além de como enviar comentários e modificar o sistema.
2. **Controle**: Permitir que o usuário personalize o sistema, defina preferências e controle o sistema e seus atributos (incluindo a possibilidade de esquecer).
3. **Consistência**: Buscar experiências multimodais consistentes em dispositivos e pontos de acesso. Usar elementos de UI/e UX familiares sempre que possível (por exemplo, o ícone de microfone para interação por voz) e reduzir ao máximo a carga cognitiva do cliente (por exemplo, buscar respostas concisas, recursos visuais e conteúdo "Saiba mais").

## Como criar um agente de viagens usando estes princípios e diretrizes

Imagine que você está criando um agente de viagens. Veja como poderia pensar em usar os princípios e as diretrizes de design:

1. **Transparência** – Informar ao usuário que o agente de viagens é um agente com IA. Fornecer algumas instruções básicas para começar (por exemplo, uma mensagem de "Olá" e sugestões de prompts). Documentar isso claramente na página do produto. Exibir a lista de prompts que o usuário enviou anteriormente. Explicar claramente como enviar comentários (curtidas e descurtidas, botão Enviar comentários etc.). Explicar claramente se o agente tem restrições de uso ou de tópicos.
2. **Controle** – Deixar claro como o usuário pode modificar o agente depois de criá-lo, por exemplo, alterando o System Prompt. Permitir que o usuário escolha o nível de detalhamento das respostas do agente, o estilo de escrita e quaisquer ressalvas sobre assuntos que o agente não deve abordar. Permitir que o usuário visualize e exclua arquivos ou dados associados, prompts e conversas anteriores.
3. **Consistência** – Garantir que os ícones para compartilhar um prompt, adicionar um arquivo ou uma foto e marcar alguém ou algo sejam padronizados e reconhecíveis. Usar o ícone de clipe de papel para indicar o carregamento de arquivos/compartilhados com o agente e um ícone de imagem para indicar o carregamento de elementos gráficos.

## Códigos de exemplo

Use o mesmo login da CLI, o projeto do Foundry e a implantação de modelo das lições 01 e 02. Se ocorrer um erro de credencial, verifique o [locatário, a assinatura e a função no projeto](../00-course-setup/README.md#verify-your-setup) antes de trocar de conta.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Tem mais dúvidas sobre padrões de design de agentes de IA?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://openai.com" target="_blank">Práticas para governar sistemas de IA agêntica | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projeto HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Caixa de ferramentas de IA responsável</a>

## Lição anterior

[Explorando frameworks de agentes](../02-explore-agentic-frameworks/README.md)

## Próxima lição

[Padrão de design de uso de ferramentas](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->