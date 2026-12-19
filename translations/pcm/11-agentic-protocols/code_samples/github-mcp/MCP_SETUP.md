# Guide on How to Integrate MCP Server

## Wetin You Need Before You Start
- Make Node.js dey installed (version 14 or higher)
- npm package manager
- Python environment wey get the dependencies wey you need

## Steps to Set Am Up

1. **Install MCP Server Package**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Start MCP Server**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   The server suppose start and show connection URL.

3. **Check Say Connection Dey Work**
   - Find the plug icon (🔌) for your Chainlit interface
   - One number (1) suppose show beside the plug icon to show say connection don work
   - The console suppose show: "GitHub plugin setup completed successfully" (plus other status lines)

## How to Fix Problems

### Common Problems

1. **Port Conflict**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solution: Change the port with:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Authentication Problems**
   - Make sure say GitHub credentials don set up well
   - Check say the .env file get the tokens wey you need
   - Check say GitHub API access dey work

3. **Connection No Work**
   - Make sure say server dey run for the port wey you expect
   - Check firewall settings
   - Check say Python environment get the packages wey you need

## How to Check Connection

Your MCP server don connect well when:
1. Console show "GitHub plugin setup completed successfully"
2. Connection logs show "✓ MCP Connection Status: Active"
3. GitHub commands dey work for chat interface

## Environment Variables

Wey you need for your .env file:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Test Connection

Send this test message for chat:
```
Show me the repositories for username: [GitHub Username]
```
If e work, the response go show repository information.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->