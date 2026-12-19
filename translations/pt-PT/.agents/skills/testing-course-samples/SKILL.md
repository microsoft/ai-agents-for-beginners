---
name: testing-course-samples
description: Utilizar quando for solicitado validar, testar, fazer um teste rápido
  ou executar o notebook e os exemplos de código do curso com uma configuração ativa
  do Microsoft Foundry / Azure OpenAI. Abrange a configuração do ambiente (.env, az
  login, pacotes), o executor scripts/validate-notebooks.ps1, a interpretação dos
  resultados PASS/FAIL e as lições que precisam de recursos adicionais (Azure AI Search,
  GitHub MCP, Foundry Local, Playwright).
---
# Testar os exemplos do curso

Validar que os blocos de notas das aulas e os exemplos de código são executados com uma configuração ativa do
Microsoft Foundry / Azure OpenAI. O repositório inclui um executor em
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) que
executa todos os blocos de notas Python sem interface gráfica e apresenta uma matriz PASS/FAIL.

## Quando utilizar
- "Validar todos os blocos de notas e / exemplos com a minha subscrição do Azure."
- "Testar rapidamente o curso após atualizar os pacotes ou alterar os modelos."
- "Que aulas ainda passam / ou falham em produção?"

Não **utilize** isto para a ação do GitHub AI Smoke Test (que valida *implementados*
agentes alojados — consulte [`tests/README.md`](../../../tests/README.md)). Esta competência
executa os blocos de notas localmente.

## Pré-requisitos (verificar primeiro)
Antes de iniciar o Python ou instalar dependências, reveja o executor e o
conteúdo de cada bloco de notas que tenciona executar. Utilize `-List` para pré-visualizar a seleção
sem iniciar o Python. Não execute branches de PR não revistas nem clones adulterados
num ambiente com credenciais.

1. **Python 3.12+** com as dependências do curso: `python -m pip install -r requirements.txt`
   e o executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` na raiz do repositório** (copie de [`.env.example`](../../../../../.env.example)) com, pelo menos:
   - `AZURE_AI_PROJECT_ENDPOINT` — ponto final do projeto Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — uma implementação não obsoleta (por exemplo, `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) e `AZURE_OPENAI_DEPLOYMENT`
     para aulas que chamam diretamente o Azure OpenAI (Aula 06, 02-azure-openai, transferência 14/com intervenção humana).
3. **`az login`** concluídas — os exemplos autenticam-se com `AzureCliCredential` (Microsoft Entra ID, sem chave).
4. Verifique se a implementação do modelo existe:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Executar a validação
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
A execução falha em modo fechado sem `-TrustSelectedNotebooks` e um filtro de seleção
(`-Filter`, `-Only`, nem `-All`). `-All` podem ser combinados com filtros de seleção.
Os filtros são seletores por conveniência, não limites de segurança; os caracteres universais abrangentes podem
incluir blocos de notas recém-adicionados. Reveja o conteúdo selecionado, não apenas os nomes dos ficheiros.

O reconhecimento de confiança **não é uma sandbox**, uma verificação de assinatura nem uma garantia de que
um bloco de notas é seguro. O código dos blocos de notas é executado com os privilégios do utilizador e pode aceder a
ficheiros legíveis (incluindo `.env`), variáveis de ambiente herdadas, recursos de rede
e credenciais do Azure disponíveis. Um bloco de notas sob controlo de versões ou uma árvore Git limpa
não estabelecem confiança. Um executor modificado maliciosamente pode remover a sua própria barreira.
Utilize um executor de confiança e isolamento aplicado separadamente, sem credenciais nem
montagens sensíveis se precisar de inspecionar ou executar código genuinamente não fiável.

O script escreve cópias executadas, registos por bloco de notas e `results.json` em
`$env:TEMP\aiab-nbval` e termina com o número de falhas.

As falhas transitórias (limites de taxa HTTP 429 numa subscrição partilhada, uma falha ocasional do token
`AzureCliCredential` ou um tempo limite) são repetidas automaticamente
(`-Retries`, 2 vezes por predefinição, com `-RetryDelaySeconds` espera progressiva, 20 por predefinição). Se uma
implementação do modelo receber erros 429 regularmente, verifique a quota GlobalStandard de
TPM (`az cognitiveservices usage list -l <region>`) — aumentar a capacidade de uma única
implementação não ajuda quando a *subscrição* quota está esgotada.

## Interpretar os resultados
- `PASS` — o bloco de notas foi executado do início ao fim sem erros nas células.
- `FAIL` — é apresentada a primeira `*Error` / `*Exception` linha; abra o ficheiro correspondente
  `log_*.txt` no diretório de saída para ver o traceback completo.
- A falha de um único bloco de notas é limitada a `-Timeout` (por célula), pelo que uma célula bloqueada de
  intervenção humana é apresentada como `StdinNotImplementedError` em vez de ficar bloqueada.

## Aulas que necessitam de recursos adicionais (que se espera que falhem sem esses recursos)
| Aula | Requisito adicional |
|--------|-------------------|
| 05 RAG agêntico | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, chave) — tem um caminho alternativo em memória |
| 11 MCP / GitHub | servidor GitHub MCP + PAT |
| 13 memória (cognee) | `cognee` configurado com um fornecedor de modelos |
| 15 browser-use | navegadores Playwright instalados (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 agente local | runtime Foundry Local + um modelo Qwen transferido (no dispositivo, sem cloud) |
| `*-dotnet-*` blocos de notas | kernel .NET Interactive (excluído por predefinição; utilize `-IncludeDotnet`) |

## Comunicar os resultados
Resuma numa tabela PASS/FAIL agrupada por aula. Separe regressões genuínas
(de código/e erros de configuração a corrigir) de lacunas no ambiente (falta do Search/Foundry Local/PAT),
e indique o `log_*.txt` para cada falha real.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->