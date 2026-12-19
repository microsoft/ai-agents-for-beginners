---
name: testing-course-samples
---
# 测试课程示例

验证课程笔记本和代码示例能否在实时的
Microsoft Foundry / Azure OpenAI 环境中运行。仓库提供了一个运行器，位于
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) 它
会以无头方式执行每个 Python 笔记本，并输出通过/失败矩阵。

## 适用场景
- “验证所有笔记本 / 示例是否能在我的 Azure 订阅中运行。”
- “升级软件包或更改模型后，对课程进行冒烟测试。”
- “哪些课程仍能通过 / 实时测试，哪些会失败？”

请 <strong>勿</strong> 将其用于 AI Smoke Test GitHub Action (该操作用于验证 <em>已部署的</em>
托管代理——请参阅 [`tests/README.md`](../../../tests/README.md))。此技能
会在本地运行笔记本。

## 前提条件 (先检查)
在启动 Python 或安装依赖项之前，请检查运行器以及你计划执行的每个笔记本的
内容。使用 `-List` 可预览选择结果，
而无需启动 Python。请勿在包含凭据的环境中执行未经审查的 PR 分支或被篡改的克隆
副本。

1. **Python 3.12+** 以及课程依赖项： `python -m pip install -r requirements.txt`
   以及执行器： `python -m pip install nbconvert ipykernel`.
2. **`.env` 位于仓库根目录** (从以下位置复制 [`.env.example`](../../../../../.env.example)) 至少包含：
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry 项目终结点
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 一个未弃用的部署 (例如 `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) 以及 `AZURE_OPENAI_DEPLOYMENT`
     适用于直接调用 Azure OpenAI 的课程 (课程 06、02-azure-openai、14 handoff/human-loop).
3. **`az login`** 已完成 — 示例使用以下方式进行身份验证： `AzureCliCredential` (Entra ID，无密钥).
4. 确认模型部署存在：
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## 运行验证
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
如果缺少 `-TrustSelectedNotebooks` 和选择条件，执行将安全中止
(`-Filter`, `-Only`，或者 `-All`). `-All` 不能与选择筛选器结合使用。
筛选器只是便捷的选择器，并非安全边界；宽泛的通配符可能会
包含新添加的笔记本。请检查所选内容，而不只是文件名。

信任确认 <strong>并非沙盒</strong>, 签名检查，也不能保证
笔记本是安全的。笔记本代码会以你的用户权限运行，并可访问
可读取的文件， (包括 `.env`)、继承的环境变量、网络
资源以及可用的 Azure 凭据。笔记本已纳入版本控制或 Git 工作区干净
并不能证明内容可信。恶意篡改的运行器可以移除自身的安全门。
如果需要检查或执行真正不可信的代码，请使用可信的运行器，并另外强制实施不含凭据或
敏感挂载的隔离环境。

脚本会写入已执行的副本、每个笔记本的日志以及 `results.json` 到
`$env:TEMP\aiab-nbval` 并以失败数作为退出码。

暂时性故障 (共享订阅的 HTTP 429 速率限制、偶发的
`AzureCliCredential` 令牌故障或超时) 都会自动重试
(`-Retries`，默认重试 2 次，采用 `-RetryDelaySeconds` 退避策略，默认间隔 20)。如果某个
模型部署频繁触发 429，请检查订阅的 GlobalStandard
TPM 配额 (`az cognitiveservices usage list -l <region>`) ——提高单个
部署的容量并不能解决 <em>订阅</em> 配额耗尽的问题。

## 解读结果
- `PASS` — 笔记本已端到端运行，且单元格没有错误。
- `FAIL` — 显示首 `*Error` / `*Exception` 行；打开输出目录中对应的
  `log_*.txt` 即可查看完整回溯。
- 单个笔记本的失败会受以下设置限制： `-Timeout` (每个单元格的超时，)因此卡住的
  human-in-the-loop 单元格会显示为 `StdinNotImplementedError` ，而不会一直挂起。

## 需要额外资源的课程 (缺少这些资源时预期会失败)
| 课程 | 额外要求 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`，密钥) — 提供内存回退路径 |
| 11 MCP / GitHub | GitHub MCP 服务器 + PAT |
| 13 memory (cognee) | `cognee` 已配置模型提供程序 |
| 15 browser-use | 已安装 Playwright 浏览器 (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local 运行时 + 已下载的 Qwen 模型 (在设备本地运行，无需云端) |
| `*-dotnet-*` 笔记本 | .NET Interactive 内核 (默认排除；使用 `-IncludeDotnet`) |

## 报告结果
按课程分组，将结果汇总为通过/失败表格。将确切的回归问题
(代码/或配置错误) 与环境缺失问题区分开来， (例如缺少 Search、/Foundry Local、/PAT，),
并为每个实际故障注明失败的 `log_*.txt` 项。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->