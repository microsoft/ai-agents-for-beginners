[Assista ao vídeo da lição: Protegendo agentes de IA com recibos criptográficos](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(O vídeo e a miniatura da lição serão adicionados pela equipe de conteúdo da Microsoft após o merge, seguindo o padrão da lição 14 / 15.)_

# Protegendo agentes de IA com recibos criptográficos

## Introdução

Nesta lição, você verá:

- Por que trilhas de auditoria para agentes de IA são importantes para conformidade, depuração e confiança.
- O que é um recibo criptográfico e como ele difere de uma linha de log sem assinatura.
- Como produzir um recibo assinado para uma chamada de ferramenta de um agente usando Python puro.
- Como verificar um recibo offline e detectar adulterações.
- Como encadear recibos para que a remoção ou reordenação de um deles rompa a cadeia.
- O que os recibos comprovam e o que explicitamente não comprovam.

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como:

- Identificar os modos de falha que motivam a proveniência criptográfica para ações de agentes.
- Produzir um recibo assinado com Ed25519 sobre um payload JSON canônico.
- Verificar um recibo de forma independente usando apenas a chave pública do signatário.
- Detectar adulterações executando novamente a verificação em um recibo modificado.
- Criar uma sequência de recibos encadeados por hash e explicar por que a cadeia é importante.
- Reconhecer os limites do que os recibos comprovam (atribuição, integridade, ordenação) e do que não comprovam (correção da ação, validade da política).

## O problema: a trilha de auditoria do seu agente

Imagine que você implantou um agente de IA para a Contoso Travel. O agente lê solicitações de clientes, chama uma API de voos para consultar opções e reserva assentos em nome do cliente. No último trimestre, o agente processou 50.000 reservas.

Hoje, chega um auditor. Ele faz uma pergunta simples: "Mostre o que seu agente fez."

Você entrega seus arquivos de log. O auditor os examina e faz a pergunta mais difícil: "Como sei que esses logs não foram editados?"

Esse é o problema da trilha de auditoria. A maioria das implantações de agentes hoje depende de:

- **Logs da aplicação**: gravados pelo próprio agente, editáveis por qualquer pessoa com acesso ao sistema de arquivos.
- **Serviços de logging em nuvem**: à prova de adulteração no nível da plataforma, mas apenas se o auditor confiar no operador da plataforma.
- **Logs de transações do banco de dados**: adequados para alterações no banco de dados, mas não para chamadas arbitrárias de ferramentas.

Nenhuma dessas opções consegue responder à pergunta do auditor sem exigir que ele confie em alguém (em você, no seu provedor de nuvem ou no fornecedor do seu banco de dados). Para uso interno, essa confiança costuma ser aceitável. Para cargas de trabalho regulamentadas (finanças, saúde, qualquer coisa sujeita à Lei de IA da UE), não é.

Os recibos criptográficos reduzem esse problema ao criar uma declaração assinada que pode ser verificada de forma independente. O auditor ainda precisa de um motivo independente para confiar na chave de assinatura e no componente que produziu a declaração. Uma chave incorporada comprova a consistência interna,
mas não a identidade do emissor nem onde os controles são aplicados.
A
não comprova a identidade do emissor nem onde os controles são aplicados.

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

1. **A assinatura**. O recibo é assinado pelo gateway do agente usando uma chave privada Ed25519. Qualquer pessoa com a chave pública correspondente pode verificar a assinatura offline. A parte que confia deve fixar essa chave ou obtê-la de um registro confiável externo ao recibo. A adulteração de qualquer campo assinado invalida a assinatura.

2. **Codificação canônica**. Antes da assinatura, o recibo é serializado usando o JSON Canonicalization Scheme (JCS, RFC 8785). Isso garante que duas implementações que produzam o mesmo recibo lógico gerem uma saída idêntica byte a byte. Sem canonicalização, diferentes serializadores JSON produziriam assinaturas diferentes para o mesmo conteúdo.

3. **Encadeamento de hashes**. O `previous_receipt_hash` campo vincula cada recibo ao anterior. Remover ou reordenar um recibo rompe a sequência apresentada. Detectar truncamento ou uma reescrita controlada pelo signatário também exige um cabeçalho atual da cadeia fixado, um ponto de verificação testemunhado de forma independente ou um compromisso autenticado de população fechada.

Em conjunto, essas propriedades oferecem três garantias:

- **Atribuição a uma chave**: esta chave assinou este conteúdo. A identidade organizacional ou humana exige uma associação confiável à chave.
- **Integridade**: o conteúdo não foi alterado desde a assinatura.
- **Ordenação dentro da sequência verificada**: este recibo está vinculado ao recibo anterior.

## Produção de um recibo em Python

Você não precisa de uma biblioteca especial para produzir um recibo. As primitivas criptográficas estão amplamente disponíveis, e a lógica exige apenas algumas dezenas de linhas de Python.

Os exercícios práticos em `code_samples/18-signed-receipts.ipynb` apresentam o fluxo completo. O `code_samples/18-signed-receipts.execution-receipt.json` controlado pelo código-fonte registra o hash exato do notebook, o ambiente Python, a quantidade de células e as verificações da execução limpa mais recente, sem alterar os resultados salvos da lição. Em resumo:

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

Esse é todo o pipeline de assinatura. Os exercícios no notebook percorrem cada etapa.

## Verificação de um recibo e detecção de adulterações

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

Esta função recebe um recibo e a chave pública do emissor, e retorna `True` se a assinatura é válida e `False` caso contrário, inclusive quando a entrada está malformada. Não há chamada de rede nem serviço de verificação: depois que você obtém a chave do emissor, a verificação é totalmente local e offline. O que ela ainda exige é essa chave, obtida de algum lugar que não seja o próprio recibo.

Para ver a detecção de adulterações em ação, o notebook percorre estas etapas:

1. Produzir um recibo válido e confirmar que ele é verificado.
2. Modificar um byte do `tool_args_hash` campo.
3. Executar novamente a verificação e observar a falha.
4. Adulterar novamente, mas desta vez assinar com uma chave gerada pelo invasor e incorporá-la ao recibo.

Vale a pena refletir sobre a etapa 4. Esse recibo é internamente consistente: sua assinatura é genuína para o conteúdo e para a chave que ele contém, então ele é verificado com a chave incorporada. Ele só falha quando é conferido com a chave real do emissor. As etapas 2 e 3 detectam um invasor que não se deu ao trabalho de assinar novamente; a etapa 4 detecta quem o fez.

Essa é a demonstração prática de que os recibos evidenciam adulterações: qualquer alteração em um campo assinado rompe a assinatura, desde que você verifique usando uma chave que o invasor não forneceu. O `signature` próprio objeto não faz parte dos bytes assinados, e é por isso que a chave usada na verificação precisa vir de algum lugar que não seja o recibo.

## Encadeamento de recibos para agentes com várias etapas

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

Cada recibo registra o hash do recibo anterior. Para remover silenciosamente o recibo 2, um invasor teria que:

- Modificar o `previous_receipt_hash` campo do recibo 3 (o que rompe a assinatura do recibo 3), OU
- Forjar uma nova assinatura em um recibo 3 modificado (o que exige a chave privada do agente).

Se a chave privada estiver em um cofre de chaves de hardware e os verificadores conferirem cada recibo com a chave pública do emissor, obtida de forma independente (por exemplo, de um JWK Set publicado ou de um valor de configuração fixado), nenhum dos ataques será viável sem ser detectado. Publicar a chave dentro de cada recibo não basta: um invasor pode assinar novamente com a própria chave e incorporá-la, o que é uma fixture `04_resigned_receipt.json`.

O notebook percorre estas etapas:

1. Criar uma cadeia de três recibos.
2. Verificar se o `previous_receipt_hash` de cada recibo corresponde ao hash real do recibo anterior.
3. Adulterar um recibo no meio da cadeia e observar a cadeia se romper exatamente naquele ponto.

É assim que você produz uma trilha de auditoria que um auditor externo pode verificar usando suas
próprias chaves de emissor fixadas e pontos de verificação da cadeia, sem confiar no seu armazenamento mutável de logs.

## O que os recibos comprovam (e o que não comprovam)

Esta é a seção mais importante da lição. Os recibos são poderosos, mas seu poder tem limites.

**Os recibos comprovam três coisas:**

1. **Atribuição**: uma chave específica assinou um payload específico.
2. **Integridade**: o payload não foi alterado desde a assinatura.
3. **Ordenação dentro de uma sequência apresentada e verificada**: este recibo está vinculado ao recibo anterior.

**Os recibos NÃO comprovam:**

1. **Correção**: que a ação do agente foi a ação correta. Um recibo pode ser assinado para uma resposta errada tão facilmente quanto para uma resposta certa.
2. **Conformidade com a política**: que a política referenciada em `policy_id` foi realmente avaliada ou que teria permitido essa ação se fosse consultada. O recibo registra o que foi declarado, não o que foi aplicado.
3. **Identidade além da chave**: o recibo diz "esta chave assinou este conteúdo". Não diz "este humano autorizou isto". Associar uma chave a uma pessoa ou organização exige uma infraestrutura de identidade separada (como um diretório, um registro de chaves públicas etc.).
4. **Veracidade das entradas**: se o agente recebe um prompt manipulado e age com base nele, o recibo registra fielmente a ação. Os recibos vêm depois da validação das entradas; não a substituem.
5. **Execução ou efeito no mundo real**: um recibo pós-chamada registra o que o emissor afirma ter acontecido. Comprovar o recebimento ou reconciliar um efeito externo exige evidências do executor real ou do limite do provedor.
6. **Completude**: a ausência de um recibo pode significar que a ação foi bloqueada, omitida, perdida ou não instrumentada. A ausência só se torna evidência dentro de uma população fechada autenticada.
7. **Horário confiável**: um carimbo de data e hora assinado comprova que o signatário incluiu aquele valor, não que o valor estava correto. Um horário confiável exige uma autoridade de tempo separada ou um ponto de verificação testemunhado.

**A chave no recibo não é a chave usada na verificação.** Isso decorre do ponto 3, e é o lugar em que essa distinção precisa mudar seu código, não apenas seu entendimento. O `public_key` no exemplo acima está ali para que o exemplo seja autocontido. Um verificador nunca deve confiar nele. Qualquer pessoa pode pegar um recibo, alterá-lo, assiná-lo com uma chave que gerou e incorporá-la; o resultado é perfeitamente verificado contra si mesmo. Isso é uma fixture `04_resigned_receipt.json` em `sample_receipts/`, e é por isso que `verify_receipt` acima recebe a chave como argumento em vez de lê-la do recibo. Obtenha a chave do emissor de forma independente, no JWK Set da Lista de verificação de produção abaixo ou em outra âncora fixada previamente, e faça a verificação com ela. Uma assinatura verificada com uma chave que chegou no mesmo envelope comprova apenas que o envelope é internamente consistente.

Esse limite importa por dois motivos:

- Ele mostra para que os recibos são úteis: tornar o comportamento do agente auditável e evidenciar adulterações, inclusive entre organizações.
- Ele mostra quais camadas adicionais ainda são necessárias: validação de entradas (Lição 6), aplicação de políticas (abordada brevemente abaixo), e infraestrutura de identidade (fora do escopo desta lição).

Um erro comum é supor que "temos recibos" significa "estamos sob governança". Não significa. Os recibos são uma base. A governança é o sistema que você constrói sobre ela.

## Vinculação da assinatura de um aprovador à ação exata

Vale a pena dedicar uma seção própria ao item 3 acima: um recibo de ação diz "esta chave assinou este conteúdo", nunca "um humano autorizou isto". Para ações de alto risco (reembolsos, exclusões, transferências bancárias), uma assinatura separada de um aprovador pode vincular a ação exata. Associar essa chave a uma pessoa e verificar a presença humana continuam sendo responsabilidades separadas.

O notebook complementar `code_samples/human-authorization-receipts.ipynb` adiciona um segundo tipo de recibo, `human.approval.v1`, no mesmo formato de envelope dos recibos desta lição (um payload tipado assinado com Ed25519 sobre seus bytes canônicos JCS, com o objeto `signature` fora dos bytes assinados). Uma chave de aprovador assina a **ação canônica completa e seu digest**; uma chave de agente assina uma declaração que contém o **mesmo digest da ação** e um `parent_approval_ref`, o `receipt_hash` da aprovação, seguindo a mesma convenção de `previous_receipt_hash` na cadeia criada acima. Um `verify_chain` percorre os dois artefatos usando **registros de chaves fixados separados** (chaves de aprovadores versus chaves de agentes), portanto o caminho do código é compartilhado, mas as autoridades nunca são as mesmas.

A propriedade obtida, expressa com cuidado: *a chave do aprovador fixada assinou esta
ação exata, e a chave do agente assinou posteriormente uma declaração que contém o mesmo digest da ação.*
Isso é uma evidência útil, mas não comprova por si só que a ação foi executada. Para
controlar a execução, a aprovação exata também precisa ser reservada e consumida uma única vez no
limite do executor real; resultados desconhecidos do provedor devem continuar desconhecidos, em vez de serem
repetidos às cegas. Os fixtures de recusa do notebook testam a camada da cadeia de recibos:

- adulterações, confusão de representante, chaves forjadas em qualquer um dos lados e entradas malformadas;
- **autoridade obsoleta**: uma assinatura que ainda é verificada, mas recusada mesmo assim porque a versão da política mudou, a chave do aprovador foi removida do registro fixado ou a aprovação expirou antes do horário de verificação informado;
- **substituição do digest**: um recibo de ação assinado validamente que aponta para uma aprovação *real* que vincula uma ação canônica *diferente* .

Cada falha é recusada com um motivo distinto, para que um auditor que leia uma recusa consiga saber se a autoridade ficou obsoleta ou se a ação alegada foi alterada. A verificação é somente leitura e pode ser repetida: ela não consome a aprovação nem invoca um provedor. Um executor separado precisa de proteção durável e atômica contra repetição, além de resultados explícitos de sucesso, falha e indeterminação. O recibo de aprovação humana é uma composição educacional definida por esta lição, não um tipo de recibo definido por `draft-farley-acta-signed-receipts`.

## Referências de produção

O código Python desta lição é intencionalmente mínimo para que você possa ler cada linha e entender exatamente o que está acontecendo. Em produção, você tem duas opções:

1. **Desenvolver diretamente sobre as primitivas criptográficas.** As 50 linhas que você viu acima são suficientes para muitos casos de uso. PyNaCl (Ed25519) e o `jcs` pacote (JSON canônico) são bibliotecas bem mantidas e auditadas.

2. **Usar uma biblioteca de recibos pronta para produção.** Vários projetos de código aberto implementam o mesmo padrão com recursos adicionais (rotação de chaves, verificação em lote, distribuição de JWK Set e integração com mecanismos de políticas):
   - O pipeline de assinatura usa as convenções de JCS e escopo de assinatura de um Internet-Draft independente da IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisão 02). O recibo educacional plano desta lição difere do `{payload, signature}` envelope do draft e não é apresentado como uma implementação em conformidade. O draft publica um conjunto compartilhado de testes de conformidade ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para implementações que visam seu formato de transmissão.
   - O Microsoft Agent Governance Toolkit combina recibos com decisões de políticas baseadas em Cedar; consulte o Tutorial 33 nesse repositório para ver um exemplo completo.
   - Os pacotes `protect-mcp` (npm) e `@veritasacta/verify` (npm) oferecem uma implementação baseada em Node para assinatura de recibos e verificação offline, destinada a envolver qualquer servidor MCP com uma trilha de auditoria à prova de adulteração, incluindo um fluxo retido para coassinatura, no qual uma ação pausada emite um recibo de aprovação vinculado ao resumo da ação (com suporte de WebAuthn no fluxo para desktop), seguindo o mesmo padrão de recibo de aprovação do notebook sobre autorização humana acima.
   - O **[nobulex](https://github.com/arian-gogani/nobulex)** SDK Python (`pip install nobulex`) oferece o mesmo padrão de assinatura Ed25519 + JCS em Python, com integrações com LangChain e CrewAI, incluindo vetores de teste de validação cruzada publicados e um mapeamento de conformidade contribuído por meio de [PR da OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protocolo EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** oferece uma camada complementar de aplicação de ações exatas: recibos de aprovação verificáveis offline, autoridade WebAuthn ou de quórum fixada, consumo único no limite do executor e um caminho explícito para resultados indeterminados. Seus adaptadores de framework tratam o recibo como evidência necessária, não como prova de que um efeito externo ocorreu.

A decisão entre criar sua própria solução e usar uma biblioteca espelha a decisão entre escrever sua própria biblioteca JWT e usar uma testada: ambas são razoáveis; a biblioteca economiza tempo e reduz a superfície de auditoria; a abordagem feita do zero obriga você a entender cada primitiva. Esta lição ensina o caminho feito do zero para que você tenha a base necessária para qualquer uma das opções.

## Teste de Conhecimento

Teste sua compreensão antes de passar para o exercício prático.

**1. Um recibo é assinado com a chave privada Ed25519 do agente. O auditor tem apenas a chave pública. O auditor pode verificar o recibo offline?**

<details>
<summary>Resposta</summary>

Sim, a verificação criptográfica exige apenas a chave pública e os bytes assinados. O
auditor ainda precisa obter e fixar a chave pública aceita independentemente do recibo.
Não é necessária nenhuma chamada de rede depois que essa configuração de confiança é estabelecida.
</details>

**2. Um invasor modifica o campo `policy_id` de um recibo para alegar que ele foi regido por uma política mais permissiva. A assinatura foi feita sobre o payload original. O que acontece durante a verificação?**

<details>
<summary>Resposta</summary>

A verificação falha. A assinatura foi calculada sobre os bytes canônicos do payload original; modificar qualquer campo do payload altera esses bytes e invalida a assinatura. O invasor precisaria da chave privada para produzir uma nova assinatura válida, mas não a possui.
</details>

**3. Por que o recibo inclui um `tool_args_hash` e um `result_hash` em vez dos argumentos e do resultado brutos?**

<details>
<summary>Resposta</summary>

Dois motivos. Primeiro, talvez seja necessário arquivar ou transmitir o recibo em ambientes nos quais o vazamento do conteúdo bruto (dados pessoais, dados comerciais) seja um problema. O hashing mantém o recibo pequeno e o conteúdo privado; o auditor verifica se o hash corresponde a uma cópia do conteúdo real armazenada separadamente. Segundo, os hashes têm tamanho fixo; um recibo com hashes tem tamanho limitado, independentemente do tamanho das entradas e saídas.
</details>

**4. O campo `previous_receipt_hash` vincula cada recibo ao seu antecessor. Se um invasor excluir silenciosamente um recibo do meio de uma cadeia, o que se torna inválido?**

<details>
<summary>Resposta</summary>

Todos os recibos que vieram depois do excluído. Seus campos `previous_receipt_hash` deixam de corresponder à cadeia real (porque o recibo ao qual faziam referência não existe mais, ou a cadeia agora aponta para um antecessor diferente). Para ocultar a exclusão, o invasor teria que assinar novamente todos os recibos posteriores, o que exige a chave privada do emissor. Uma nova assinatura feita com qualquer outra chave falha quando verificada com a chave do emissor.
</details>

**5. Um recibo é verificado sem problemas. Isso prova que a ação do agente estava correta, era válida ou estava em conformidade com a política?**

<details>
<summary>Resposta</summary>

Não. Sob uma chave fixada e no contexto da cadeia, um recibo válido prova a atribuição da assinatura,
a integridade do conteúdo e o vínculo com o antecessor apresentado. Ele NÃO prova que a
ação estava correta ou foi executada, que a política foi avaliada, que o carimbo de data/hora é
confiável ou que o conjunto de registros está completo. Este é o limite mais importante da lição.
</details>

## Exercício Prático

Abra `code_samples/18-signed-receipts.ipynb` e conclua as quatro seções:

1. **Seção 1**: Assine seu primeiro recibo e verifique-o.
2. **Seção 2**: Adultere o recibo e observe a falha na verificação.
3. **Seção 3**: Crie uma cadeia com três recibos e verifique a integridade da cadeia.
4. **Seção 4**: Aplique o padrão a um agente criado com o Microsoft Agent Framework: envolva uma chamada de ferramenta com assinatura de recibo e, em seguida, verifique o recibo independentemente.

**Desafio extra 1:** estenda o esquema do recibo com um campo adicional de sua escolha (por exemplo, um ID de solicitação para rastreamento), atualize a lógica de assinatura canônica para incluí-lo e confirme que o recibo continua passando pela verificação sem alterações. Em seguida, modifique o campo após a assinatura e confirme que a verificação falha. Isso obriga você a entender como cada byte da codificação canônica contribui para a assinatura.

**Desafio extra 2:** calcule o hash SHA-256 de dois dos seus recibos juntos (concatenando seus bytes canônicos em uma ordem determinística) e incorpore o resumo resultante como um novo campo em um terceiro recibo antes de assiná-lo. Verifique se os três recibos continuam passando pela verificação sem alterações. Você acabou de criar uma prova de inclusão de uma etapa: qualquer pessoa que tenha o terceiro recibo pode provar que os dois primeiros existiam quando ele foi assinado, sem precisar revelar o conteúdo deles. Esse é o padrão usado em grande escala por recibos com divulgação seletiva (compromissos de Merkle, RFC 6962).

## Conclusão

Os recibos criptográficos oferecem aos agentes de IA uma trilha de auditoria que é:

- **Verificável de forma independente sob confiança fixada**: uma parte com chaves públicas aceitas e bytes assinados pode verificar sem depender de um serviço.
- **Evidente em caso de adulteração**: qualquer modificação invalida a assinatura.
- **Portátil**: um recibo é um pequeno arquivo JSON; pode ser arquivado, transmitido e verificado em qualquer lugar.
- **Alinhado a padrões**: baseado em Ed25519 (RFC 8032), JCS (RFC 8785)e SHA-256, primitivas amplamente utilizadas.

Eles não substituem a validação de entradas, a aplicação de políticas, a admissão pelo executor,
as evidências de resultado, os controles de completude ou a infraestrutura de identidade. São a base
dessas camadas. Em fluxos de trabalho regulamentados ou entre várias organizações, os recibos tornam declarações específicas do
emissor verificáveis de forma independente, segundo a configuração de confiança do próprio auditor.

A principal conclusão: os recibos provam que uma determinada chave assinou determinado
conteúdo. Um carimbo de data/hora incluído é uma declaração do signatário, a menos que receba atestação de tempo separada. Um
recibo não prova que seu conteúdo era verdadeiro, que uma ação foi executada ou que o
conjunto de registros está completo. Mantenha essas distinções bem claras.

## Lista de Verificação para Produção

Quando estiver pronto para avançar desta lição e implantar agentes com recibos assinados em um ambiente real:

- [ ] **Tire a chave de assinatura do laptop do desenvolvedor.** Use o Azure Key Vault, o AWS KMS ou um módulo de segurança de hardware. A chave privada que assina seus recibos nunca deve ficar no controle de versão nem em texto simples nas máquinas da aplicação.
- [ ] **Estabeleça a confiança nas chaves do verificador.** Publique as chaves por meio de um JWK Set ou registro; em seguida, faça com que as partes confiantes fixem a identidade do emissor aceito, o conjunto de chaves e a política de rotação fora dos recibos individuais. Uma chave incluída no próprio recibo não é, por si só, uma âncora de confiança.
- [ ] **Ancore a cadeia externamente.** Grave periodicamente o hash mais recente do topo da cadeia em um log de transparência (Sigstore Rekor, autoridade de carimbo de data/hora RFC 3161 ou um segundo sistema interno) para que uma parte externa possa confirmar: “esta cadeia existia neste momento”.
- [ ] **Armazene os recibos de forma imutável.** Armazenamento de blobs somente para acréscimo (Azure Storage com políticas de imutabilidade, AWS S3 Object Lock) impede que alguém de dentro altere o histórico na camada de armazenamento.
- [ ] **Defina a retenção.** Muitos regimes de conformidade exigem retenção por vários anos. Planeje o crescimento dos recibos (cada recibo tem ~500 bytes; um agente que faz 10 mil chamadas por dia produz ~1,8 GB por ano).
- [ ] **Documente o que os recibos não cobrem.** Os recibos provam atribuição, integridade e ordenação. Seu manual de operações deve listar explicitamente quais controles adicionais (validação de entradas, aplicação de políticas, limitação de taxa e infraestrutura de identidade) fazem parte da sua postura de governança junto com os recibos.

### Tem Mais Dúvidas sobre Como Proteger Agentes de IA?

Participe do [Discord do Microsoft Foundry](https://aka.ms/ai-agents/discord) para conhecer outros estudantes, participar de horários de atendimento e obter respostas às suas dúvidas sobre agentes de IA.

## Além desta Lição

Esta lição aborda a assinatura de recibos individuais e sequências encadeadas por hash. As mesmas primitivas podem ser combinadas em vários padrões mais avançados que você talvez encontre à medida que sua postura de governança amadurecer:

- **Divulgação seletiva.** Quando os campos de um recibo são comprometidos de forma independente (árvore de Merkle no estilo RFC 6962), você pode revelar campos específicos a determinados auditores e provar que os demais não foram alterados sem expô-los. Isso é útil quando o mesmo recibo precisa atender tanto a uma auditoria abrangente (que exige completude) quanto a regulamentações de minimização de dados, como o GDPR (que exigem que o auditor veja o mínimo necessário).
- **Revogação de recibos.** Se uma chave de assinatura for comprometida, você precisará de uma forma de marcar como não confiáveis todos os recibos assinados por essa chave a partir de determinado momento. Padrões comuns: chaves de assinatura de curta duração mais uma lista de revogação publicada, ou um log de transparência com entradas de revogação.
- **Bilateral / recibos com assinatura dividida.** Algumas implementações dividem o payload assinado em partes pré-execução (`authorization_*`) e pós-execução (`result_*`) com assinaturas independentes, o que é útil quando a decisão de autorização e o resultado observado são produzidos por atores diferentes ou em momentos diferentes. Isso se combina de forma aditiva com o formato de recibo ensinado nesta lição.
- **Composição de payload.** Um recibo sela quaisquer bytes que você inserir nele `result_hash`. Payloads do mundo real costumam ser mais ricos do que o resultado de uma única chamada de ferramenta: raciocínio anterior à decisão (previsão do modelo, opções consideradas, evidências e sua completude, postura de risco, cadeia de responsabilização, resultado da etapa de controle) tudo isso pode ficar dentro do payload, selado por um único recibo. Isso mantém o formato do recibo minimalista e permite que os esquemas de payload evoluam conforme cada domínio.
- **Conformidade entre implementações.** Várias implementações independentes do mesmo formato de recibo (Python, TypeScript, Rust, Go) verificam umas às outras usando vetores de teste compartilhados. Se você criar sua própria implementação, validá-la com vetores publicados confirma a compatibilidade do formato de transmissão.
- **Migração pós-quântica.** Ed25519 é amplamente utilizado atualmente, mas não é resistente a ataques quânticos. Um rótulo `alg` não basta para migrar: um perfil precisa definir a codificação de chaves ML-DSA, os bytes assinados canônicos, a verificação, a política das partes confiantes, a resistência a rebaixamentos e a semântica da transição. Planeje e teste uma transição com dupla assinatura usando vetores compartilhados antes de afirmar compatibilidade.

## Recursos Adicionais

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft da IETF: Recibos de Decisão Assinados para Controle de Acesso entre Máquinas</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA Responsável para Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmo de Assinatura Digital de Curva Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Esquema de Canonicalização JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparência de Certificados</a> (Construção de árvore de Merkle usada por recibos com divulgação seletiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Recibos de Decisão Verificáveis Offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vetores de teste de conformidade entre implementações</a> para o formato de recibo usado nesta lição (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentação do PyNaCl</a> (Ed25519 em Python)

## Lição Anterior

[Criando agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->