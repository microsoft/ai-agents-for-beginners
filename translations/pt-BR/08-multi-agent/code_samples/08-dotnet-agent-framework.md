# 🤝 Sistemas empresariais de fluxo de trabalho multiagente (.NET)

## 📋 Objetivos de aprendizagem

Este notebook demonstra como criar sistemas multiagente sofisticados de nível empresarial usando o Microsoft Agent Framework no .NET com o Microsoft Foundry (Responses API). Você aprenderá a orquestrar vários agentes especializados que trabalham juntos por meio de fluxos de trabalho estruturados, aproveitando os recursos empresariais do .NET para soluções prontas para produção.

**Recursos multiagente empresariais que você vai criar:**
- 👥 **Colaboração entre agentes**: Coordenação de agentes com segurança de tipos e validação em tempo de compilação
- 🔄 **Orquestração de fluxo de trabalho**: Definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET
- 🎭 **Especialização de funções**: Personalidades e áreas de especialização de agentes fortemente tipadas
- 🏢 **Integração empresarial**: Padrões prontos para produção com monitoramento e tratamento de erros

## ⚙️ Pré-requisitos e configuração

Os agentes deste exemplo são executados no processo. Eles chamam a API Responses do projeto para inferência de modelos; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados indicam alguns tipos de Responses e ferramentas como experimentais; os exemplos habilitam explicitamente o uso desses diagnósticos.

**Ambiente de desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte ao .NET 10 ou VS Code com a extensão C#
- Projeto do Microsoft Foundry com uma implantação de modelo compatível com Responses; entre com `az login`

**Pacotes NuGet necessários:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuração do ambiente** (variáveis do shell ou um arquivo `.env` não rastreado):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemplo de código

O código completo e funcional desta lição está disponível no arquivo C# que a acompanha: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para executar o exemplo:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ou usando a CLI do .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## O que este exemplo demonstra

Este sistema de fluxo de trabalho multiagente cria um serviço de recomendações de viagens e hotéis com dois agentes especializados:

1. **Agente FrontDesk**: Um agente de viagens que fornece recomendações de atividades e locais
2. **Agente Concierge**: Analisa as recomendações para garantir experiências autênticas e não turísticas

Os agentes trabalham juntos em um fluxo de trabalho no qual:
- O agente FrontDesk recebe a solicitação inicial de viagem
- O agente Concierge analisa e aprimora a recomendação
- O fluxo de trabalho transmite respostas em tempo real

## Conceitos principais

### Coordenação de agentes
O exemplo demonstra a coordenação de agentes com segurança de tipos usando o Microsoft Agent Framework e validação em tempo de compilação.

### Orquestração de fluxo de trabalho
Usa a definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET para conectar vários agentes em um pipeline.

### Respostas em streaming
Implementa o streaming de respostas dos agentes em tempo real usando enumeráveis assíncronos e uma arquitetura orientada a eventos.

### Integração empresarial
Apresenta padrões prontos para produção, incluindo:
- Configuração de variáveis de ambiente
- Gerenciamento seguro de credenciais
- Tratamento de erros
- Processamento assíncrono de eventos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->