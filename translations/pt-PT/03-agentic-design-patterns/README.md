[![Como conceber bons agentes de IA](../../../translated_images/pt-PT/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Clique na imagem acima para ver o vídeo desta lição)_
# Princípios de conceção de sistemas agentivos de IA

## Introdução

Existem muitas formas de pensar na criação de sistemas agentivos de IA. Dado que a ambiguidade é uma característica, e não um erro, na conceção de IA generativa, por vezes é difícil para os engenheiros perceberem por onde começar. Criámos um conjunto de princípios de conceção de UX centrados no ser humano para permitir que os programadores criem sistemas agentivos centrados no cliente, que respondam às necessidades das suas empresas. Estes princípios de conceção não constituem uma arquitetura prescritiva, mas sim um ponto de partida para as equipas que estão a definir e a desenvolver experiências agentivas.

Em geral, os agentes devem:

- Ampliar e potenciar as capacidades humanas (brainstorming, resolução de problemas, automatização, etc.)
- Colmatar lacunas de conhecimento (ajudar-me a atualizar os meus conhecimentos em determinadas áreas, traduzir, etc.)
- Facilitar e apoiar a colaboração da forma como cada um de nós prefere trabalhar com os outros
- Ajudar-nos a ser melhores versões de nós próprios (por exemplo, como mentor de vida/mestre de tarefas, ajudando-nos a aprender competências de regulação emocional e atenção plena, a desenvolver resiliência, etc.)

## O que será abordado nesta lição

- O que são os princípios de conceção agentiva
- Algumas orientações a seguir durante a implementação destes princípios de conceção
- Alguns exemplos da utilização dos princípios de conceção

## Objetivos de aprendizagem

Após concluir esta lição, será capaz de:

1. Explicar o que são os princípios de conceção agentiva
2. Explicar as orientações para utilizar os princípios de conceção agentiva
3. Compreender como criar um agente utilizando os princípios de conceção agentiva

## Os princípios de conceção agentiva

![Princípios de conceção agentiva](../../../translated_images/pt-PT/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agente (espaço)

Este é o ambiente em que o agente opera. Estes princípios informam a forma como concebemos agentes para interagirem em mundos físicos e digitais.

- **Ligar, não separar** – ajudar a ligar pessoas a outras pessoas, eventos e conhecimentos acionáveis, para permitir a colaboração e a ligação.
- Os agentes ajudam a ligar eventos, conhecimentos e pessoas.
- Os agentes aproximam as pessoas. Não foram concebidos para substituir ou menosprezar as pessoas.
- **Facilmente acessível, mas por vezes invisível** – o agente opera, em grande medida, em segundo plano e só nos dá um toque quando é relevante e apropriado.
  - O agente é fácil de encontrar e está acessível a utilizadores autorizados em qualquer dispositivo ou plataforma.
  - O agente suporta entradas e saídas multimodais (som, voz, texto, etc.).
  - O agente pode alternar sem problemas entre o primeiro plano e o segundo plano, e entre uma atuação proativa e reativa, em função da sua perceção das necessidades do utilizador.
  - O agente pode operar de forma invisível, mas o utilizador pode ver e controlar o percurso dos processos em segundo plano e a colaboração com outros agentes.

### Agente (tempo)

É assim que o agente opera ao longo do tempo. Estes princípios informam a forma como concebemos agentes que interagem com o passado, o presente e o futuro.

- **Passado**: refletir sobre a história, incluindo o estado e o contexto.
  - O agente fornece resultados mais relevantes com base na análise de dados históricos mais ricos, para além do evento, das pessoas ou dos estados.
  - O agente estabelece ligações a partir de eventos passados e reflete ativamente sobre a memória para interagir com situações atuais.
- **Presente**: dar sugestões em vez de apenas notificações.
  - O agente adota uma abordagem abrangente à interação com as pessoas. Quando ocorre um evento, o agente vai além de uma notificação estática ou de outra formalidade estática. O agente pode simplificar fluxos ou gerar sugestões dinamicamente para direcionar a atenção do utilizador no momento certo.
  - O agente fornece informações com base no contexto do ambiente, nas mudanças sociais e culturais e nas intenções do utilizador.
  - A interação com o agente pode ser gradual e evoluir/crescer em complexidade para capacitar os utilizadores a longo prazo.
- **Futuro**: adaptar-se e evoluir.
  - O agente adapta-se a vários dispositivos, plataformas e modalidades.
  - O agente adapta-se ao comportamento e às necessidades de acessibilidade do utilizador, e pode ser personalizado livremente.
  - O agente é moldado e evolui através da interação contínua com o utilizador.

### Agente (núcleo)

Estes são os elementos-chave do núcleo da conceção de um agente.

- **Aceitar a incerteza, mas estabelecer confiança**.
  - É de esperar um certo nível de incerteza por parte do agente. A incerteza é um elemento-chave da conceção de agentes.
  - A confiança e a transparência são camadas fundamentais da conceção de agentes.
  - Os seres humanos controlam quando o agente está ligado/desligado e o estado do agente está sempre claramente visível.

## Orientações para implementar estes princípios

Ao utilizar os princípios de conceção anteriores, siga estas orientações:

1. **Transparência**: Informe o utilizador de que há IA envolvida, de como funciona (incluindo ações anteriores) e de como dar feedback e modificar o sistema.
2. **Controlo**: Permita que o utilizador personalize o sistema, defina preferências e o adapte às suas necessidades, e tenha controlo sobre o sistema e os seus atributos (incluindo a possibilidade de esquecer).
3. **Consistência**: Procure proporcionar experiências multimodais consistentes em vários dispositivos e pontos de acesso. Sempre que possível, utilize elementos de UI/UX familiares (por exemplo, um ícone de microfone para a interação por voz) e reduza tanto quanto possível a carga cognitiva do cliente (por exemplo, procure dar respostas concisas, utilizar recursos visuais e incluir conteúdo «Saiba mais»).

## Como conceber um agente de viagens utilizando estes princípios e orientações

Imagine que está a conceber um agente de viagens. Eis como poderia pensar na utilização dos princípios e orientações de conceção:

1. **Transparência** – Informe o utilizador de que o agente de viagens é um agente baseado em IA. Forneça algumas instruções básicas para começar (por exemplo, uma mensagem de «Olá» e sugestões de prompts). Documente isto claramente na página do produto. Apresente a lista de prompts que o utilizador fez anteriormente. Explique claramente como dar feedback (gostos e não gostos, botão Enviar feedback, etc.). Indique claramente se o agente tem restrições de utilização ou de tópicos.
2. **Controlo** – Certifique-se de que está claro como o utilizador pode modificar o agente depois de este ter sido criado, através de elementos como o System Prompt. Permita que o utilizador escolha o nível de detalhe das respostas do agente, o estilo de escrita e quaisquer ressalvas sobre os assuntos de que o agente não deve falar. Permita que o utilizador veja e elimine quaisquer ficheiros ou dados associados, prompts e conversas anteriores.
3. **Consistência** – Certifique-se de que os ícones para Partilhar prompt, adicionar um ficheiro ou uma fotografia e identificar alguém ou algo são normalizados e reconhecíveis. Utilize o ícone de clipe para indicar o carregamento/a partilha de ficheiros com o agente e um ícone de imagem para indicar o carregamento de imagens.

## Exemplos de código

Utilize o mesmo início de sessão na CLI, projeto Foundry e implementação do modelo das lições 01 e 02. Se ocorrer um erro de credenciais, verifique a [função de inquilino, subscrição e projeto](../00-course-setup/README.md#verify-your-setup) antes de mudar de conta.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Tem mais perguntas sobre padrões de conceção agentiva de IA?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros participantes, assistir a sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://openai.com" target="_blank">Práticas para a governação de sistemas de IA agentiva | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projeto HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Caixa de ferramentas de IA responsável</a>

## Lição anterior

[Explorar estruturas agentivas](../02-explore-agentic-frameworks/README.md)

## Lição seguinte

[Padrão de conceção de utilização de ferramentas](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->