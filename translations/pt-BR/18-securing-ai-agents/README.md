[Assista ao vídeo da lição: Protegendo agentes de IA com recibos criptográficos](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Vídeo da lição e miniatura a serem adicionados pela equipe de conteúdo da Microsoft após o merge, seguindo o padrão das lições 14 / 15.)_

# Protegendo agentes de IA com recibos criptográficos

## Introdução

Esta lição abordará:

- Por que trilhas de auditoria para agentes de IA são importantes para conformidade, depuração e confiança.
- O que é um recibo criptográfico e como ele difere de uma linha de log sem assinatura.
- Como produzir um recibo assinado para uma chamada de ferramenta de um agente em Python puro.
- Como verificar um recibo offline e detectar adulterações.
- Como encadear recibos para que remover ou reordenar um deles quebre a cadeia.
- O que os recibos comprovam e o que explicitamente não comprovam.

## Objetivos de aprendizagem

Depois de concluir esta lição, você saberá como:

- Identificar os modos de falha que motivam a procedência criptográfica das ações do agente.
- Produzir um recibo assinado com Ed25519 sobre um payload JSON canônico.
- Verificar um recibo de forma independente usando apenas a chave pública do signatário.
- Detectar adulterações executando novamente a verificação em um recibo modificado.
- Criar uma sequência de recibos encadeados por hash e explicar por que a cadeia é importante.
- Reconhecer os limites entre o que os recibos comprovam (atribuição, integridade, ordenação) e o que não comprovam (correção da ação, solidez da política).

## O problema: a trilha de auditoria do seu agente

Imagine que você implantou um agente de IA para a Contoso Travel. O agente lê solicitações de clientes, chama uma API de voos para consultar opções e reserva assentos em nome do cliente. No trimestre passado, o agente processou 50.000 reservas.

Hoje, chega um auditor. Ele faz uma pergunta simples: "Mostre-me o que seu agente fez."

Você entrega seus arquivos de log. O auditor olha para eles e faz a pergunta mais difícil: "Como sei que esses logs não foram editados?"

Esse é o problema da trilha de auditoria. Hoje, a maioria das implantações de agentes depende de:

- **Logs da aplicação**: escritos pelo próprio agente, editáveis por qualquer pessoa com acesso ao sistema de arquivos.
- **Serviços de log na nuvem**: evidentes contra adulteração no nível da plataforma, mas somente se o auditor confiar no operador da plataforma.
- **Logs de transações de banco de dados**: adequados para alterações no banco de dados, mas não para chamadas arbitrárias de ferramentas.

Nenhuma dessas opções consegue responder à pergunta do auditor sem exigir que ele confie em alguém (você, seu provedor de nuvem, o fornecedor do seu banco de dados). Para uso interno, essa confiança costuma ser aceitável. Para cargas de trabalho regulamentadas (finanças, saúde, qualquer coisa sujeita à Lei de IA da UE), não é.

Os recibos criptográficos restringem esse problema ao tornar uma declaração assinada
verificável de forma independente. O auditor ainda precisa de um motivo externo ao recibo para confiar na chave de assinatura e
no componente que produziu a declaração. Uma chave incorporada comprova consistência interna,
não a identidade do emissor nem o posicionamento da aplicação.

## O que é um recibo criptográfico?

Um recibo é um objeto JSON que registra o que um agente fez, assinado com uma assinatura digital.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Um recibo mínimo tem esta aparência:

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Três propriedades fazem o trabalho:

1. **A assinatura**. O recibo é assinado pelo gateway do agente usando uma chave privada Ed25519. Qualquer pessoa com a chave pública correspondente pode verificar a assinatura offline. Uma parte confiável deve fixar essa chave ou resolvê-la a partir de um registro confiável externo ao recibo. Adulterar qualquer campo assinado invalida a assinatura.

2. **Codificação canônica**. Antes da assinatura, o recibo é serializado usando o Esquema de Canonicalização JSON (JCS, RFC 8785). Isso garante que duas implementações que produzam o mesmo recibo lógico gerem resultados idênticos byte a byte. Sem canonicalização, diferentes serializadores JSON produziriam assinaturas diferentes para o mesmo conteúdo.

