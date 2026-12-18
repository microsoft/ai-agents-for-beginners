# Ficheiros de exemplo de recibos

Quatro ficheiros de recibo pré-gerados para inspeção sem executar o notebook.

| Ficheiro | O que é |
|---|---|
| `01_valid_receipt.json` | Um recibo assinado válido para uma chamada de `lookup_flights` ferramenta. A verificação devolve True. |
| `02_tampered_receipt.json` | O mesmo recibo com um campo alterado após a assinatura. A verificação devolve False. |
| `03_chain_three_receipts.json` | Uma cadeia de três recibos válidos (search, hold, book) com `previous_receipt_hash` cada um ligado ao anterior. |
| `04_resigned_receipt.json` | O mesmo recibo adulterado e depois novamente assinado por um atacante, com a chave pública do próprio atacante incorporada. A verificação é bem-sucedida com a chave nele incluída. Falha com a chave do emissor. |

Os exemplos assinam diretamente os bytes JCS canónicos do conteúdo com Ed25519.
O SHA-256 continua a ser usado para resumos de conteúdo e ligações da cadeia de recibos, não como um
pré-hash adicional antes da assinatura.

## Verificar os exemplos

No `18-signed-receipts.ipynb`, execute primeiro Setup e as Secções 1 a 3.
A Secção 3 define `verify_chain`; as Secções 1 e 2, por si só, não são suficientes.
Em seguida, execute o bloco seguinte numa nova célula, com o diretório de trabalho do notebook
definido como `18-securing-ai-agents/code_samples`. Os caminhos dos ficheiros de exemplo abaixo são relativos
a esse diretório.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Verificar o exemplo sem Jupyter

Na raiz do repositório, instale as dependências da lição e execute:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Estes testes executam os exemplos de Python do notebook e o bloco exato do README
acima. Também verificam que os verificadores rejeitam adulterações e chaves não fixadas.
Os testes ignoram a célula de `%pip` configuração do notebook porque as dependências
são instaladas separadamente. Não alteram o notebook nem os ficheiros de exemplo.

## Como foram gerados

Os ficheiros de exemplo usam o mesmo percurso de código que o notebook, com uma única chave de assinatura fixa
e carimbos temporais fixos para garantir a reprodutibilidade ao nível dos bytes. Para os regenerar:

```bash
python3 generate_fixtures.py
```

(O script está `generate_fixtures.py` neste diretório.)

`../test_signed_receipts.py` verifica automaticamente tudo isto: executa o código do
notebook, verifica estes quatro ficheiros de exemplo com o
`verify_receipt` e o `verify_chain`, e confirma que a regeneração dos
ficheiros de exemplo produz bytes idênticos. A partir de `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## O que os alunos aprendem ao inspecionar JSON em bruto

Ler o formato bruto do recibo ajuda a desenvolver uma intuição que as células do notebook
nem sempre proporcionam. Os alunos que examinam o JSON superficialmente reparam muitas vezes que:

1. A assinatura é uma cadeia opaca em base64url, mas todos os outros campos são texto simples
   em JSON legível. A assinatura não cifra o conteúdo; atesta-o.
2. A `public_key` está incorporada no recibo, o que torna o ficheiro
   autónomo, mas não é aquilo com que um auditor verifica a assinatura. Compare
   `02_tampered_receipt.json` com `04_resigned_receipt.json`: ambos foram
   alterados após a assinatura, mas o segundo foi novamente assinado com a chave do
   próprio atacante, pelo que a verificação é bem-sucedida com a chave que contém. A chave incorporada
   indica que o ficheiro é internamente consistente. Só uma chave obtida
   noutro local permite saber quem o emitiu.
3. Alterar um único carácter de qualquer campo fora de `signature`, e depois
   voltar a comparar este ficheiro com `02_tampered_receipt.json`, torna o
   mecanismo ao nível dos bytes concreto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->