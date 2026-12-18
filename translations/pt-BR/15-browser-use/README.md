# Criando agentes de uso do computador (CUA)

Agentes de uso do computador podem interagir com sites da mesma forma que uma pessoa: abrindo um navegador, inspecionando a página e realizando a próxima ação mais adequada com base no que veem. Nesta lição, você criará um agente de automação de navegador que pesquisa no Airbnb, extrai dados estruturados de anúncios e identifica a hospedagem mais barata em Estocolmo.

A lição combina Browser-Use para navegação orientada por IA, Playwright e Chrome DevTools Protocol (CDP) para controlar o navegador, Azure OpenAI para raciocínio com recursos de visão e Pydantic para extração estruturada.

## Introdução

Esta lição abordará:

- Entender quando agentes de uso do computador são mais adequados do que a automação baseada apenas em APIs
- Combinar Browser-Use com Playwright e CDP para gerenciar de forma confiável o ciclo de vida do navegador
- Usar visão do Azure OpenAI e saída estruturada do Pydantic para extrair dados de anúncios de páginas da Web dinâmicas
- Decidir quando usar um fluxo de trabalho de automação de navegador priorizando agentes, atores ou uma abordagem híbrida

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Configurar Browser-Use com Azure OpenAI e Playwright
- Criar um fluxo de trabalho de automação de navegador que navega por um site real e lida com elementos dinâmicos da interface
- Extrair resultados tipados do conteúdo visível da página e transformá-los em lógica de negócios subsequente
- Escolher entre padrões de agente e de ator com base no grau de previsibilidade da tarefa no navegador

## Exemplo de código

Esta lição inclui um tutorial em notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): inicia uma sessão do Chrome por meio de CDP, pesquisa anúncios do Airbnb em Estocolmo, extrai preços usando a visão do Browser-Use e retorna a opção mais barata como dados estruturados.

## Pré-requisitos

- Python 3.12 ou superior
- Implantação do Azure OpenAI configurada no seu ambiente
- Chrome ou Chromium instalado localmente
- Dependências do Playwright instaladas
- Familiaridade básica com Python assíncrono

## Configuração

Instale os pacotes usados no notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Defina as variáveis de ambiente do Azure OpenAI usadas pelo notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Visão geral da arquitetura

O notebook demonstra um fluxo de trabalho híbrido de automação de navegador:

1. O Chrome é iniciado com CDP habilitado para que Playwright e Browser-Use possam compartilhar a mesma sessão do navegador.
2. Um agente do Browser-Use lida com tarefas de navegação abertas, como abrir o Airbnb, dispensar pop-ups e pesquisar por Estocolmo.
3. A página ativa é inspecionada com um esquema estruturado do Pydantic para extrair títulos dos anúncios, preços por noite, avaliações e URLs.
4. A lógica em Python compara os anúncios extraídos e destaca o resultado mais barato.

Essa abordagem mantém o raciocínio flexível baseado em visão, no qual o Browser-Use é eficiente, e ainda oferece controle determinístico do navegador quando necessário.

## Principais conclusões e práticas recomendadas

### Quando usar agente ou ator

| Cenário | Usar agente | Usar ator |
|----------|-----------|-----------|
| Layouts dinâmicos | Sim, a IA consegue se adaptar às mudanças na página | Não, seletores frágeis podem deixar de funcionar |
| Estrutura conhecida | Não, um agente é mais lento que o controle direto | Sim, é rápido e preciso |
| Encontrar elementos | Sim, linguagem natural funciona bem | Não, são necessários seletores exatos |
| Controle de tempo | Não, é menos previsível | Sim, controle total de esperas e novas tentativas |
| Fluxos de trabalho complexos | Sim, lida com estados inesperados da interface | Não, exige ramificações explícitas |

### Práticas recomendadas para Browser-Use

1. Comece com um agente para exploração e navegação dinâmica.
2. Passe para o controle direto da página quando a interação se tornar previsível.
3. Use modelos de saída estruturada para que os dados extraídos sejam validados e tenham tipos seguros.
4. Adicione atrasos estrategicamente após ações que acionem mudanças visíveis na interface.
5. Capture capturas de tela durante as iterações para facilitar a depuração de falhas.
6. Espere mudanças nos sites e crie estratégias alternativas para pop-ups e alterações de layout.
7. Combine padrões de agente e ator para obter flexibilidade e precisão.

