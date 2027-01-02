# 🔍 RAG empresarial com Microsoft Foundry (.NET)

## 📋 Objetivos de aprendizagem

Use o Microsoft Agent Framework e um agente do Microsoft Foundry com versão definida para responder a uma pergunta sobre seguro de viagem com base no arquivo fornecido `document.md`.

- Carregue o documento e aguarde até que a indexação no armazenamento vetorial seja concluída.
- Forneça ao agente uma ferramenta File Search com escopo limitado a esse armazenamento.
- Peça uma resposta com citações. Experimente uma pergunta não relacionada para ver se o agente segue a instrução de recusá-la.
- Remova o arquivo carregado, o armazenamento e a versão do agente após o exercício.

## 🎯 Arquitetura de RAG empresarial

### Componentes empresariais principais
- **Microsoft Foundry**: Plataforma empresarial de IA gerenciada com segurança e conformidade
- **Agentes com versão definida**: Uma definição declarativa de agente do Foundry associa o File Search ao armazenamento vetorial desta execução
- **Gerenciamento do armazenamento vetorial**: Indexação e recuperação de documentos de nível empresarial
- **Integração de identidade**: Autenticação do Microsoft Entra ID e controle de acesso baseado em função

### Benefícios empresariais do .NET
- **Segurança de tipos**: Validação em tempo de compilação para operações de RAG e estruturas de dados
- **Desempenho assíncrono**: Processamento de documentos e operações de pesquisa sem bloqueio
- **Gerenciamento de memória**: Uso eficiente de recursos para grandes coleções de documentos
- **Padrões de integração**: Integração nativa com serviços do Azure por meio da injeção de dependência

## 🏗️ Arquitetura técnica

### Pipeline de RAG empresarial
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componentes principais do .NET
- **Azure.AI.Projects**: Crie um agente com versão definida e obtenha clientes de arquivos, armazenamento vetorial e Responses com escopo do projeto.
- **Azure.Identity**: Use `AzureCliCredential` depois de `az login`.
- **Microsoft Agent Framework**: Adapte o cliente Responses vinculado à versão para um `AIAgent` e faça a pergunta em um `AgentSession`.

## 🔧 Recursos e benefícios empresariais

As seções sobre segurança, escalabilidade e implantação descrevem considerações para ampliar este exemplo, não controles implementados pela demonstração.

### Segurança e conformidade
- **Integração com o Microsoft Entra ID**: Gerenciamento e autenticação de identidade empresarial
- **Acesso baseado em função**: Permissões detalhadas para acesso e operações com documentos
- **Proteção de dados**: Criptografia de documentos confidenciais em repouso e em trânsito
- **Registro de auditoria**: Rastreamento abrangente de atividades para atender aos requisitos de conformidade

### Desempenho e escalabilidade
- **Agrupamento de conexões**: Gerenciamento eficiente de conexões com serviços do Azure
- **Processamento assíncrono**: Operações sem bloqueio para cenários de alta taxa de transferência
- **Estratégias de cache**: Cache inteligente para documentos acessados com frequência
- **Balanceamento de carga**: Processamento distribuído para implantações em grande escala

### Gerenciamento e monitoramento
- **Verificações de integridade**: Monitoramento integrado dos componentes do sistema de RAG
- **Métricas de desempenho**: Análises detalhadas da qualidade da pesquisa e dos tempos de resposta
- **Tratamento de erros**: Gerenciamento abrangente de exceções com políticas de novas tentativas
- **Gerenciamento de configuração**: Configurações específicas do ambiente com validação

## ⚙️ Pré-requisitos e configuração

Execute a partir de `05-agentic-rag/code_samples` para que `document.md` seja resolvido. Use um kernel C# (.NET Interactive) para o notebook. Os pacotes do SDK com versões fixadas marcam alguns tipos de Responses e ferramentas como experimentais; os exemplos habilitam explicitamente o tratamento desses diagnósticos.

**Ambiente de desenvolvimento:**
- .NET 10 SDK ou superior
- Visual Studio com suporte ao .NET 10 ou VS Code com a extensão C# #
- Assinatura do Azure com acesso ao Microsoft Foundry

