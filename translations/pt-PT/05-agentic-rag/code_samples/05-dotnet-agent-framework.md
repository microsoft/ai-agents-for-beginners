# 🔍 RAG empresarial com Microsoft Foundry (.NET)

## 📋 Objetivos de aprendizagem

Utilize o Microsoft Agent Framework e um agente versionado do Microsoft Foundry para responder a uma pergunta sobre seguros de viagem com base no `document.md` fornecido.

- Carregue o documento e aguarde até que a indexação num arquivo vetorial esteja concluída.
- Atribua ao agente uma ferramenta File Search com âmbito limitado a esse arquivo.
- Peça uma resposta com citações. Experimente uma pergunta não relacionada para verificar se o agente segue a instrução para recusar.
- Remova o ficheiro carregado, o arquivo e a versão do agente após o exercício.

## 🎯 Arquitetura de RAG empresarial

### Componentes empresariais principais
- **Microsoft Foundry**: Plataforma de IA empresarial gerida com segurança e conformidade
- **Agentes versionados**: Uma definição declarativa de agente do Foundry associa o File Search ao arquivo vetorial desta execução
- **Gestão de arquivos vetoriais**: Indexação e recuperação de documentos de nível empresarial
- **Integração de identidade**: Autenticação com Microsoft Entra ID e controlo de acesso baseado em funções

### Vantagens empresariais do .NET
- **Segurança de tipos**: Validação em tempo de compilação para operações RAG e estruturas de dados
- **Desempenho assíncrono**: Processamento de documentos e operações de pesquisa sem bloqueios
- **Gestão de memória**: Utilização eficiente de recursos para grandes coleções de documentos
- **Padrões de integração**: Integração nativa com serviços do Azure através de injeção de dependências

## 🏗️ Arquitetura técnica

### Pipeline de RAG empresarial
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componentes principais do .NET
- **Azure.AI.Projects**: Crie um agente versionado e obtenha clientes de ficheiros, arquivos vetoriais e Responses com âmbito de projeto.
- **Azure.Identity**: Utilize `AzureCliCredential` depois de `az login`.
- **Microsoft Agent Framework**: Adapte o cliente Responses associado à versão a um `AIAgent` e faça a pergunta num `AgentSession`.

## 🔧 Funcionalidades e vantagens empresariais

As secções sobre segurança, escalabilidade e implementação descrevem aspetos a considerar para expandir este exemplo, e não controlos implementados pela demonstração.

### Segurança e conformidade
- **Integração com Microsoft Entra ID**: Gestão de identidade e autenticação empresarial
- **Acesso baseado em funções**: Permissões granulares para acesso a documentos e operações
- **Proteção de dados**: Encriptação de documentos sensíveis em repouso e em trânsito
- **Registo de auditoria**: Acompanhamento abrangente da atividade para cumprir os requisitos de conformidade

### Desempenho e escalabilidade
- **Agrupamento de ligações**: Gestão eficiente das ligações aos serviços do Azure
- **Processamento assíncrono**: Operações sem bloqueios para cenários de elevado débito
- **Estratégias de colocação em cache**: Cache inteligente para documentos acedidos frequentemente
- **Balanceamento de carga**: Processamento distribuído para implementações de grande escala

### Gestão e monitorização
- **Verificações de estado**: Monitorização integrada dos componentes do sistema RAG
- **Métricas de desempenho**: Análise detalhada da qualidade das pesquisas e dos tempos de resposta
- **Gestão de erros**: Gestão abrangente de exceções com políticas de repetição
- **Gestão de configuração**: Definições específicas do ambiente com validação

## ⚙️ Pré-requisitos e configuração

Execute a partir de `05-agentic-rag/code_samples` para que `document.md` seja resolvido. Utilize um kernel C# (.NET Interactive) para o notebook. Os pacotes SDK fixados assinalam alguns tipos de Responses e de ferramentas como experimentais; os exemplos permitem explicitamente esses diagnósticos.

**Ambiente de desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte para .NET 10 ou VS Code com a extensão C#
- Subscrição do Azure com acesso ao Microsoft Foundry

**Pacotes NuGet necessários:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ambiente e permissões:** Inicie sessão com `az login`. A sua identidade precisa da função **Foundry User** no projeto para criar a versão do agente e utilizar o File Search. Siga [Configuração do curso](../../00-course-setup/README.md) para verificar o acesso ao projeto. Defina estas variáveis de shell ou coloque-as num ficheiro `.env` não controlado pelo controlo de versões:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

A implementação tem de suportar Responses e File Search. A aplicação carrega apenas o `document.md` fornecido, aguarda pela indexação e, em seguida, consulta a versão que criou. Tenta eliminar essa versão, o arquivo vetorial e o ficheiro carregado em `finally`. Se uma execução for interrompida, verifique se existem elementos residuais no projeto.

## 📊 Padrões de RAG empresarial

### Padrões de gestão de documentos
- **Carregamento em massa**: Processamento eficiente de grandes coleções de documentos
- **Atualizações incrementais**: Adição e modificação de documentos em tempo real
- **Controlo de versões**: Versionamento de documentos e acompanhamento de alterações
- **Gestão de metadados**: Atributos e taxonomia de documentos abrangentes