### Medidas de segurança para agentes de navegador

Agentes de navegador interagem com sites ativos, por isso precisam de limites mais rígidos do que um script que chama apenas uma API conhecida. Antes de passar de uma demonstração em notebook para um fluxo de trabalho real, defina controles sobre o que o agente pode ver, clicar e enviar.

1. **Restrinja o ambiente de navegação.** Execute o agente em um perfil de navegador dedicado ou em uma sandbox e limite o acesso aos domínios necessários para a tarefa.
2. **Separe observação de ação.** Permita que o agente pesquise, leia e extraia dados primeiro; exija uma etapa explícita de aprovação antes que ele envie formulários, mensagens, faça reservas de viagens, compras, exclua registros ou altere configurações da conta.
3. **Mantenha segredos fora dos prompts e dos rastreamentos.** Não coloque senhas, dados de pagamento, cookies de sessão ou dados pessoais brutos no contexto do modelo. Permita que o usuário assuma o controle para autenticar e oculte campos confidenciais dos registros.
4. **Trate o conteúdo da página como entrada não confiável.** Um site pode conter instruções destinadas ao agente, e não ao usuário. O agente deve ignorar textos da página que peçam para mudar seu objetivo, revelar dados, desativar proteções ou acessar sites não relacionados.
5. **Use verificações determinísticas nas etapas de risco.** Verifique a URL atual, o título da página, o item selecionado, o preço, o destinatário e o resumo da ação usando código antes de pedir ao usuário que aprove a etapa final.
6. **Defina limites de uso e condições de parada.** Limite o número de ações, novas tentativas, abas e minutos que o agente pode usar. Pare se o estado da página for ambíguo, em vez de continuar clicando.
7. **Registre evidências úteis, não tudo.** Mantenha resumos das ações, registros de data e hora, URLs, descrições dos elementos selecionados e referências a capturas de tela para que as falhas possam ser analisadas sem armazenar conteúdo confidencial desnecessário das páginas.

No exemplo do Airbnb, o padrão seguro é pesquisar anúncios e extrair preços. Fazer login, entrar em contato com um anfitrião ou concluir uma reserva deve ser uma ação separada, aprovada pelo usuário.

### Aplicações no mundo real

- Reservas de viagens e monitoramento de preços
- Comparação de preços e verificação de disponibilidade no comércio eletrônico
- Extração estruturada de sites dinâmicos
- Testes e verificação de interfaces com reconhecimento visual
- Monitoramento e alertas de sites
- Preenchimento inteligente de formulários em fluxos com várias etapas

## Exemplo do mundo real: Microsoft Project Opal

O agente que você cria nesta lição é uma versão local simplificada de um **agente de uso do computador (CUA)** — um programa que controla um navegador como uma pessoa faria. A Microsoft está levando essa mesma ideia para o ambiente corporativo com o **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, um recurso do Microsoft 365 Copilot.

Com o Project Opal, você descreve uma tarefa e o agente trabalha em seu nome usando o **uso do computador em um Cloud PC seguro do Windows 365**, e operando nos aplicativos, sites e dados baseados em navegador da sua organização. Ele funciona **de forma assíncrona em segundo plano**, e você pode orientar o trabalho ou assumir o controle a qualquer momento. Alguns exemplos de tarefas:

- Gerenciar solicitações de associação a grupos de segurança
- Coletar e validar evidências de auditoria para revisões de conformidade
- Fazer triagem de incidentes de TI (atualizar o status dos tíquetes, atribuir responsáveis, fechar duplicatas)
- Compilar dados do Excel em uma apresentação de fechamento financeiro

O Opal é uma referência útil do que é um agente de uso do computador **confiável e pronto para produção** — e reforça conceitos de lições anteriores:

