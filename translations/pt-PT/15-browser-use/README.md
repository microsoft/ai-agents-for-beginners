# Criar agentes de utilização do computador (CUA)

Os agentes de utilização do computador podem interagir com sites da mesma forma que uma pessoa: abrindo um navegador, inspecionando a página e tomando a melhor ação seguinte com base no que veem. Nesta lição, vai criar um agente de automatização do navegador que pesquisa no Airbnb, extrai dados estruturados de alojamentos e identifica a estadia mais barata em Estocolmo.

A lição combina Browser-Use para navegação baseada em IA, Playwright e Chrome DevTools Protocol (CDP) para controlar o navegador, Azure OpenAI para raciocínio com capacidades de visão e Pydantic para extração estruturada.

## Introdução

Esta lição aborda:

- Perceber quando os agentes de utilização do computador são mais adequados do que a automatização apenas por API
- Combinar Browser-Use com Playwright e CDP para uma gestão fiável do ciclo de vida do navegador
- Utilizar a visão do Azure OpenAI e resultados estruturados com Pydantic para extrair dados de alojamentos de páginas Web dinâmicas
- Decidir quando utilizar um fluxo de trabalho de automatização do navegador que privilegie primeiro o agente, primeiro o ator ou uma abordagem híbrida

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Configurar Browser-Use com Azure OpenAI e Playwright
- Criar um fluxo de trabalho de automatização do navegador que navegue num site real e lide com elementos dinâmicos da interface
- Extrair resultados tipados do conteúdo visível da página e transformá-los em lógica de negócio subsequente
- Escolher entre os padrões de agente e de ator com base na previsibilidade da tarefa no navegador

## Exemplo de código

Esta lição inclui um tutorial num bloco de notas:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Inicia uma sessão do Chrome através de CDP, pesquisa alojamentos em Estocolmo no Airbnb, extrai preços com a visão do Browser-Use e devolve a opção mais barata como dados estruturados.

## Pré-requisitos

- Python 3.12 ou superior
- Implementação do Azure OpenAI configurada no seu ambiente
- Chrome ou Chromium instalado localmente
- Dependências do Playwright instaladas
- Familiaridade básica com Python assíncrono

## Configuração

Instale os pacotes utilizados no bloco de notas:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Defina as variáveis de ambiente do Azure OpenAI utilizadas no bloco de notas:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Descrição geral da arquitetura

O bloco de notas demonstra um fluxo de trabalho híbrido de automatização do navegador:

1. O Chrome é iniciado com CDP ativado para que o Playwright e o Browser-Use possam partilhar a mesma sessão do navegador.
2. Um agente Browser-Use executa tarefas de navegação abertas, como abrir o Airbnb, fechar janelas pop-up e pesquisar por Estocolmo.
3. A página ativa é inspecionada com um esquema Pydantic estruturado para extrair títulos dos alojamentos, preços por noite, classificações e URLs.
4. A lógica Python compara os alojamentos extraídos e destaca o resultado mais barato.

Esta abordagem mantém o raciocínio flexível baseado em visão, que é um dos pontos fortes do Browser-Use, e proporciona simultaneamente um controlo determinístico do navegador quando necessário.

## Principais conclusões e boas práticas

### Quando utilizar um agente ou um ator

| Cenário | Utilizar agente | Utilizar ator |
|----------|-----------|-----------|
| Disposições dinâmicas | Sim, a IA consegue adaptar-se às alterações da página | Não, seletores frágeis podem deixar de funcionar |
| Estrutura conhecida | Não, um agente é mais lento do que o controlo direto | Sim, rápido e preciso |
| Localizar elementos | Sim, a linguagem natural funciona bem | Não, são necessários seletores exatos |
| Controlo de tempos | Não, menos previsível | Sim, controlo total sobre esperas e novas tentativas |
| Fluxos de trabalho complexos | Sim, lida com estados inesperados da interface | Não, requer ramificações explícitas |

### Boas práticas do Browser-Use

1. Comece com um agente para explorar e navegar em ambientes dinâmicos.
2. Passe ao controlo direto da página quando a interação se tornar previsível.
3. Utilize modelos de resultados estruturados para que os dados extraídos sejam validados e tenham tipos seguros.
4. Adicione pausas estrategicamente após ações que provoquem alterações visíveis na interface.
5. Capture capturas de ecrã durante a iteração para facilitar a depuração de falhas.
6. Tenha em conta que os sites mudam e conceba estratégias alternativas para janelas pop-up e alterações de disposição.
7. Combine os padrões de agente e de ator para obter flexibilidade e precisão.

