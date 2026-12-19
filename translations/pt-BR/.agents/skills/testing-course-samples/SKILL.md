---
name: testing-course-samples
description: Use quando for solicitado validar, testar, fazer um teste rápido ou executar
  o notebook e os exemplos de código do curso usando uma configuração ativa do Microsoft
  Foundry / Azure OpenAI. Abrange a configuração do ambiente (.env, az login, pacotes),
  o executor scripts/validate-notebooks.ps1, a interpretação dos resultados PASS/FAIL
  e quais lições precisam de recursos adicionais (Azure AI Search, GitHub MCP, Foundry
  Local, Playwright).
---
# Testando os exemplos do curso

Valide se os notebooks das aulas e os exemplos de código são executados em uma configuração ativa do
Microsoft Foundry / Azure OpenAI. O repositório inclui um executor em
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) que
executa todos os notebooks Python sem interface e imprime uma matriz de APROVADO/REPROVADO.

## Quando usar
- "Validar todos os notebooks / exemplos na minha assinatura do Azure."
- "Fazer um teste rápido do curso após atualizar pacotes ou alterar modelos."
- "Quais aulas ainda passam / falham em execução?"

Não **use** isso para a ação do GitHub AI Smoke Test (que valida *agentes hospedados*
implantados — consulte [`tests/README.md`](../../../tests/README.md)). Esta skill
executa os notebooks localmente.

## Pré-requisitos (verifique primeiro)
Antes de iniciar o Python ou instalar dependências, revise o executor e o
conteúdo de cada notebook que você pretende executar. Use `-List` para visualizar a seleção
sem iniciar o Python. Não execute branches de PR não revisadas ou clones adulterados
em um ambiente com credenciais.

1. **Python 3.12+** com as dependências do curso: `python -m pip install -r requirements.txt`
   mais o executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` na raiz do repositório** (copie de [`.env.example`](../../../../../.env.example)) com pelo menos:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint do projeto do Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — uma implantação não obsoleta (por exemplo, `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) e `AZURE_OPENAI_DEPLOYMENT`
     para aulas que chamam o Azure OpenAI diretamente (Aula 06, 02-azure-openai, transferência da 14/com intervenção humana).
3. **`az login`** concluída — os exemplos se autenticam com `AzureCliCredential` (Entra ID, sem chave).
4. Verifique se a implantação do modelo existe:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Executando a validação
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
A execução falha de forma segura sem `-TrustSelectedNotebooks` e uma seleção
(`-Filter`, `-Only`, ou `-All`). `-All` não podem ser combinados com filtros de seleção.
Os filtros são seletores de conveniência, não limites de segurança; curingas amplos podem
incluir notebooks recém-adicionados. Revise o conteúdo selecionado, não apenas os nomes dos arquivos.

O reconhecimento de confiança **não é um sandbox**, uma verificação de assinatura nem uma garantia de que
um notebook é seguro. O código do notebook é executado com os privilégios do usuário e pode acessar
arquivos legíveis (incluindo `.env`), variáveis de ambiente herdadas, recursos de rede
e credenciais do Azure disponíveis. Um notebook rastreado ou uma árvore Git limpa
não comprova que ele é confiável. Um executor modificado maliciosamente pode remover sua própria proteção.
Use um executor confiável e isolamento aplicado separadamente, sem credenciais ou
montagens sensíveis, se precisar inspecionar ou executar código realmente não confiável.

O script grava cópias executadas, logs por notebook e `results.json` em
`$env:TEMP\aiab-nbval` e termina com o número de falhas como código de saída.

Falhas transitórias (limites de taxa HTTP 429 em uma assinatura compartilhada, uma eventual
`AzureCliCredential` falha momentânea do token ou um tempo limite) são repetidos automaticamente
(`-Retries`, com padrão de 2 tentativas, e `-RetryDelaySeconds` intervalo entre tentativas de 20 segundos por padrão). Se uma
implantação de modelo receber erros 429 com frequência, verifique a cota GlobalStandard
de TPM (`az cognitiveservices usage list -l <region>`) — aumentar a capacidade de uma única
implantação não ajuda quando a *cota da assinatura* está esgotada.

## Interpretando os resultados
- `PASS` — o notebook foi executado de ponta a ponta sem erros nas células.
- `FAIL` — a primeira `*Error` / `*Exception` linha é exibida; abra o arquivo correspondente
  `log_*.txt` no diretório de saída para ver o traceback completo.
- A falha de um único notebook é limitada a `-Timeout` (por célula), então uma célula travada de
  intervenção humana aparece como `StdinNotImplementedError` em vez de ficar travada.

## Aulas que precisam de recursos adicionais (espera-se que falhem sem eles)
| Aula | Requisito adicional |
|--------|-------------------|
| 05 RAG agêntico | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, chave) — tem uma alternativa com fallback em memória |
| 11 MCP / GitHub | servidor GitHub MCP + PAT |
| 13 memória (cognee) | `cognee` configurado com um provedor de modelo |
| 15 browser-use | navegadores do Playwright instalados (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 agente local | runtime do Foundry Local + um modelo Qwen baixado (no dispositivo, sem nuvem) |
| `*-dotnet-*` notebooks | kernel .NET Interactive (excluídos por padrão; use `-IncludeDotnet`) |

## Como relatar os resultados
Resuma em uma tabela de APROVADO/REPROVADO, agrupada por aula. Separe regressões reais
(de código/e bugs de configuração a corrigir) das lacunas do ambiente (Search ausente/Foundry Local/PAT),
e cite o `log_*.txt` de cada falha real.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->