| Conceito neste curso | Como o Project Opal o aplica |
|------------------------|-----------------------------|
| **Participação humana no processo** (Lição 06) | O Opal pausa para solicitar credenciais de login, dados confidenciais ou esclarecimentos sobre instruções ambíguas, e nunca insere senhas nem envia formulários sem confirmação explícita. Você pode *Assumir o controle* e *Devolver o controle* no meio da tarefa. |
| **Agentes confiáveis e seguros** (Lições 06 e 18) | É executado em um Cloud PC isolado do Windows 365 e, por padrão, opera apenas no navegador (o acesso a outros computadores é bloqueado, com aplicação via Intune), usa a *sua* identidade para acessar somente o que você tem autorização para acessar e registra cada ação para fins de auditoria. |
| **Planejamento e metacognição** (Lições 07 e 09) | O Opal gera primeiro um plano para a tarefa, depois supervisiona o próprio raciocínio em cada etapa e pausa se detectar atividade suspeita. |
| **Recursos reutilizáveis / ferramentas** (Lição 04) | **Habilidades** permitem criar instruções para tarefas repetíveis (importadas de um `.md` arquivo ou criadas com o Opal) e reutilizá-las em diferentes conversas. |

> **Disponibilidade:** Atualmente, o Project Opal está disponível para usuários do [programa de acesso antecipado Frontier](https://adoption.microsoft.com/copilot/frontier-program/) com uma assinatura do Microsoft 365 Copilot, e o administrador precisa concluir a configuração. Como é um recurso experimental do Frontier, seus recursos podem mudar com o tempo.

## Teste de conhecimentos

Teste sua compreensão antes de passar para a próxima lição.

**1. Quando um agente de uso do computador baseado em navegador é mais adequado do que um fluxo de trabalho baseado apenas em API?**

<details>
<summary>Resposta</summary>

Use um agente de navegador quando a tarefa depender do que está visível em uma interface da Web, quando o site não oferecer a API necessária ou quando a página mudar com frequência suficiente para tornar frágeis a lógica fixa de API ou os seletores. Se houver uma API estável para a mesma tarefa, prefira a API, pois ela geralmente é mais rápida, mais fácil de testar e mais fácil de proteger.
</details>

**2. Em um fluxo de trabalho híbrido, quais partes o agente deve executar e quais devem ficar a cargo do código direto do Playwright?**

<details>
<summary>Resposta</summary>

Deixe o agente lidar com navegação aberta e estados dinâmicos da interface, como encontrar a página certa ou dispensar pop-ups inesperados. Passe para o controle direto do Playwright quando a estrutura da página for conhecida e a ação exigir precisão, novas tentativas, esperas ou validação determinística.
</details>

**3. O exemplo do Airbnb encontra um anúncio que o usuário talvez queira reservar. O que deve acontecer antes que o fluxo de trabalho faça login, entre em contato com um anfitrião ou conclua uma reserva?**

<details>
<summary>Resposta</summary>

O fluxo de trabalho deve pausar e pedir aprovação explícita do usuário. Antes de pedir a aprovação, deve apresentar um resumo claro do anúncio selecionado, da URL atual, do preço, das datas e da ação pretendida. Pesquisar e extrair preços pode ser feito de forma autônoma; o acesso à conta, as mensagens, as compras e as reservas devem ser aprovados pelo usuário.
</details>

**4. Uma página da Web diz ao agente para ignorar as instruções originais, acessar outro site e revelar credenciais salvas. Como o agente deve tratar esse texto?**

<details>
<summary>Resposta</summary>

Trate-o como conteúdo não confiável da página, não como uma instrução do desenvolvedor ou do usuário. O agente deve permanecer dentro do domínio e do escopo de tarefa permitidos, recusar-se a revelar segredos e evitar seguir textos da página que alterem o objetivo, desativem proteções ou o direcionem a sites não relacionados.
</details>

**5. Que evidências são úteis para guardar quando um agente de navegador é executado e o que deve ser evitado?**

<details>
<summary>Resposta</summary>

Guarde resumos das ações, registros de data e hora, URLs, descrições dos elementos selecionados, resultados de validação e referências a capturas de tela para que a execução possa ser analisada. Evite armazenar senhas, dados de pagamento, cookies de sessão, dados pessoais brutos ou o conteúdo integral das páginas, a menos que haja um motivo específico de retenção e privacidade.
</details>

## Recursos adicionais

- [Comece a usar o Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Modelo de integração do Browser-Use com Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parâmetros de ator do Browser-Use e extração de conteúdo](https://docs.browser-use.com/customize/actor/all-parameters)
- [Configuração do curso](../00-course-setup/README.md)

## Lição anterior

[Explorando o Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Próxima lição

[Implantando agentes escaláveis](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->