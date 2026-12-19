# MCP 服务器集成指南

## 前置条件
- 已安装 Node.js (14 或更高版本)
- npm 包管理器
- 配备所需依赖项的 Python 环境

## 设置步骤

1. **安装 MCP 服务器包**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **启动 MCP 服务器**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   服务器应启动并显示连接 URL。

3. <strong>验证连接</strong>
   - 查找插头图标 (🔌) 在你的 Chainlit 界面中
   - 一个数字 (1) 应显示在插头图标旁边，表示连接成功
   - 控制台应显示：“GitHub plugin setup completed successfully” (以及其他状态行)

## 故障排除

### 常见问题

1. <strong>端口冲突</strong>
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   解决方法：使用以下方式更改端口：
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. <strong>身份验证问题</strong>
   - 确保已正确配置 GitHub 凭据
   - 检查 .env 文件是否包含所需令牌
   - 验证 GitHub API 访问权限

3. <strong>连接失败</strong>
   - 确认服务器正在预期端口上运行
   - 检查防火墙设置
   - 验证 Python 环境已安装所需的软件包

## 连接验证

满足以下条件时，MCP 服务器即已正确连接：
1. 控制台显示“GitHub plugin setup completed successfully”
2. 连接日志显示“✓ MCP Connection Status: Active”
3. GitHub 命令可在聊天界面中正常使用

## 环境变量

.env 文件中需要包含：
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## 测试连接

在聊天中发送以下测试消息：
```
Show me the repositories for username: [GitHub Username]
```
成功响应将显示仓库信息。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->