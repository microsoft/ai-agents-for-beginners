# Guia de integração do servidor MCP

## Pré-requisitos
- Node.js instalado (versão 14 ou superior)
- gerenciador de pacotes npm
- Ambiente Python com as dependências necessárias

## Etapas de configuração

1. **Instale o pacote do servidor MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Inicie o servidor MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   O servidor deve iniciar e exibir uma URL de conexão.

3. **Verifique a conexão**
   - Procure o ícone de plugue (🔌) na sua interface do Chainlit
   - Um número (1) deve aparecer ao lado do ícone de plugue, indicando que a conexão foi bem-sucedida
   - O console deve exibir: "Configuração do plugin do GitHub concluída com sucesso" (junto com linhas de status adicionais)

## Solução de problemas

### Problemas comuns

1. **Conflito de porta**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solução: Altere a porta usando:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemas de autenticação**
   - Verifique se as credenciais do GitHub estão configuradas corretamente
   - Verifique se o arquivo .env contém os tokens necessários
   - Verifique o acesso à API do GitHub

3. **Falha na conexão**
   - Confirme se o servidor está em execução na porta esperada
   - Verifique as configurações do firewall
   - Verifique se o ambiente Python tem os pacotes necessários

## Verificação da conexão

Seu servidor MCP está conectado corretamente quando:
1. O console exibe "Configuração do plugin do GitHub concluída com sucesso"
2. Os logs de conexão exibem "✓ Status da conexão MCP: Ativa"
3. Os comandos do GitHub funcionam na interface de chat

## Variáveis de ambiente

Necessárias no arquivo .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testando a conexão

Envie esta mensagem de teste no chat:
```
Show me the repositories for username: [GitHub Username]
```
Uma resposta bem-sucedida exibirá informações do repositório.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->