### Medidas de segurança para agentes de navegador

Os agentes de navegador interagem com sites ativos, pelo que precisam de limites mais rigorosos do que um script que apenas chama uma API conhecida. Antes de passar de uma demonstração num bloco de notas para um fluxo de trabalho real, defina controlos sobre aquilo que o agente pode ver, clicar e submeter.

1. **Limite o âmbito do ambiente de navegação.** Execute o agente num perfil de navegador ou numa área isolada dedicada e limite-o aos domínios necessários para a tarefa.
2. **Separe a observação da ação.** Permita que o agente pesquise, leia e extraia dados primeiro; exija uma etapa de aprovação explícita antes de submeter formulários, enviar mensagens, reservar viagens, fazer compras, eliminar registos ou alterar definições da conta.
3. **Mantenha os segredos fora dos prompts e dos registos de execução.** Não inclua palavras-passe, dados de pagamento, cookies de sessão nem dados pessoais em bruto no contexto do modelo. Permita que o utilizador assuma o controlo durante a autenticação e oculte os campos sensíveis nos registos.
4. **Trate o conteúdo das páginas como entrada não fidedigna.** Um site pode conter instruções dirigidas ao agente, e não ao utilizador. O agente deve ignorar o texto da página que lhe peça para alterar o objetivo, revelar dados, desativar medidas de segurança ou visitar sites não relacionados.
5. **Utilize verificações determinísticas nas etapas de risco.** Verifique o URL atual, o título da página, o item selecionado, o preço, o destinatário e o resumo da ação através de código antes de pedir ao utilizador que aprove a etapa final.
6. **Defina limites de utilização e condições de paragem.** Limite o número de ações, novas tentativas, separadores e minutos que o agente pode utilizar. Pare se o estado da página for ambíguo, em vez de continuar a clicar.
7. **Registe evidências úteis, não tudo.** Guarde resumos das ações, marcas temporais, URLs, descrições dos elementos selecionados e referências a capturas de ecrã para que seja possível analisar as falhas sem armazenar conteúdo sensível desnecessário das páginas.

No exemplo do Airbnb, a opção segura predefinida é pesquisar alojamentos e extrair preços. Iniciar sessão, contactar um anfitrião ou concluir uma reserva deve ser uma ação separada, aprovada pelo utilizador.

### Aplicações no mundo real

- Reservas de viagens e monitorização de preços
- Comparação de preços e verificação de disponibilidade no comércio eletrónico
- Extração estruturada de sites dinâmicos
- Testes e verificação de interfaces com reconhecimento visual
- Monitorização de sites e alertas
- Preenchimento inteligente de formulários em fluxos com várias etapas

## Exemplo do mundo real: Microsoft Project Opal

O agente que cria nesta lição é uma pequena versão local de um **agente de utilização do computador (CUA)** — um programa que controla um navegador da mesma forma que uma pessoa. A Microsoft está a levar esta mesma ideia às empresas com o **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, uma funcionalidade do Microsoft 365 Copilot.

Com o Project Opal, descreve uma tarefa e o agente trabalha em seu nome através da **utilização do computador num Cloud PC seguro do Windows 365**, em aplicações, sites e dados da sua organização baseados no navegador. Funciona **de forma assíncrona em segundo plano**, e pode orientar o trabalho ou assumir o controlo a qualquer momento. Alguns exemplos de tarefas:

- Gerir pedidos de adesão a grupos de segurança
- Recolher e validar evidências de auditoria para revisões de conformidade
- Fazer a triagem de incidentes de TI (atualizar o estado dos pedidos de suporte, atribuir responsáveis, fechar duplicados)
- Reunir dados do Excel numa apresentação para o fecho financeiro

O Opal é uma referência útil para perceber como é um agente de **utilização do computador fiável e pronto para produção** — e reforça conceitos de lições anteriores:

