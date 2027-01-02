# Guia de integração do servidor MCP

## Pré-requisitos
- Node.js instalado (versão 14 ou superior)
- gestor de pacotes npm
- Ambiente Python com as dependências necessárias

## Passos de configuração

1. **Instalar o pacote do servidor MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Iniciar o servidor MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   O servidor deverá iniciar e apresentar um URL de ligação.

3. **Verificar a ligação**
   - Procure o ícone da ficha (🔌) na interface Chainlit
   - Um número (1) deverá surgir junto ao ícone da ficha, indicando que a ligação foi estabelecida com êxito
   - A consola deverá apresentar: "GitHub plugin setup completed successfully" (juntamente com linhas de estado adicionais)

## Resolução de problemas

### Problemas comuns

1. **Conflito de portas**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solução: altere a porta utilizando:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemas de autenticação**
   - Certifique-se de que as credenciais do GitHub estão configuradas corretamente
   - Verifique se o ficheiro .env contém os tokens necessários
   - Verifique o acesso à API do GitHub

3. **Falha na ligação**
   - Confirme que o servidor está a ser executado na porta esperada
   - Verifique as definições da firewall
   - Verifique se o ambiente Python tem os pacotes necessários

## Verificação da ligação

O servidor MCP está corretamente ligado quando:
1. A consola apresenta "GitHub plugin setup completed successfully"
2. Os registos de ligação apresentam "✓ MCP Connection Status: Active"
3. Os comandos do GitHub funcionam na interface de chat

## Variáveis de ambiente

Necessárias no ficheiro .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testar a ligação

Envie esta mensagem de teste no chat:
```
Show me the repositories for username: [GitHub Username]
```
Uma resposta bem-sucedida apresentará informações sobre o repositório.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->