3. **Encadeamento de hashes**. O campo `previous_receipt_hash` vincula cada recibo ao anterior. Remover ou reordenar um recibo quebra a sequência apresentada. Detectar truncamento ou uma reescrita controlada pelo signatário também exige um cabeçalho de cadeia atual fixado, um ponto de verificação testemunhado de forma independente ou um compromisso autenticado de população fechada.

Juntas, essas propriedades fornecem três garantias:

- **Atribuição a uma chave**: esta chave assinou este conteúdo. A identidade organizacional ou humana exige uma vinculação confiável da chave.
- **Integridade**: o conteúdo não foi alterado desde a assinatura.
- **Ordenação dentro da sequência verificada**: este recibo está vinculado ao predecessor indicado.

## Produzindo um recibo em Python

Você não precisa de uma biblioteca especial para produzir um recibo. As primitivas criptográficas estão amplamente disponíveis e a lógica exige algumas dezenas de linhas de Python.

Os exercícios práticos em `code_samples/18-signed-receipts.ipynb` percorrem o fluxo completo. O arquivo `code_samples/18-signed-receipts.execution-receipt.json` controlado pelo código-fonte registra o hash exato do notebook, o ambiente Python, a quantidade de células e as verificações da execução limpa mais recente, sem alterar os resultados salvos da lição. A versão resumida:

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

Esse é todo o processo de assinatura. Os exercícios no notebook percorrem cada etapa.

## Verificando um recibo e detectando adulterações

A verificação é a operação inversa:

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Essa função recebe um recibo e a chave pública do emissor e retorna `True` se a assinatura for válida e `False` caso contrário, inclusive quando a entrada está malformada. Nenhuma chamada de rede e nenhum serviço de verificação: quando você tem a chave do emissor, a verificação é totalmente local e offline. O que ela ainda exige é essa chave, obtida de algum lugar que não seja o próprio recibo.

Para ver a detecção de adulterações em ação, o notebook percorre:

1. Produzir um recibo válido e confirmar que ele é verificado.
2. Modificar um byte do campo `tool_args_hash`.
3. Executar novamente a verificação e observar a falha.
4. Adulterar novamente, mas desta vez assinar de novo com uma chave gerada pelo invasor e incorporar essa chave ao recibo.

Vale a pena refletir sobre a etapa 4. Esse recibo é internamente consistente: sua assinatura é genuína para seu conteúdo e para a chave que ele contém, portanto, ele é verificado com a chave nele incorporada. Ele falha somente quando é verificado com a chave real do emissor. As etapas 2 e 3 detectam um invasor que não se deu ao trabalho de assinar novamente; a etapa 4 detecta aquele que o fez.

Essa é a demonstração prática de que os recibos evidenciam adulterações: qualquer alteração em um campo assinado quebra a assinatura, desde que você verifique com uma chave que não tenha sido fornecida pelo invasor. O próprio objeto `signature` está fora dos bytes assinados, e é por isso que a chave usada para verificar precisa vir de algum lugar que não seja o recibo.

## Encadeando recibos para agentes com várias etapas

Um único recibo assinado protege uma ação. Uma cadeia de recibos protege uma sequência.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Cada recibo registra o hash do recibo anterior. Para remover silenciosamente o recibo 2, um invasor precisaria:

- Modificar o campo `previous_receipt_hash` do recibo 3 (o que quebra a assinatura do recibo 3), OU
- Forjar uma nova assinatura em um recibo 3 modificado (o que exige a chave privada do agente).

Se a chave privada estiver em um cofre de chaves de hardware e os verificadores conferirem cada recibo com a chave pública do emissor, obtida de forma independente (um JWK Set publicado ou um valor de configuração fixado), nenhum dos ataques será viável sem ser detectado. Publicar a chave dentro de cada recibo não é suficiente: um invasor pode assinar novamente com a própria chave e incorporá-la, o que corresponde ao caso de teste `04_resigned_receipt.json`.

O notebook percorre:

1. Criar uma cadeia de três recibos.
2. Verificar se o campo `previous_receipt_hash` de cada recibo corresponde ao hash real do recibo anterior.
3. Adulterar um recibo no meio da cadeia e observar a quebra exatamente naquele ponto.

