# 🔍 Explorando o Microsoft Agent Framework — agente básico (.NET)

## 📋 Objetivos de aprendizagem

Este exemplo explora os conceitos fundamentais do Microsoft Agent Framework por meio da implementação de um agente básico em .NET. Você aprenderá padrões fundamentais de agentes e entenderá como agentes inteligentes funcionam nos bastidores usando C# # e o ecossistema .NET.

### O que você vai descobrir

- 🏗️ **Arquitetura de agentes**: Entenda a estrutura básica de agentes de IA em .NET
- 🛠️ **Integração de ferramentas**: Como os agentes usam funções externas para ampliar seus recursos  
- 💬 **Fluxo de conversa**: Gerencie conversas com várias interações e o contexto usando o gerenciamento de sessões
- 🔧 **Padrões de configuração**: Práticas recomendadas para configurar e gerenciar agentes em .NET

## 🎯 Principais conceitos abordados

### Princípios do framework agêntico

- **Autonomia**: Como os agentes tomam decisões independentes usando abstrações de IA do .NET
- **Reatividade**: Resposta a mudanças no ambiente e às entradas do usuário
- **Proatividade**: Tomada de iniciativa com base em objetivos e contexto
- **Habilidade social**: Interação por meio de linguagem natural com sessões de agente

### Componentes técnicos

- **AIAgent**: Orquestração central do agente e gerenciamento de conversas (.NET)
- **Funções de ferramenta**: Ampliação dos recursos do agente com C# métodos e atributos
- **Integração com o Microsoft Foundry**: Uso de modelos de linguagem por meio da API Responses do Microsoft Foundry
- **Configuração segura**: Gerenciamento de endpoints com base no ambiente

## 🔧 Pilha tecnológica

### Tecnologias principais

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) integração
- Padrões do cliente Azure.AI.Projects
- Configuração baseada em variáveis do ambiente do processo

### Recursos do agente

- Compreensão e geração de linguagem natural
- Chamada de funções e uso de ferramentas com C# atributos
- Respostas sensíveis ao contexto com sessões de conversa
- Arquitetura extensível com padrões de injeção de dependência

## 📚 Comparação entre frameworks

Este exemplo demonstra a abordagem do Microsoft Agent Framework em comparação com outros frameworks agênticos:

| Recurso | Microsoft Agent Framework | Outros frameworks |
|---------|-------------------------|------------------|
| **Integração** | Ecossistema Microsoft nativo | Compatibilidade variada |
| **Simplicidade** | API clara e intuitiva | Configuração frequentemente complexa |
| **Extensibilidade** | Integração fácil de ferramentas | Dependente do framework |
| **Pronto para empresas** | Desenvolvido para produção | Varia conforme o framework |

## 🚀 Primeiros passos

Os agentes desta amostra são executados no processo. Eles chamam a API Responses do projeto para inferência de modelos; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos habilitam explicitamente esses diagnósticos.

### Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implantação de modelo compatível com Responses
- O [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — entre com `az login`

### Variáveis de ambiente necessárias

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

Ou usando a CLI do dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Veja [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para conferir o código completo.

## 🎓 Principais conclusões

1. **Arquitetura de agentes**: O Microsoft Agent Framework oferece uma abordagem clara e segura em termos de tipos para criar agentes de IA em .NET
2. **Integração de ferramentas**: Funções decoradas com `[Description]` atributos ficam disponíveis como ferramentas para o agente
3. **Contexto da conversa**: O gerenciamento de sessões permite conversas com várias interações e plena percepção do contexto
4. **Gerenciamento de configuração**: Variáveis de ambiente e gerenciamento seguro de credenciais seguem as práticas recomendadas do .NET
5. **API Responses do Microsoft Foundry**: O agente usa a API Responses do Microsoft Foundry por meio do SDK Azure.AI.Projects

## 🔗 Recursos adicionais

- [Documentação do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDKs do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicativos de arquivo único do .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->