| Conceito neste curso | Como o Project Opal o aplica |
|------------------------|-----------------------------|
| **Intervenção humana no processo** (Lição 06) | O Opal pausa para pedir credenciais de início de sessão, dados sensíveis ou esclarecimentos sobre instruções ambíguas, e nunca introduz palavras-passe nem submete formulários sem confirmação explícita. Pode *Assumir o controlo* e *Devolver o controlo* a meio da tarefa. |
| **Agentes fiáveis e seguros** (Lições 06 e 18) | É executado num Cloud PC isolado do Windows 365 e, por predefinição, só utiliza o navegador (o acesso a outros recursos do computador é bloqueado e imposto através do Intune), utiliza *a sua* identidade, pelo que só acede ao que está autorizado a utilizar, e regista todas as ações para permitir auditorias. |
| **Planeamento e metacognição** (Lições 07 e 09) | O Opal começa por gerar um plano para a tarefa, depois supervisiona o próprio raciocínio em cada etapa e faz uma pausa se detetar atividade suspeita. |
| **Capacidades reutilizáveis / ferramentas** (Lição 04) | **As competências** permitem-lhe escrever instruções para tarefas repetíveis (importadas de um `.md` ficheiro ou criadas com o Opal) e reutilizá-las em várias conversas. |

> **Disponibilidade:** Atualmente, o Project Opal está disponível para utilizadores do [programa de acesso antecipado Frontier](https://adoption.microsoft.com/copilot/frontier-program/) com uma subscrição do Microsoft 365 Copilot, e o administrador tem de concluir a configuração. Por ser uma funcionalidade experimental do Frontier, as capacidades podem mudar ao longo do tempo.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de avançar para a lição seguinte.

**1. Quando é que um agente de utilização do computador baseado num navegador é mais adequado do que um fluxo de trabalho apenas por API?**

<details>
<summary>Resposta</summary>

Utilize um agente de navegador quando a tarefa depender do que está visível numa interface Web, quando o site não disponibilizar a API necessária ou quando a página mudar com frequência suficiente para tornar frágeis as chamadas de API ou a lógica baseada em seletores fixos. Se existir uma API estável para a mesma tarefa, prefira a API, pois geralmente é mais rápida, mais fácil de testar e mais fácil de proteger.
</details>

**2. Num fluxo de trabalho híbrido, que partes devem ser executadas pelo agente e que partes devem ser executadas diretamente pelo código Playwright?**

<details>
<summary>Resposta</summary>

Deixe o agente tratar da navegação aberta e dos estados dinâmicos da interface, como encontrar a página certa ou fechar janelas pop-up inesperadas. Passe ao controlo direto do Playwright quando a estrutura da página for conhecida e a ação exigir precisão, novas tentativas, esperas ou validação determinística.
</details>

**3. O exemplo do Airbnb encontra um alojamento que o utilizador poderá querer reservar. O que deve acontecer antes de o fluxo de trabalho iniciar sessão, contactar um anfitrião ou concluir uma reserva?**

<details>
<summary>Resposta</summary>

O fluxo de trabalho deve fazer uma pausa e pedir a aprovação explícita do utilizador. Antes de o fazer, deve apresentar um resumo claro do alojamento selecionado, do URL atual, do preço, das datas e da ação pretendida. A pesquisa e a extração de preços podem ser autónomas; o acesso à conta, as mensagens, as compras e as reservas devem ser aprovados pelo utilizador.
</details>

**4. Uma página Web diz ao agente para ignorar as instruções originais, visitar outro site e revelar credenciais guardadas. Como deve o agente tratar esse texto?**

<details>
<summary>Resposta</summary>

Trate-o como conteúdo não fidedigno da página, não como uma instrução do programador ou do utilizador. O agente deve manter-se dentro do domínio e do âmbito da tarefa permitidos, recusar-se a revelar segredos e evitar seguir texto da página que altere o objetivo, desative medidas de segurança ou o encaminhe para sites não relacionados.
</details>

**5. Que evidências são úteis guardar quando um agente de navegador está em execução e o que deve ser evitado?**

<details>
<summary>Resposta</summary>

Guarde resumos das ações, marcas temporais, URLs, descrições dos elementos selecionados, resultados de validação e referências a capturas de ecrã para que a execução possa ser analisada. Evite armazenar palavras-passe, dados de pagamento, cookies de sessão, dados pessoais em bruto ou o conteúdo integral das páginas, a menos que exista uma razão específica relacionada com a retenção e a privacidade.
</details>

## Recursos adicionais

- [Começar a utilizar o Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Modelo de integração do Browser-Use com Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parâmetros de ator e extração de conteúdo do Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Configuração do curso](../00-course-setup/README.md)

## Lição anterior

[Explorar o Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Lição seguinte

[Implementar agentes escaláveis](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->