É assim que você produz uma trilha de auditoria que um auditor externo pode verificar usando suas próprias
chaves de emissor fixadas e pontos de verificação da cadeia, sem confiar no seu armazenamento mutável de logs.

## O que os recibos comprovam (e o que não comprovam)

Esta é a seção mais importante desta lição. Os recibos são poderosos, mas seu poder tem limites.

**Os recibos comprovam três coisas:**

1. **Atribuição**: uma chave específica assinou um payload específico.
2. **Integridade**: o payload não foi alterado desde a assinatura.
3. **Ordenação dentro de uma sequência apresentada e verificada**: este recibo está vinculado ao predecessor indicado.

**Os recibos NÃO comprovam:**

1. **Correção**: que a ação do agente foi a ação correta. Um recibo pode ser assinado para uma resposta errada tão facilmente quanto para uma resposta certa.
2. **Conformidade com a política**: que a política referenciada em `policy_id` foi realmente avaliada ou que teria permitido essa ação se fosse verificada. O recibo registra o que foi declarado, não o que foi aplicado.
3. **Identidade além da chave**: o recibo diz "esta chave assinou este conteúdo". Ele não diz "este humano autorizou isto". Vincular uma chave a uma pessoa ou organização exige uma infraestrutura de identidade separada (um diretório, um registro de chaves públicas etc.).
4. **Veracidade das entradas**: se o agente recebe um prompt manipulado e age com base nele, o recibo registra a ação fielmente. Os recibos vêm depois da validação de entrada; não são um substituto para ela.
5. **Execução ou efeito no mundo real**: um recibo pós-chamada registra o que seu emissor afirma ter acontecido. Comprovar a admissão ou reconciliar um efeito externo exige evidências do executor real ou do limite do provedor.
6. **Completude**: a ausência de um recibo pode significar que a ação foi bloqueada, omitida, perdida ou não instrumentada. A ausência só se torna evidência dentro de uma população fechada autenticada.
7. **Tempo confiável**: um carimbo de data e hora assinado comprova que o signatário carregou aquele valor, não que o valor estava correto. Tempo confiável exige uma autoridade de tempo separada ou um ponto de verificação testemunhado.

**A chave no recibo não é a chave usada para verificá-lo.** Isso decorre do ponto 3 e é o único lugar em que a distinção precisa mudar seu código, não apenas seu entendimento. O `public_key` no exemplo acima está ali para que o exemplo seja independente. Um verificador nunca deve confiar nele. Qualquer pessoa pode pegar um recibo, alterá-lo, assiná-lo com uma chave que gerou e incorporar essa chave; o resultado é verificado perfeitamente contra si mesmo. Esse é o caso de teste `04_resigned_receipt.json` em `sample_receipts/`, e é por isso que `verify_receipt` acima recebe a chave como argumento em vez de lê-la do recibo. Obtenha a chave do emissor de forma independente, a partir do JWK Set na Lista de verificação de produção abaixo ou de outro ponto de ancoragem que você tenha fixado antecipadamente, e verifique usando essa chave. Uma assinatura verificada com uma chave recebida no mesmo envelope comprova apenas que o envelope é internamente consistente.

Esse limite é importante por dois motivos:

- Ele mostra para que os recibos são úteis: tornar o comportamento do agente auditável e evidente contra adulterações, mesmo entre diferentes organizações.
- Ele mostra quais camadas adicionais você ainda precisa: validação de entrada (Lição 6), aplicação de políticas (abordada brevemente abaixo) e infraestrutura de identidade (fora do escopo desta lição).

Um erro comum é presumir que "temos recibos" significa "somos governados". Não significa. Os recibos são uma base. Governança é o sistema que você constrói sobre essa base.

## Vinculando a assinatura de um aprovador à ação exata

O item 3 acima merece uma seção própria: um recibo de ação diz "esta chave assinou este conteúdo", nunca "um humano autorizou isto". Para ações de alto risco (reembolsos, exclusões, transferências bancárias), uma assinatura separada do aprovador pode vincular a ação exata. Vincular essa chave a um humano e verificar a presença humana continuam sendo responsabilidades separadas.