### Padrões de pesquisa e recuperação
- **Pesquisa híbrida**: Combinação de pesquisa semântica e por palavras-chave para obter resultados ideais
- **Pesquisa facetada**: Filtragem e categorização multidimensionais
- **Ajuste de relevância**: Algoritmos de classificação personalizados para necessidades específicas do domínio
- **Ordenação de resultados**: Ordenação avançada com integração da lógica empresarial

### Padrões de segurança
- **Segurança ao nível do documento**: Controlo de acesso granular por documento
- **Classificação de dados**: Identificação automática do nível de sensibilidade e proteção
- **Registos de auditoria**: Registo abrangente de todas as operações RAG
- **Proteção da privacidade**: Funcionalidades de deteção e ocultação de informações de identificação pessoal

## 🔒 Funcionalidades de segurança empresarial

### Autenticação e autorização
`AIProjectClient` utiliza a sua identidade da CLI do Azure. As atribuições de funções do projeto, e não as instruções no pedido, determinam quem pode criar agentes ou ler ficheiros carregados.

### Proteção de dados
- **Encriptação**: Encriptação ponto a ponto de documentos e índices de pesquisa
- **Controlos de acesso**: Integração com o Microsoft Entra ID para permissões de utilizadores e grupos
- **Residência dos dados**: Controlos da localização geográfica dos dados para conformidade
- **Cópia de segurança e recuperação**: Funcionalidades automatizadas de cópia de segurança e recuperação após desastre

## 📈 Otimização do desempenho

### Padrões de processamento assíncrono
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestão de memória
- **Processamento em fluxo**: Processamento de documentos grandes sem problemas de memória
- **Agrupamento de recursos**: Reutilização eficiente de recursos dispendiosos
- **Recolha de lixo**: Padrões otimizados de alocação de memória
- **Gestão de ligações**: Gestão adequada do ciclo de vida das ligações aos serviços do Azure

### Estratégias de colocação em cache
- **Cache de consultas**: Colocação em cache de pesquisas executadas frequentemente
- **Cache de documentos**: Cache em memória para documentos acedidos frequentemente
- **Cache de índices**: Cache otimizada de índices vetoriais
- **Cache de resultados**: Colocação inteligente em cache das respostas geradas

## 📊 Casos de utilização empresariais

### Gestão do conhecimento
- **Wiki empresarial**: Pesquisa inteligente em bases de conhecimento da empresa
- **Políticas e procedimentos**: Orientação automatizada sobre conformidade e procedimentos
- **Materiais de formação**: Apoio inteligente à aprendizagem e ao desenvolvimento
- **Bases de dados de investigação**: Sistemas de análise de artigos académicos e de investigação

### Apoio ao cliente
- **Base de conhecimento de suporte**: Respostas automatizadas do serviço de apoio ao cliente
- **Documentação de produtos**: Recuperação inteligente de informações sobre produtos
- **Guias de resolução de problemas**: Assistência contextual para resolução de problemas
- **Sistemas de perguntas frequentes**: Geração dinâmica de perguntas frequentes a partir de coleções de documentos

### Conformidade regulamentar
- **Análise de documentos jurídicos**: Análise inteligente de contratos e documentos jurídicos
- **Monitorização da conformidade**: Verificação automatizada da conformidade regulamentar
- **Avaliação de riscos**: Análise e elaboração de relatórios de risco com base em documentos
- **Apoio à auditoria**: Descoberta inteligente de documentos para auditorias

## 🚀 Implementação em produção

### Monitorização e observabilidade
- **Application Insights**: Telemetria detalhada e monitorização do desempenho
- **Métricas personalizadas**: Acompanhamento e alertas de KPI específicos da empresa
- **Rastreio distribuído**: Acompanhamento de pedidos de ponta a ponta entre serviços
- **Painéis de estado**: Visualização em tempo real do estado e desempenho do sistema

### Escalabilidade e fiabilidade
- **Dimensionamento automático**: Dimensionamento automático com base na carga e nas métricas de desempenho
- **Elevada disponibilidade**: Implementação em várias regiões com capacidades de ativação pós-falha
- **Testes de carga**: Validação do desempenho em condições de carga empresarial
- **Recuperação após desastre**: Procedimentos automatizados de cópia de segurança e recuperação

Pronto para criar sistemas RAG de nível empresarial capazes de processar documentos sensíveis em grande escala? Vamos conceber sistemas inteligentes de gestão do conhecimento para empresas! 🏢📖✨

## Implementação do código

[Edição para notebook](./05-dotnet-agent-framework.ipynb) · [Aplicação baseada em ficheiros](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Para executar o exemplo:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ou utilize diretamente `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

O código demonstra:

1. **Instalação de pacotes**: Instalação dos pacotes NuGet necessários para o Azure AI Agents
2. **Configuração do ambiente**: Carregamento do ponto final do Microsoft Foundry e das definições do modelo
3. **Carregamento de documentos**: Carregamento de um documento para processamento RAG
4. **Criação de um arquivo vetorial**: Criação de um arquivo vetorial para pesquisa semântica
5. **Configuração do agente**: Configuração de um agente de IA com capacidades de pesquisa de ficheiros
6. **Execução de consultas**: Execução de consultas sobre o documento carregado

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->