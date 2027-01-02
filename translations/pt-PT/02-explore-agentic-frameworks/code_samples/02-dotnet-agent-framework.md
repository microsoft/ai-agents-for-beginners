# 🔍 Explorar o Microsoft Agent Framework — agente básico (.NET)

## 📋 Objetivos de aprendizagem

Este exemplo explora os conceitos fundamentais do Microsoft Agent Framework através da implementação de um agente básico em .NET. Irá aprender padrões agênticos essenciais e compreender como os agentes inteligentes funcionam internamente, utilizando C# e o ecossistema .NET.

### O que irá descobrir

- 🏗️ **Arquitetura do agente**: Compreender a estrutura básica dos agentes de IA em .NET
- 🛠️ **Integração de ferramentas**: Como os agentes utilizam funções externas para expandir as suas capacidades  
- 💬 **Fluxo da conversa**: Gerir conversas com várias interações e o contexto através da gestão de sessões
- 🔧 **Padrões de configuração**: Práticas recomendadas para configurar e gerir agentes em .NET

## 🎯 Conceitos principais abordados

### Princípios das estruturas agênticas

- **Autonomia**: Como os agentes tomam decisões independentes utilizando abstrações de IA do .NET
- **Reatividade**: Responder a alterações no ambiente e às entradas dos utilizadores
- **Proatividade**: Tomar a iniciativa com base nos objetivos e no contexto
- **Capacidade social**: Interagir em linguagem natural através de sessões de agente

### Componentes técnicos

- **AIAgent**: Orquestração central do agente e gestão de conversas (.NET)
- **Funções de ferramentas**: Expandir as capacidades dos agentes com C# métodos e atributos
- **Integração com o Microsoft Foundry**: Aproveitar modelos de linguagem através da API Responses do Microsoft Foundry
- **Configuração segura**: Gestão de pontos finais baseada no ambiente

## 🔧 Pilha tecnológica

### Tecnologias principais

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) integração
- Padrões do cliente Azure.AI.Projects
- Configuração baseada nas variáveis de ambiente do processo

### Capacidades do agente

- Compreensão e geração de linguagem natural
- Invocação de funções e utilização de ferramentas com C# atributos
- Respostas sensíveis ao contexto com sessões de conversa
- Arquitetura extensível com padrões de injeção de dependências

## 📚 Comparação de estruturas

Este exemplo demonstra a abordagem do Microsoft Agent Framework em comparação com outras estruturas agênticas:

| Funcionalidade | Microsoft Agent Framework | Outras estruturas |
|---------|-------------------------|------------------|
| **Integração** | Ecossistema Microsoft nativo | Compatibilidade variável |
| **Simplicidade** | API simples e intuitiva | Configuração frequentemente complexa |
| **Extensibilidade** | Integração fácil de ferramentas | Dependente da estrutura |
| **Pronto para empresas** | Concebido para produção | Varia consoante a estrutura |

## 🚀 Começar

Os agentes deste exemplo são executados no processo. Chamam a API Responses do projeto para inferência do modelo; não são versões de agente registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos Responses e de ferramentas como experimentais; os exemplos aceitam explicitamente esses diagnósticos.

### Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [subscrição do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implementação de modelo compatível com Responses
- A [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — inicie sessão com `az login`

### Variáveis de ambiente obrigatórias

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Código de exemplo

Para executar o exemplo de código,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ou utilizando a CLI dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consulte [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para ver o código completo.

## 🎓 Principais conclusões

1. **Arquitetura do agente**: O Microsoft Agent Framework oferece uma abordagem simples e segura em termos de tipos para criar agentes de IA em .NET
2. **Integração de ferramentas**: As funções decoradas com `[Description]` atributos ficam disponíveis como ferramentas para o agente
3. **Contexto da conversa**: A gestão de sessões permite conversas com várias interações e consciência total do contexto
4. **Gestão da configuração**: As variáveis de ambiente e a gestão segura das credenciais seguem as práticas recomendadas do .NET
5. **API Responses do Microsoft Foundry**: O agente utiliza a API Responses do Microsoft Foundry através do SDK Azure.AI.Projects

## 🔗 Recursos adicionais

- [Documentação do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDKs do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicações .NET de ficheiro único](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->