O notebook complementar `code_samples/human-authorization-receipts.ipynb` adiciona um segundo tipo de recibo, `human.approval.v1`, com o mesmo formato de envelope dos recibos desta lição (um payload tipado assinado com Ed25519 sobre seus bytes JCS canônicos, com o objeto `signature` fora dos bytes assinados). Uma chave de aprovador assina a **ação canônica completa e seu digest**; uma chave de agente assina uma declaração que contém o **mesmo digest da ação** e um `parent_approval_ref`, a `receipt_hash` da aprovação, seguindo a mesma convenção de `previous_receipt_hash` na cadeia criada acima. Um único `verify_chain` percorre os dois artefatos usando **registros de chaves fixados separados** (chaves de aprovador versus chaves de agente), portanto, o caminho do código é compartilhado, mas as autoridades nunca são.

A propriedade obtida, expressa com cuidado: *a chave de aprovador fixada assinou esta ação
exata, e a chave do agente assinou posteriormente uma declaração contendo o mesmo digest da ação.*
Isso é uma evidência útil, mas não comprova, por si só, que a ação foi executada. Para
controlar a execução, a aprovação exata também precisa ser reservada e consumida uma única vez no
limite do executor real; resultados desconhecidos do provedor precisam continuar desconhecidos, em vez de serem
repetidos às cegas. Os casos de recusa do notebook testam a camada da cadeia de recibos:

- adulteração, agente confuso, chaves forjadas de qualquer um dos lados e entrada malformada;
- **autoridade desatualizada**: uma assinatura que ainda é verificada, mas mesmo assim recusada porque a versão da política mudou, a chave do aprovador foi removida do registro fixado ou a aprovação expirou antes do horário de verificação fornecido;
- **substituição de digest**: um recibo de ação assinado validamente que aponta para uma aprovação *real* vinculada a uma ação canônica *diferente*.

Cada falha é recusada com um motivo distinto, para que um auditor que leia uma recusa possa saber se a autoridade ficou desatualizada ou se a ação declarada mudou. A verificação é somente para leitura e pode ser repetida: ela não consome a aprovação nem invoca um provedor. Um executor separado precisa de proteção durável e atômica contra repetição e de resultados explícitos de sucesso, falha e indeterminação. O recibo de aprovação humana é uma composição educacional definida por esta lição, não um tipo de recibo definido por `draft-farley-acta-signed-receipts`.

## Referências de produção

O código Python desta lição é intencionalmente mínimo para que você possa ler cada linha e entender exatamente o que está acontecendo. Em produção, você tem duas opções:

1. **Desenvolver diretamente sobre as primitivas criptográficas.** As 50 linhas que você viu acima são suficientes para muitos casos de uso. PyNaCl (Ed25519) e o pacote `jcs` (JSON canônico) são bibliotecas bem mantidas e auditadas.