**Pacotes NuGet necessários:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ambiente e permissões:** Entre com `az login`. Sua identidade precisa da função **Foundry User** no projeto para criar a versão do agente e usar o File Search. Siga [Configuração do curso](../../00-course-setup/README.md) para verificar o acesso ao projeto. Defina essas variáveis de shell ou coloque-as em um arquivo `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

A implantação precisa oferecer suporte a Responses e File Search. O aplicativo carrega apenas o arquivo fornecido `document.md`, aguarda a indexação e, em seguida, consulta a versão que criou. Ele tenta excluir essa versão, o armazenamento vetorial e o arquivo carregado em `finally`. Se uma execução for interrompida, verifique se há itens restantes no projeto.

## 📊 Padrões de RAG empresarial

### Padrões de gerenciamento de documentos
- **Carregamento em lote**: Processamento eficiente de grandes coleções de documentos
- **Atualizações incrementais**: Adição e modificação de documentos em tempo real
- **Controle de versão**: Versionamento de documentos e acompanhamento de alterações
- **Gerenciamento de metadados**: Atributos e taxonomia avançados para documentos

### Padrões de pesquisa e recuperação
- **Pesquisa híbrida**: Combinação de pesquisa semântica e por palavras-chave para obter resultados ideais
- **Pesquisa facetada**: Filtragem e categorização multidimensionais
- **Ajuste de relevância**: Algoritmos de pontuação personalizados para necessidades específicas do domínio
- **Classificação de resultados**: Classificação avançada com integração de lógica de negócios

### Padrões de segurança
- **Segurança no nível do documento**: Controle de acesso detalhado por documento
- **Classificação de dados**: Rotulagem e proteção automáticas de sensibilidade
- **Trilhas de auditoria**: Registro abrangente de todas as operações de RAG
- **Proteção de privacidade**: Recursos de detecção e redação de informações de identificação pessoal (PII)

## 🔒 Recursos de segurança empresarial

### Autenticação e autorização
`AIProjectClient` usa sua identidade da CLI do Azure. As atribuições de função do projeto, e não as instruções no prompt, controlam quem pode criar agentes ou ler arquivos carregados.

### Proteção de dados
- **Criptografia**: Criptografia de ponta a ponta para documentos e índices de pesquisa
- **Controles de acesso**: Integração com o Microsoft Entra ID para permissões de usuários e grupos
- **Residência de dados**: Controles de localização geográfica de dados para conformidade
- **Backup e recuperação**: Recursos automatizados de backup e recuperação de desastres

## 📈 Otimização de desempenho

### Padrões de processamento assíncrono
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gerenciamento de memória
- **Processamento em fluxo**: Processe documentos grandes sem problemas de memória
- **Pool de recursos**: Reutilização eficiente de recursos dispendiosos
- **Coleta de lixo**: Padrões otimizados de alocação de memória
- **Gerenciamento de conexões**: Ciclo de vida adequado das conexões com serviços do Azure

### Estratégias de cache
- **Cache de consultas**: Armazene em cache pesquisas executadas com frequência
- **Cache de documentos**: Cache na memória para documentos acessados com frequência
- **Cache de índices**: Cache otimizado de índices vetoriais
- **Cache de resultados**: Cache inteligente de respostas geradas

## 📊 Casos de uso empresarial

### Gerenciamento do conhecimento
- **Wiki corporativa**: Pesquisa inteligente em bases de conhecimento da empresa
- **Políticas e procedimentos**: Orientação automatizada sobre conformidade e procedimentos
- **Materiais de treinamento**: Assistência inteligente para aprendizagem e desenvolvimento
- **Bancos de dados de pesquisa**: Sistemas de análise de artigos acadêmicos e de pesquisa

### Suporte ao cliente
- **Base de conhecimento de suporte**: Respostas automatizadas para o atendimento ao cliente
- **Documentação do produto**: Recuperação inteligente de informações sobre produtos
- **Guias de solução de problemas**: Assistência contextual para resolução de problemas
- **Sistemas de perguntas frequentes**: Geração dinâmica de perguntas frequentes a partir de coleções de documentos

### Conformidade regulatória
- **Análise de documentos jurídicos**: Inteligência aplicada a contratos e documentos jurídicos
- **Monitoramento de conformidade**: Verificação automatizada de conformidade regulatória
- **Avaliação de riscos**: Análise e relatórios de riscos com base em documentos
- **Suporte a auditorias**: Descoberta inteligente de documentos para auditorias

## 🚀 Implantação em produção

### Monitoramento e observabilidade
- **Application Insights**: Telemetria detalhada e monitoramento de desempenho
- **Métricas personalizadas**: Acompanhamento e alertas de KPIs específicos do negócio
- **Rastreamento distribuído**: Rastreamento de ponta a ponta de solicitações entre serviços
- **Painéis de integridade**: Visualização em tempo real da integridade e do desempenho do sistema

### Escalabilidade e confiabilidade
- **Dimensionamento automático**: Dimensionamento automático com base na carga e nas métricas de desempenho
- **Alta disponibilidade**: Implantação em várias regiões com recursos de failover
- **Teste de carga**: Validação de desempenho sob condições de carga empresarial
- **Recuperação de desastres**: Procedimentos automatizados de backup e recuperação

Pronto para criar sistemas de RAG de nível empresarial capazes de processar documentos confidenciais em grande escala? Vamos projetar sistemas inteligentes de conhecimento para empresas! 🏢📖✨

## Implementação do código

[Versão para notebook](./05-dotnet-agent-framework.ipynb) · [Aplicativo baseado em arquivos](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Para executar o exemplo:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ou use `dotnet run` diretamente:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

O código demonstra:

1. **Instalação de pacotes**: Instalação dos pacotes NuGet necessários para o Azure AI Agents
2. **Configuração do ambiente**: Carregamento das configurações do endpoint e do modelo do Microsoft Foundry
3. **Carregamento de documentos**: Carregamento de um documento para processamento de RAG
4. **Criação do armazenamento vetorial**: Criação de um armazenamento vetorial para pesquisa semântica
5. **Configuração do agente**: Configuração de um agente de IA com recursos de pesquisa de arquivos
6. **Execução de consultas**: Execução de consultas no documento carregado

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->