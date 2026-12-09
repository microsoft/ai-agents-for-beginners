# 🤝 Sistemas Empresariais de Fluxos de Trabalho Multiagente (.NET)

## 📋 Objetivos de Aprendizagem

Este caderno demonstra como criar sistemas multiagente sofisticados e de nível empresarial utilizando o Microsoft Agent Framework em .NET com o Microsoft Foundry (Responses API). Vai aprender a orquestrar vários agentes especializados que trabalham em conjunto através de fluxos de trabalho estruturados, tirando partido das funcionalidades empresariais do .NET para criar soluções prontas para produção.

**Capacidades Multiagente Empresariais que Vai Criar:**
- 👥 **Colaboração entre Agentes**: Coordenação de agentes com segurança de tipos e validação em tempo de compilação
- 🔄 **Orquestração de Fluxos de Trabalho**: Definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET
- 🎭 **Especialização de Funções**: Personalidades e domínios de especialização de agentes fortemente tipados
- 🏢 **Integração Empresarial**: Padrões prontos para produção com monitorização e tratamento de erros

## ⚙️ Pré-requisitos e Configuração

Os agentes deste exemplo são executados no processo. Chamam a API Responses do projeto para a inferência do modelo; não são versões de agentes registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos de Responses e ferramentas como experimentais; os exemplos ativam explicitamente os diagnósticos correspondentes.

**Ambiente de Desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte para .NET 10 ou VS Code com a extensão C#
- Projeto Microsoft Foundry com uma implementação de modelo compatível com Responses; inicie sessão com `az login`

**Pacotes NuGet Necessários:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuração do ambiente** (variáveis da shell ou um ficheiro `.env` não acompanhado pelo controlo de versões):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemplo de Código

O código completo e funcional desta lição está disponível no ficheiro C# que a acompanha: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

## O que Este Exemplo Demonstra

Este sistema de fluxo de trabalho multiagente cria um serviço de recomendações de viagens e hotéis com dois agentes especializados:

1. **Agente FrontDesk**: Um agente de viagens que fornece recomendações de atividades e locais
2. **Agente Concierge**: Analisa as recomendações para garantir experiências autênticas e não turísticas

Os agentes trabalham em conjunto num fluxo de trabalho em que:
- O agente FrontDesk recebe o pedido de viagem inicial
- O agente Concierge analisa e aperfeiçoa a recomendação
- O fluxo de trabalho transmite respostas em tempo real

## Conceitos-Chave

### Coordenação de Agentes
O exemplo demonstra a coordenação de agentes com segurança de tipos utilizando o Microsoft Agent Framework e validação em tempo de compilação.

### Orquestração de Fluxos de Trabalho
Utiliza a definição declarativa de fluxos de trabalho com os padrões assíncronos do .NET para ligar vários agentes num pipeline.

### Respostas em Fluxo
Implementa a transmissão em tempo real das respostas dos agentes utilizando enumeráveis assíncronos e uma arquitetura orientada a eventos.

### Integração Empresarial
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