2. **Usar uma biblioteca de recibos para produção.** Vários projetos de código aberto implementam o mesmo padrão com recursos adicionais (rotação de chaves, verificação em lote, distribuição de conjuntos JWK, integração com mecanismos de políticas):
   - O pipeline de assinatura usa as convenções de JCS e escopo de assinatura descritas em um Internet-Draft independente da IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisão 02). O recibo educacional simples desta lição é diferente do envelope `{payload, signature}` do rascunho e não é apresentado como uma implementação em conformidade. O rascunho publica um conjunto compartilhado de testes de conformidade ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para implementações que visam seu formato de transmissão.
   - O Microsoft Agent Governance Toolkit combina recibos com decisões de políticas baseadas em Cedar; consulte o Tutorial 33 nesse repositório para ver um exemplo completo.
   - Os pacotes `protect-mcp` (npm) e `@veritasacta/verify` (npm) fornecem uma implementação baseada em Node de assinatura de recibos e verificação offline, destinada a envolver qualquer servidor MCP com uma trilha de auditoria à prova de adulteração, incluindo um fluxo aguardando coassinatura no qual uma ação pausada emite um recibo de aprovação vinculado ao resumo da ação (com suporte de WebAuthn no fluxo para desktop), o mesmo padrão de recibo de aprovação do notebook de autorização humana acima.
   - O SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) oferece o mesmo padrão de assinatura Ed25519 + JCS em Python, com integrações com LangChain e CrewAI, incluindo vetores de teste de validação cruzada publicados e um mapeamento de conformidade contribuído por meio da [PR #2210 da OWASP](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - O **[Protocolo EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** oferece uma camada complementar de aplicação de ações exatas: recibos de aprovação verificáveis offline, autoridade WebAuthn fixada ou por quórum, consumo único no limite do executor e um caminho explícito para resultados indeterminados. Seus adaptadores de framework tratam um recibo como evidência necessária, não como prova de que um efeito externo ocorreu.

A decisão entre desenvolver sua própria solução e usar uma biblioteca espelha a decisão entre escrever sua própria biblioteca JWT e usar uma testada: ambas são razoáveis; a biblioteca economiza tempo e reduz a superfície de auditoria; a abordagem feita do zero obriga você a entender cada primitiva. Esta lição ensina o caminho feito do zero para que você tenha os fundamentos para qualquer uma das opções.

## Verificação de conhecimentos

Teste seu entendimento antes de passar para o exercício prático.

**1. Um recibo é assinado com a chave privada Ed25519 do agente. O auditor tem apenas a chave pública. O auditor consegue verificar o recibo offline?**

<details>
<summary>Resposta</summary>

Sim, a verificação criptográfica exige apenas a chave pública e os bytes assinados. O
auditor ainda precisa obter e fixar a chave pública aceita independentemente do recibo.
Nenhuma chamada de rede é necessária depois que essa configuração de confiança é estabelecida.
</details>

**2. Um invasor modifica o campo `policy_id` de um recibo para afirmar que ele foi regido por uma política mais permissiva. A assinatura foi feita sobre o payload original. O que acontece durante a verificação?**

<details>
<summary>Resposta</summary>

A verificação falha. A assinatura foi calculada sobre os bytes canônicos do payload original; modificar qualquer campo do payload altera esses bytes, o que invalida a assinatura. O invasor precisaria da chave privada para produzir uma nova assinatura válida, mas não a tem.
</details>

**3. Por que o recibo inclui um `tool_args_hash` e um `result_hash` em vez dos argumentos e do resultado brutos?**

<details>
<summary>Resposta</summary>

Por dois motivos. Primeiro, talvez seja necessário arquivar ou transmitir o recibo em ambientes nos quais o vazamento do conteúdo bruto (dados pessoais, dados comerciais) seja um problema. O hashing mantém o recibo pequeno e o conteúdo privado; o auditor verifica se o hash corresponde a uma cópia armazenada separadamente do conteúdo real. Segundo, os hashes têm tamanho fixo; um recibo com hashes tem tamanho limitado, independentemente do tamanho das entradas e saídas.
</details>

**4. O campo `previous_receipt_hash` vincula cada recibo ao seu predecessor. Se um invasor excluir silenciosamente um recibo do meio de uma cadeia, o que se torna inválido?**

<details>
<summary>Resposta</summary>

Todos os recibos posteriores ao excluído. Seus campos `previous_receipt_hash` não correspondem mais à cadeia real (porque o recibo ao qual se referiam não existe mais, ou a cadeia agora aponta para um predecessor diferente). Para ocultar a exclusão, o invasor teria que assinar novamente todos os recibos posteriores, o que exige a chave privada do emissor. Uma nova assinatura com qualquer outra chave falha quando verificada com a chave do emissor.
</details>

**5. Um recibo é verificado sem problemas. Isso prova que a ação do agente foi correta, válida ou está em conformidade com a política?**

<details>
<summary>Resposta</summary>

Não. Com uma chave fixada e o contexto da cadeia, um recibo válido comprova a atribuição da assinatura,
a integridade do conteúdo e um vínculo com o predecessor apresentado. Ele NÃO comprova que a
ação estava correta ou foi executada, que a política foi avaliada, que o carimbo de data/hora é
confiável ou que o conjunto de registros está completo. Este é o limite mais importante da lição.
</details>

## Exercício prático

Abra `code_samples/18-signed-receipts.ipynb` e conclua as quatro seções:

1. **Seção 1**: Assine seu primeiro recibo e verifique-o.
2. **Seção 2**: Adultere o recibo e observe a falha na verificação.
3. **Seção 3**: Crie uma cadeia de três recibos e verifique a integridade da cadeia.
4. **Seção 4**: Aplique o padrão a um agente criado com o Microsoft Agent Framework: envolva uma chamada de ferramenta com a assinatura de recibo e, em seguida, verifique o recibo de forma independente.

**Desafio extra 1:** estenda o esquema do recibo com um campo adicional de sua escolha (por exemplo, um ID de solicitação para rastreamento), atualize a lógica de assinatura canônica para incluí-lo e confirme que o recibo ainda passa pela verificação sem alterações. Em seguida, modifique o campo após a assinatura e confirme que a verificação falha. Isso obriga você a entender como cada byte da codificação canônica contribui para a assinatura.

**Desafio extra 2:** aplique SHA-256 a dois de seus recibos (concatene seus bytes canônicos em uma ordem determinística) e incorpore o resumo resultante como um novo campo em um terceiro recibo antes de assiná-lo. Verifique se os três recibos ainda passam pela verificação sem alterações. Você acabou de criar uma prova de inclusão de uma etapa: qualquer pessoa que tenha o terceiro recibo pode provar que os dois primeiros existiam no momento em que ele foi assinado, sem precisar revelar seu conteúdo. Esse é o padrão que os recibos com divulgação seletiva usam em larga escala (compromissos de Merkle, RFC 6962).

## Conclusão

Os recibos criptográficos fornecem aos agentes de IA uma trilha de auditoria que é:

- **Verificável de forma independente com confiança fixada**: uma parte com chaves públicas aceitas e bytes assinados pode verificar sem depender de um serviço.
- **À prova de adulteração**: qualquer modificação invalida a assinatura.
- **Portátil**: um recibo é um pequeno arquivo JSON; ele pode ser arquivado, transmitido e verificado em qualquer lugar.
- **Alinhada a padrões**: baseada em Ed25519 (RFC 8032), JCS (RFC 8785) e SHA-256, todas primitivas amplamente utilizadas.

Eles não substituem a validação de entradas, a aplicação de políticas, a admissão do executor,
as evidências de resultados, os controles de completude ou a infraestrutura de identidade. São a base
para essas camadas. Em fluxos de trabalho regulamentados ou entre várias organizações, os recibos tornam declarações específicas
do emissor verificáveis de forma independente, segundo a própria configuração de confiança do auditor.

A conclusão mais importante: os recibos provam que uma determinada chave assinou determinado
conteúdo. Um carimbo de data/hora incluído é uma declaração do signatário, a menos que seja atestado separadamente por uma autoridade de tempo. Um
recibo não prova que seu conteúdo era verdadeiro, que uma ação foi executada ou que o
conjunto de registros está completo. Mantenha essas distinções bem claras.

## Lista de verificação para produção

Quando estiver pronto para passar desta lição à implantação de agentes com recibos assinados em um ambiente real:

- [ ] **Tire a chave de assinatura do laptop do desenvolvedor.** Use o Azure Key Vault, o AWS KMS ou um módulo de segurança de hardware. A chave privada que assina seus recibos nunca deve ficar no controle de versão nem em texto simples nas máquinas dos aplicativos.
- [ ] **Estabeleça a confiança nas chaves do verificador.** Publique as chaves por meio de um conjunto JWK ou registro e, em seguida, faça com que as partes confiantes fixem a identidade do emissor aceita, o conjunto de chaves e a política de rotação fora dos recibos individuais. Uma chave incluída no próprio recibo não é, por si só, uma âncora de confiança.
- [ ] **Ancore a cadeia externamente.** Grave periodicamente o hash da cabeça mais recente da cadeia em um registro de transparência (Sigstore Rekor, autoridade de carimbo de data/hora RFC 3161 ou um segundo sistema interno) para que uma parte externa possa confirmar que "esta cadeia existia neste momento".
- [ ] **Armazene os recibos de forma imutável.** O armazenamento de blobs somente para acréscimo (Azure Storage com políticas de imutabilidade, AWS S3 Object Lock) impede que alguém de dentro reescreva o histórico na camada de armazenamento.
- [ ] **Defina o período de retenção.** Muitos regimes de conformidade exigem retenção por vários anos. Planeje o crescimento dos recibos (cada recibo tem ~500 bytes; um agente que faz 10 mil chamadas por dia produz ~1,8 GB por ano).
- [ ] **Documente o que os recibos não cobrem.** Os recibos comprovam atribuição, integridade e ordenação. Seu manual operacional deve listar explicitamente quais controles adicionais (validação de entradas, aplicação de políticas, limitação de taxa, infraestrutura de identidade) complementam os recibos em sua postura de governança.

### Tem mais perguntas sobre como proteger agentes de IA?

Entre no [Discord do Microsoft Foundry](https://aka.ms/ai-agents/discord) para conhecer outros alunos, participar de sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Além desta lição

Esta lição aborda a assinatura de recibos individuais e sequências encadeadas por hash. As mesmas primitivas podem ser combinadas em vários padrões mais avançados que você talvez encontre à medida que sua postura de governança amadurece:

- **Divulgação seletiva.** Quando os campos de um recibo são comprometidos de forma independente (árvore de Merkle no estilo RFC 6962), você pode revelar campos específicos a auditores específicos e provar que os demais não foram alterados sem expô-los. Isso é útil quando o mesmo recibo precisa atender tanto a uma auditoria abrangente (que exige completude) quanto a regulamentações de minimização de dados, como o GDPR (que exigem que o auditor veja apenas o necessário).
- **Revogação de recibos.** Se uma chave de assinatura for comprometida, você precisa de uma forma de marcar como não confiáveis todos os recibos assinados por essa chave a partir de determinado momento. Padrões comuns: chaves de assinatura de curta duração com uma lista de revogação publicada ou um registro de transparência com entradas de revogação.
- **Recibos bilaterais / com assinatura dividida.** Algumas implementações dividem o payload assinado em partes pré-execução (`authorization_*`) e pós-execução (`result_*`), com assinaturas independentes. Isso é útil quando a decisão de autorização e o resultado observado são produzidos por atores diferentes ou em momentos diferentes. Esse padrão pode ser composto de forma aditiva ao formato de recibo ensinado nesta lição.
- **Composição de payload.** Um recibo sela quaisquer bytes que você coloque em `result_hash`. Na prática, os payloads costumam ser mais ricos do que o resultado de uma única chamada de ferramenta: o raciocínio anterior à decisão (previsão do modelo, opções consideradas, evidências e sua completude, postura de risco, cadeia de responsabilização, resultado da etapa de controle) pode ficar todo dentro do payload, selado por um único recibo. Isso mantém o formato do recibo mínimo e permite que os esquemas de payload evoluam conforme o domínio.
- **Conformidade entre implementações.** Várias implementações independentes do mesmo formato de recibo (Python, TypeScript, Rust, Go) verificam umas às outras usando vetores de teste compartilhados. Se você criar sua própria implementação, validá-la com vetores publicados confirma a compatibilidade do formato de transmissão.
- **Migração pós-quântica.** Ed25519 é amplamente usado hoje, mas não é resistente a ataques quânticos. Um rótulo `alg`, por si só, não é uma migração: um perfil precisa definir a codificação de chaves ML-DSA, os bytes assinados canônicos, a verificação, a política das partes confiantes, a resistência a rebaixamento e a semântica da transição. Planeje e teste uma transição com assinatura dupla usando vetores compartilhados antes de fazer alegações de compatibilidade.

## Recursos adicionais

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft da IETF: Recibos de decisão assinados para controle de acesso máquina a máquina</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsável para o Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmo de assinatura digital de curva Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Esquema de canonicalização JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparência de certificados</a> (construção de árvore de Merkle usada por recibos com divulgação seletiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Recibos de decisão verificáveis offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vetores de teste de conformidade entre implementações</a> para o formato de recibo usado nesta lição (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentação do PyNaCl</a> (Ed25519 em Python)

## Lição anterior

[Criando agentes locais de IA](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->