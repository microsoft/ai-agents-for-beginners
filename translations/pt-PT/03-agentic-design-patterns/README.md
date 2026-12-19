[![Como conceber bons agentes de IA](../../../translated_images/pt-PT/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Clique na imagem acima para ver o vídeo desta lição)_
# Princípios de conceção de agentes de IA

## Introdução

Há muitas formas de pensar na criação de sistemas baseados em agentes de IA. Dado que, na conceção de IA generativa, a ambiguidade é uma característica e não um erro, por vezes é difícil para os engenheiros perceber por onde começar. Criámos um conjunto de princípios de conceção de UX centrados no ser humano para permitir que os programadores criem sistemas baseados em agentes centrados no cliente, que respondam às necessidades da sua empresa. Estes princípios de conceção não são uma arquitetura prescritiva, mas sim um ponto de partida para as equipas que estão a definir e a desenvolver experiências com agentes.

Em geral, os agentes devem:

- Ampliar e potenciar as capacidades humanas (geração de ideias, resolução de problemas, automatização, etc.)
- Colmatar lacunas de conhecimento (pôr-me a par de áreas de conhecimento, tradução, etc.)
- Facilitar e apoiar a colaboração da forma como nós, enquanto indivíduos, preferimos trabalhar com os outros
- Tornar-nos melhores versões de nós próprios (por exemplo, coach de vida/orientador de tarefas, ajudando-nos a aprender competências de regulação emocional e atenção plena, a desenvolver resiliência, etc.)

## Esta lição aborda

- O que são os Princípios de conceção de agentes
- Algumas orientações a seguir ao implementar estes princípios de conceção
- Exemplos da utilização dos princípios de conceção

## Objetivos de aprendizagem

Depois de concluir esta lição, será capaz de:

1. Explicar o que são os Princípios de conceção de agentes
2. Explicar as orientações para utilizar os Princípios de conceção de agentes
3. Compreender como criar um agente utilizando os Princípios de conceção de agentes

## Os Princípios de conceção de agentes

![Princípios de conceção de agentes](../../../translated_images/pt-PT/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agente (Espaço)

Este é o ambiente em que o agente opera. Estes princípios orientam a forma como concebemos agentes para interagir em mundos físicos e digitais.

- **Ligar, não substituir** – ajudar a ligar pessoas a outras pessoas, eventos e conhecimento que permita agir, para possibilitar a colaboração e a ligação.
- Os agentes ajudam a ligar eventos, conhecimento e pessoas.
- Os agentes aproximam as pessoas. Não foram concebidos para substituir ou menosprezar as pessoas.
- **Facilmente acessível, mas por vezes invisível** – o agente funciona sobretudo em segundo plano e só nos alerta quando é relevante e adequado.
  - O agente é fácil de encontrar e acessível a utilizadores autorizados em qualquer dispositivo ou plataforma.
  - O agente suporta entradas e saídas multimodais (som, voz, texto, etc.).
  - O agente pode transitar sem interrupções entre o primeiro plano e o segundo plano, e entre uma atuação proativa e reativa, em função da perceção das necessidades do utilizador.
  - O agente pode operar de forma invisível, mas o percurso dos seus processos em segundo plano e a colaboração com outros agentes são transparentes e controláveis pelo utilizador.

### Agente (Tempo)

É assim que o agente opera ao longo do tempo. Estes princípios orientam a forma como concebemos agentes que interagem com o passado, o presente e o futuro.

- **Passado**: Refletir sobre o histórico, incluindo o estado e o contexto.
  - O agente fornece resultados mais relevantes com base na análise de dados históricos mais ricos, que vão além dos eventos, das pessoas ou dos estados.
  - O agente estabelece ligações com eventos passados e reflete ativamente sobre as memórias para interagir com situações atuais.
- **Presente**: Alertar mais do que notificar.
  - O agente adota uma abordagem abrangente para interagir com as pessoas. Quando ocorre um evento, o agente vai além de uma notificação estática ou de outra formalidade estática. Pode simplificar fluxos ou gerar indicações dinamicamente para orientar a atenção do utilizador no momento certo.
  - O agente fornece informações com base no contexto ambiental e nas mudanças sociais e culturais, adaptadas à intenção do utilizador.
  - A interação com o agente pode ser gradual e evoluir,/aumentando em complexidade para capacitar os utilizadores a longo prazo.
- **Futuro**: Adaptar-se e evoluir.
  - O agente adapta-se a diferentes dispositivos, plataformas e modalidades.
  - O agente adapta-se ao comportamento e às necessidades de acessibilidade do utilizador, e pode ser personalizado livremente.
  - O agente é moldado e evolui através da interação contínua com o utilizador.

### Agente (Núcleo)

Estes são os elementos fundamentais da conceção de um agente.

- **Aceitar a incerteza, mas estabelecer confiança**.
  - É de esperar um certo nível de incerteza por parte do agente. A incerteza é um elemento fundamental da conceção de agentes.
  - A confiança e a transparência são pilares fundamentais da conceção de agentes.
  - Os humanos controlam quando o agente está ligado/ou desligado, e o estado do agente é claramente visível em todos os momentos.

## Orientações para implementar estes princípios

Ao utilizar os princípios de conceção anteriores, siga estas orientações:

1. **Transparência**: Informar o utilizador de que a IA está envolvida, de como funciona (incluindo as ações anteriores), e de como dar feedback e modificar o sistema.
2. **Controlo**: Permitir que o utilizador personalize o sistema, defina preferências e tenha controlo sobre o sistema e os respetivos atributos (incluindo a possibilidade de esquecer).
3. **Consistência**: Procurar oferecer experiências multimodais consistentes em todos os dispositivos e pontos de acesso. Utilizar elementos de IU/e de UX familiares sempre que possível (por exemplo, o ícone de microfone para interação por voz) e reduzir tanto quanto possível a carga cognitiva do cliente (por exemplo, procurar dar respostas concisas, utilizar recursos visuais e incluir conteúdo «Saiba mais»).

## Como conceber um agente de viagens com estes princípios e orientações

Imagine que está a conceber um agente de viagens. Eis como pode pensar na utilização dos princípios e orientações de conceção:

1. **Transparência** – Informar o utilizador de que o agente de viagens é um agente com IA. Fornecer algumas instruções básicas para começar (por exemplo, uma mensagem «Olá» e prompts de exemplo). Documentar claramente estas informações na página do produto. Mostrar a lista de prompts que o utilizador introduziu anteriormente. Explicar claramente como dar feedback (polegares para cima e para baixo, botão Enviar feedback, etc.). Indicar claramente se o agente tem restrições de utilização ou de temas.
2. **Controlo** – Garantir que está claro como o utilizador pode modificar o agente depois de este ser criado, por exemplo, através do prompt do sistema. Permitir que o utilizador escolha o nível de detalhe e o estilo de escrita do agente, bem como quaisquer temas sobre os quais este não deve falar. Permitir que o utilizador veja e elimine quaisquer ficheiros ou dados associados, prompts e conversas anteriores.
3. **Consistência** – Garantir que os ícones para partilhar um prompt, adicionar um ficheiro ou uma fotografia e identificar uma pessoa ou algo são padronizados e reconhecíveis. Utilizar o ícone de clipe para indicar o carregamento de ficheiros/partilhados com o agente e um ícone de imagem para indicar o carregamento de elementos gráficos.

## Códigos de exemplo

Utilize o mesmo início de sessão na CLI, projeto do Foundry e implementação de modelo das lições 01 e 02. Se ocorrer um erro de credenciais, verifique o [inquilino, a subscrição e a função no projeto](../00-course-setup/README.md#verify-your-setup) antes de mudar de conta.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Tem mais perguntas sobre padrões de conceção de agentes de IA?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conhecer outros participantes, assistir a sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://openai.com" target="_blank">Práticas para governar sistemas de IA agêntica | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">The HAX Toolkit Project - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Responsible AI Toolbox</a>

## Lição anterior

[Explorar frameworks de agentes](../02-explore-agentic-frameworks/README.md)

## Lição seguinte

[Padrão de utilização de ferramentas](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->