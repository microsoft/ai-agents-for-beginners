# 🤝 Sistemas empresariais de fluxos de trabalho multiagente (.NET)

## 📋 Objetivos de aprendizagem

Este bloco de notas demonstra como criar sistemas multiagente sofisticados, de nível empresarial, utilizando o Microsoft Agent Framework em .NET com a (Responses API)do Microsoft Foundry. Irá aprender a orquestrar vários agentes especializados que trabalham em conjunto através de fluxos de trabalho estruturados, aproveitando as funcionalidades empresariais do .NET para criar soluções prontas para produção.

**Funcionalidades multiagente empresariais que irá criar:**
- 👥 **Colaboração entre agentes**: Coordenação de agentes com segurança de tipos e validação em tempo de compilação
- 🔄 **Orquestração de fluxos de trabalho**: Definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET
- 🎭 **Especialização de funções**: Personalidades e domínios de especialização de agentes com tipagem forte
- 🏢 **Integração empresarial**: Padrões prontos para produção, com monitorização e tratamento de erros

## ⚙️ Pré-requisitos e configuração

Os agentes deste exemplo são executados no mesmo processo. Invocam a Responses API do projeto para inferência do modelo; não são versões de agentes registadas no Foundry. Alguns tipos de Responses e de ferramentas dos pacotes SDK fixados são experimentais; os exemplos ativam explicitamente os diagnósticos correspondentes.

**Ambiente de desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte para .NET 10 ou VS Code com a extensão C# instalada
- Projeto do Microsoft Foundry com uma implementação de modelo compatível com Responses; inicie sessão com `az login`

**Pacotes NuGet necessários:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuração do ambiente** (variáveis de shell ou um ficheiro .env não rastreado `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemplo de código

O código completo e funcional desta lição está disponível no ficheiro C# correspondente: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para executar o exemplo:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ou utilizando a CLI do .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## O que este exemplo demonstra

Este sistema de fluxo de trabalho multiagente cria um serviço de recomendações de viagem e alojamento, com dois agentes especializados:

1. **Agente de receção**: Um agente de viagens que fornece recomendações de atividades e locais
2. **Agente de concierge**: Analisa as recomendações para garantir experiências autênticas e não turísticas

Os agentes trabalham em conjunto num fluxo de trabalho em que:
- O agente de receção recebe o pedido de viagem inicial
- O agente de concierge analisa e aperfeiçoa a recomendação
- O fluxo de trabalho transmite respostas em tempo real

## Conceitos-chave

### Coordenação de agentes
O exemplo demonstra a coordenação de agentes com segurança de tipos, utilizando o Microsoft Agent Framework e validação em tempo de compilação.

### Orquestração de fluxos de trabalho
Utiliza a definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET para ligar vários agentes num pipeline.

### Respostas em fluxo contínuo
Implementa a transmissão em fluxo contínuo, em tempo real, das respostas dos agentes, utilizando enumeráveis assíncronos e uma arquitetura orientada por eventos.

### Integração empresarial
Apresenta padrões prontos para produção, incluindo:
- Configuração de variáveis de ambiente
- Gestão segura de credenciais
- Tratamento de erros
- Processamento assíncrono de eventos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->