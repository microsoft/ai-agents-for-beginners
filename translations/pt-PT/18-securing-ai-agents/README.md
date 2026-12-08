[Ver o vídeo da lição: Proteger agentes de IA com recibos criptográficos](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(O vídeo da lição e a miniatura serão adicionados pela equipa de conteúdos da Microsoft após a integração, seguindo o padrão das lições 14 / 15.)_

# Proteger agentes de IA com recibos criptográficos

## Introdução

Esta lição aborda:

- Porque é que os rastos de auditoria dos agentes de IA são importantes para a conformidade, a depuração e a confiança.
- O que é um recibo criptográfico e em que difere de uma linha de registo não assinada.
- Como produzir um recibo assinado para uma chamada de ferramenta de um agente em Python simples.
- Como verificar um recibo offline e detetar adulterações.
- Como encadear recibos para que a remoção ou reordenação de um deles quebre a cadeia.
- O que os recibos comprovam e o que explicitamente não comprovam.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Identificar os modos de falha que motivam a proveniência criptográfica das ações dos agentes.
- Produzir um recibo assinado com Ed25519 sobre um payload JSON canónico.
- Verificar um recibo de forma independente, usando apenas a chave pública do signatário.
- Detetar adulterações ao voltar a executar a verificação num recibo modificado.
- Criar uma sequência de recibos encadeados por hash e explicar a importância da cadeia.
- Reconhecer a fronteira entre o que os recibos comprovam (atribuição, integridade, ordenação) e o que não comprovam (correção da ação, solidez da política).

## O problema: o rasto de auditoria do seu agente

Imagine que implementou um agente de IA para a Contoso Travel. O agente lê pedidos de clientes, chama uma API de voos para consultar opções e reserva lugares em nome do cliente. No último trimestre, o agente processou 50 000 reservas.

Hoje chega um auditor. Faz uma pergunta simples: "Mostre-me o que o seu agente fez."

Entrega-lhe os seus ficheiros de registo. O auditor olha para eles e faz a pergunta mais difícil: "Como sei que estes registos não foram editados?"

Este é o problema do rasto de auditoria. Atualmente, a maioria das implementações de agentes depende de:

- **Registos da aplicação**: escritos pelo próprio agente, editáveis por qualquer pessoa com acesso ao sistema de ficheiros.
- **Serviços de registo na cloud**: invioláveis ao nível da plataforma, mas apenas se o auditor confiar no operador da plataforma.
- **Registos de transações da base de dados**: adequados a alterações na base de dados, mas não a chamadas arbitrárias a ferramentas.

Nenhuma destas opções responde à pergunta do auditor sem exigir que este confie em alguém (em si, no seu fornecedor de cloud, no seu fornecedor de bases de dados). Para utilização interna, essa confiança é muitas vezes aceitável. Para cargas de trabalho regulamentadas (finanças, cuidados de saúde, qualquer atividade sujeita ao Regulamento da UE relativo à IA), não é.

Os recibos criptográficos restringem este problema ao permitir que uma declaração assinada seja verificada
de forma independente. O auditor continua a precisar de uma razão, obtida por outra via, para confiar na chave de assinatura e
no componente que produziu a declaração. Uma chave incorporada comprova a coerência interna,
não a identidade do emissor nem o local de aplicação.

## O que é um recibo criptográfico?

Um recibo é um objeto JSON que regista o que um agente fez, assinado com uma assinatura digital.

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

Um recibo mínimo tem este aspeto:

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

Há três propriedades que fazem o trabalho:

1. **A assinatura**. O recibo é assinado pelo gateway do agente com uma chave privada Ed25519. Qualquer pessoa com a chave pública correspondente pode verificar a assinatura offline. A parte que confia tem de fixar essa chave ou obtê-la de um registo fidedigno externo ao recibo. A adulteração de qualquer campo assinado invalida a assinatura.

2. **Codificação canónica**. Antes de ser assinado, o recibo é serializado usando o JSON Canonicalization Scheme (JCS, RFC 8785). Isto garante que duas implementações que produzam o mesmo recibo lógico geram resultados byte a byte idênticos. Sem canonicalização, diferentes serializadores JSON produziriam assinaturas diferentes para o mesmo conteúdo.

3. **Encadeamento de hashes**. O campo `previous_receipt_hash` liga cada recibo ao anterior. Remover ou reordenar um recibo quebra a sequência apresentada. A deteção de truncamento ou de uma reescrita controlada pelo signatário também requer uma cabeça de cadeia atual fixada, um ponto de verificação testemunhado de forma independente ou um compromisso autenticado de população fechada.

Em conjunto, estas propriedades proporcionam três garantias:

- **Atribuição a uma chave**: esta chave assinou este conteúdo. A identidade organizacional ou humana requer uma associação fidedigna à chave.
- **Integridade**: o conteúdo não foi alterado desde que foi assinado.
- **Ordenação dentro da sequência verificada**: este recibo liga-se ao recibo anterior.

## Produzir um recibo em Python

Não precisa de uma biblioteca especial para produzir um recibo. As primitivas criptográficas estão amplamente disponíveis e a lógica resume-se a algumas dezenas de linhas de Python.

Os exercícios práticos em `code_samples/18-signed-receipts.ipynb` percorrem todo o fluxo. O `code_samples/18-signed-receipts.execution-receipt.json` sob controlo de código-fonte regista o hash exato do bloco de notas, o ambiente Python, a contagem de células e as verificações da última execução limpa, sem alterar os resultados guardados da lição. A versão resumida:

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

Esse é todo o processo de assinatura. Os exercícios no bloco de notas percorrem cada passo.

## Verificar um recibo e detetar adulterações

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

Esta função recebe um recibo e a chave pública do emissor e devolve `True` se a assinatura for válida e `False` caso contrário, inclusive quando a entrada está malformada. Não é necessária uma chamada de rede nem um serviço de verificação: assim que tiver a chave do emissor, a verificação é inteiramente local e offline. O que continua a ser necessário é essa chave, obtida de outro lugar que não o próprio recibo.

Para ver a deteção de adulterações em ação, o bloco de notas percorre:

1. A produção de um recibo válido e a confirmação de que a verificação é bem-sucedida.
2. A modificação de um byte do campo `tool_args_hash`.
3. A nova execução da verificação e a observação da sua falha.
4. Uma nova adulteração, mas desta vez com assinatura renovada através de uma chave gerada pelo atacante e incorporada no recibo.

O passo 4 merece atenção. Esse recibo é internamente coerente: a sua assinatura é genuína para o seu conteúdo e para a chave que contém, pelo que é validado com a chave que contém. Só falha quando é verificado com a chave real do emissor. Os passos 2 e 3 detetam um atacante que não se deu ao trabalho de voltar a assinar; o passo 4 deteta aquele que o fez.

Esta é a demonstração prática de que os recibos permitem detetar adulterações: qualquer alteração a um campo assinado quebra a assinatura, desde que a verificação seja feita com uma chave que o atacante não tenha fornecido. O próprio objeto `signature` está fora dos bytes assinados, razão pela qual a chave com que verifica tem de vir de outro lugar que não o recibo.

## Encadear recibos para agentes com vários passos

Um recibo assinado protege uma ação. Uma cadeia de recibos protege uma sequência.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Cada recibo regista o hash do recibo anterior. Para remover silenciosamente o recibo 2, um atacante teria de:

- Modificar o campo `previous_receipt_hash` do recibo 3 (o que quebra a assinatura do recibo 3), OU
- Forjar uma nova assinatura num recibo 3 modificado (o que exige a chave privada do agente).

Se a chave privada estiver num cofre de chaves de hardware e os verificadores validarem cada recibo com a chave pública do emissor, obtida de forma independente (um JWK Set publicado ou um valor de configuração fixado), nenhum dos ataques é viável sem ser detetado. Publicar a chave dentro de cada recibo não é suficiente: um atacante pode voltar a assinar com a sua própria chave e incorporá-la, o que corresponde à fixture `04_resigned_receipt.json`.

O bloco de notas percorre:

1. A criação de uma cadeia de três recibos.
2. A verificação de que o `previous_receipt_hash` de cada recibo corresponde ao hash real do recibo anterior.
3. A adulteração de um recibo a meio da cadeia e a observação da quebra exatamente nesse ponto.

É assim que se produz um rasto de auditoria que um auditor externo pode verificar usando as suas
próprias chaves de emissor e pontos de verificação da cadeia fixados, sem confiar no seu arquivo de registos mutável.

## O que os recibos comprovam (e o que não comprovam)

Esta é a secção mais importante desta lição. Os recibos são poderosos, mas o seu poder tem limites.

**Os recibos comprovam três coisas:**

1. **Atribuição**: uma chave específica assinou um payload específico.
2. **Integridade**: o payload não foi alterado desde que foi assinado.
3. **Ordenação dentro de uma sequência apresentada e verificada**: este recibo liga-se ao recibo anterior.

**Os recibos NÃO comprovam:**

1. **Correção**: que a ação do agente foi a ação correta. Um recibo pode ser assinado para uma resposta errada tão facilmente como para uma resposta certa.
2. **Conformidade com a política**: que a política referenciada em `policy_id` foi realmente avaliada, ou que teria permitido esta ação se tivesse sido verificada. O recibo regista o que foi declarado, não o que foi aplicado.
3. **Identidade para além da chave**: o recibo diz "esta chave assinou este conteúdo". Não diz "esta pessoa autorizou isto". Associar uma chave a uma pessoa ou organização requer uma infraestrutura de identidade separada (um diretório, um registo de chaves públicas, etc.).
4. **Veracidade das entradas**: se o agente receber um pedido manipulado e agir com base nele, o recibo regista fielmente a ação. Os recibos são posteriores à validação da entrada, não a substituem.
5. **Execução ou efeito no mundo real**: um recibo posterior à chamada regista o que o seu emissor afirma ter acontecido. Comprovar a admissão ou reconciliar um efeito externo requer evidências do executor real ou do limite do fornecedor.
6. **Completude**: a ausência de um recibo pode significar que a ação foi bloqueada, omitida, perdida ou não instrumentada. A ausência só se torna evidência dentro de uma população fechada autenticada.
7. **Hora fidedigna**: um carimbo temporal assinado comprova que o signatário incluiu esse valor, não que o valor estivesse correto. Uma hora fidedigna requer uma autoridade de tempo separada ou um ponto de verificação testemunhado.

**A chave no recibo não é a chave com que verifica.** Isto decorre do ponto 3 e é o único caso em que a distinção tem de alterar o seu código, e não apenas a sua compreensão. O `public_key` no exemplo acima serve para que o exemplo seja autónomo. Um verificador nunca deve confiar nele. Qualquer pessoa pode pegar num recibo, alterá-lo, assiná-lo com uma chave que gerou e incorporar essa chave; o resultado é validado perfeitamente em relação a si próprio. Essa é a fixture `04_resigned_receipt.json` em `sample_receipts/`, e é por isso que `verify_receipt` acima recebe a chave como argumento em vez de a ler do recibo. Obtenha a chave do emissor de forma independente, a partir do JWK Set na Lista de verificação para produção abaixo ou de outro ponto de confiança que tenha fixado antecipadamente, e faça a verificação com essa chave. Uma assinatura verificada com uma chave recebida no mesmo envelope comprova apenas que o envelope é internamente coerente.

Este limite é importante por duas razões:

- Indica para que servem os recibos: tornar o comportamento dos agentes auditável e permitir detetar adulterações, mesmo entre diferentes organizações.
- Indica de que camadas adicionais continua a precisar: validação de entradas (lição 6), aplicação de políticas (abordada brevemente abaixo) e infraestrutura de identidade (fora do âmbito desta lição).

Um erro comum é presumir que "temos recibos" significa "temos governação". Não significa. Os recibos são uma base. A governação é o sistema que se constrói sobre essa base.

## Associar a assinatura de um aprovador à ação exata

O ponto 3 acima merece uma secção própria: um recibo de ação diz "esta chave assinou este conteúdo", nunca "uma pessoa autorizou isto". Para ações de alto risco (reembolsos, eliminações, transferências bancárias), uma assinatura separada de um aprovador pode associar-se à ação exata. Associar essa chave a uma pessoa e verificar a presença humana continuam a ser responsabilidades separadas.

O bloco de notas complementar `code_samples/human-authorization-receipts.ipynb` acrescenta um segundo tipo de recibo, `human.approval.v1`, com o mesmo formato de envelope dos recibos da lição (um payload tipado assinado com Ed25519 sobre os seus bytes JCS canónicos, com o objeto `signature` fora dos bytes assinados). Uma chave de aprovador assina a **ação canónica completa e o seu resumo**; uma chave de agente assina uma declaração que contém o **mesmo resumo da ação** e um `parent_approval_ref`, o `receipt_hash` da aprovação, seguindo a mesma convenção que `previous_receipt_hash` na cadeia criada acima. Um `verify_chain` percorre ambos os artefactos usando **registos de chaves fixados separados** (chaves de aprovadores vs. chaves de agentes), pelo que o percurso do código é partilhado, mas as autoridades nunca o são.

A propriedade proporcionada, formulada cuidadosamente: *a chave de aprovador fixada assinou esta
ação exata, e a chave do agente assinou posteriormente uma declaração que contém o mesmo resumo da ação.*
Esta é uma evidência útil, mas, por si só, não prova que a ação foi executada. Para
controlar a execução, a aprovação exata também tem de ser reservada e consumida uma única vez no
limite do executor real; os resultados desconhecidos do fornecedor têm de permanecer desconhecidos, em vez de serem
repetidos cegamente. As fixtures de recusa do bloco de notas testam a camada da cadeia de recibos:

- adulteração, agente confuso, chaves forjadas de ambos os lados e entradas malformadas;
- **autoridade desatualizada**: uma assinatura que continua a ser validada, mas que, ainda assim, é recusada porque a versão da política mudou, a chave do aprovador foi retirada do registo fixado ou a aprovação expirou antes da hora de verificação fornecida;
- **substituição de resumo**: um recibo de ação validamente assinado que aponta para uma aprovação *real* que associa uma *ação canónica diferente*.

Cada falha é recusada com um motivo distinto, pelo que um auditor que leia uma recusa consegue perceber se a autoridade ficou desatualizada ou se a ação declarada mudou. A verificação é só de leitura e pode ser repetida: não consome a aprovação nem invoca um fornecedor. Um executor separado precisa de proteção contra repetição duradoura e atómica, bem como de resultados explícitos de sucesso, falha e indeterminado. O recibo de aprovação humana é uma composição pedagógica definida por esta lição, não um tipo de recibo definido por `draft-farley-acta-signed-receipts`.

## Referências para produção

O código Python nesta lição é intencionalmente mínimo, para que possa ler cada linha e perceber exatamente o que está a acontecer. Em produção, tem duas opções:

1. **Construir diretamente sobre as primitivas criptográficas.** As 50 linhas que viu acima são suficientes para muitos casos de utilização. PyNaCl (Ed25519) e o pacote `jcs` (JSON canónico) são bibliotecas bem mantidas e auditadas.

2. **Usar uma biblioteca de recibos pronta para produção.** Vários projetos de código aberto implementam o mesmo padrão com funcionalidades adicionais (rotação de chaves, verificação em lote, distribuição de conjuntos JWK, integração com motores de políticas):
   - O processo de assinatura utiliza as convenções JCS e de âmbito da assinatura de um rascunho independente de Internet da IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisão 02). O recibo educativo simples desta lição difere do envelope `{payload, signature}` do rascunho e não é apresentado como uma implementação conforme. O rascunho publica um conjunto de testes de conformidade partilhado ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para implementações que visam o seu formato de transmissão.
   - O Microsoft Agent Governance Toolkit combina recibos com decisões de políticas baseadas em Cedar; consulte o Tutorial 33 nesse repositório para ver um exemplo completo, de ponta a ponta.
   - Os pacotes `protect-mcp` (npm) e `@veritasacta/verify` (npm) fornecem uma implementação baseada em Node para assinatura de recibos e verificação offline, concebida para integrar qualquer servidor MCP com um registo de auditoria evidente contra adulteração, incluindo um fluxo de coassinatura pendente, no qual uma ação em pausa emite um recibo de aprovação associado ao resumo da ação (com suporte WebAuthn no fluxo de ambiente de trabalho), seguindo o mesmo padrão de recibo de aprovação do caderno sobre autorização humana apresentado acima.
   - O SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) fornece o mesmo padrão de assinatura Ed25519 + JCS em Python, com integrações com LangChain e CrewAI, incluindo vetores de teste de validação cruzada publicados e um mapeamento de conformidade contribuído através de [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** fornece uma camada complementar de aplicação de ações exatas: recibos de aprovação verificáveis offline, autoridade WebAuthn ou de quórum fixada, consumo único no limite do executor e um percurso explícito para resultados indeterminados. Os seus adaptadores de estruturas tratam um recibo como evidência necessária, e não como prova de que ocorreu um efeito externo.

A decisão entre criar a sua própria solução e utilizar uma biblioteca é semelhante à decisão entre escrever a sua própria biblioteca JWT e utilizar uma testada: ambas são razoáveis; a biblioteca poupa tempo e reduz a superfície de auditoria; a abordagem feita de raiz obriga-o a compreender cada primitiva. Esta lição ensina a abordagem feita de raiz para que tenha os fundamentos necessários para qualquer uma das opções.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de avançar para o exercício prático.

**1. Um recibo é assinado com a chave privada Ed25519 do agente. O auditor tem apenas a chave pública. O auditor consegue verificar o recibo offline?**

<details>
<summary>Resposta</summary>

Sim, a verificação criptográfica requer apenas a chave pública e os bytes assinados. O
auditor tem, ainda assim, de obter e fixar a chave pública aceite independentemente do recibo.
Não é necessária qualquer chamada de rede depois de estabelecida essa configuração de confiança.
</details>

**2. Um atacante modifica o campo `policy_id` de um recibo para alegar que este foi regido por uma política mais permissiva. A assinatura foi feita sobre a carga útil original. O que acontece durante a verificação?**

<details>
<summary>Resposta</summary>

A verificação falha. A assinatura foi calculada sobre os bytes canónicos da carga útil original; a modificação de qualquer campo da carga útil altera esses bytes, o que invalida a assinatura. O atacante precisaria da chave privada para produzir uma nova assinatura válida, mas não a possui.
</details>

**3. Porque é que o recibo inclui um `tool_args_hash` e um `result_hash` em vez dos argumentos e do resultado sem alterações?**

<details>
<summary>Resposta</summary>

Por dois motivos. Primeiro, pode ser necessário arquivar ou transmitir o recibo em ambientes onde a divulgação do conteúdo sem alterações (dados pessoais, dados comerciais) é problemática. O hashing mantém o recibo pequeno e o conteúdo privado; o auditor verifica se o hash corresponde a uma cópia do conteúdo real armazenada separadamente. Segundo, os hashes têm um tamanho fixo; um recibo com hashes tem um tamanho limitado, independentemente da dimensão das entradas e saídas.
</details>

**4. O campo `previous_receipt_hash` associa cada recibo ao seu antecessor. Se um atacante eliminar silenciosamente um recibo do meio de uma cadeia, o que é invalidado?**

<details>
<summary>Resposta</summary>

Todos os recibos posteriores ao eliminado. Os respetivos campos `previous_receipt_hash` deixam de corresponder à cadeia real (porque o recibo a que se referiam já não existe, ou porque a cadeia agora aponta para um antecessor diferente). Para ocultar a eliminação, o atacante teria de voltar a assinar todos os recibos posteriores, o que exige a chave privada do emissor. Uma nova assinatura com qualquer outra chave falha quando verificada com a chave do emissor.
</details>

**5. Um recibo é verificado sem problemas. Isso prova que a ação do agente estava correta, era sólida ou estava em conformidade com a política?**

<details>
<summary>Resposta</summary>

Não. Na presença de uma chave fixada e do contexto da cadeia, um recibo válido prova a atribuição da assinatura,
a integridade do conteúdo e uma ligação ao antecessor apresentado. NÃO prova que a
ação estava correta ou foi executada, que a política foi avaliada, que a data e hora são
fiáveis ou que o conjunto de registos está completo. Esta é a distinção mais importante da lição.
</details>

## Exercício prático

Abra `code_samples/18-signed-receipts.ipynb` e conclua as quatro secções:

1. **Secção 1**: Assine o seu primeiro recibo e verifique-o.
2. **Secção 2**: Altere o recibo e observe a falha da verificação.
3. **Secção 3**: Crie uma cadeia de três recibos e verifique a integridade da cadeia.
4. **Secção 4**: Aplique o padrão a um agente criado com o Microsoft Agent Framework: envolva uma chamada de ferramenta na assinatura de recibos e, em seguida, verifique o recibo independentemente.

**Desafio adicional 1:** amplie o esquema do recibo com um campo adicional à sua escolha (por exemplo, um ID de pedido para rastreio), atualize a lógica de assinatura canónica para o incluir e confirme que o recibo continua a ser validado corretamente. Em seguida, modifique o campo depois de assinar e confirme que a verificação falha. Isto obriga-o a compreender como cada byte da codificação canónica contribui para a assinatura.

**Desafio adicional 2:** calcule o hash SHA-256 de dois dos seus recibos em conjunto (concatenando os respetivos bytes canónicos por uma ordem determinística) e incorpore o resumo resultante como um novo campo num terceiro recibo antes de o assinar. Verifique se os três recibos continuam a ser validados corretamente. Acabou de criar uma prova de inclusão de um passo: qualquer pessoa que tenha o terceiro recibo pode provar que os dois primeiros existiam quando este foi assinado, sem precisar de revelar o respetivo conteúdo. Este é o padrão que os recibos com divulgação seletiva utilizam em grande escala (compromissos de Merkle, RFC 6962).

## Conclusão

Os recibos criptográficos proporcionam aos agentes de IA um registo de auditoria que é:

- **Verificável de forma independente sob confiança fixada**: uma entidade com chaves públicas aceites e bytes assinados pode verificar sem depender de um serviço.
- **Evidente contra adulteração**: qualquer modificação invalida a assinatura.
- **Portátil**: um recibo é um pequeno ficheiro JSON; pode ser arquivado, transmitido e verificado em qualquer lugar.
- **Alinhado com as normas**: baseado em Ed25519 (RFC 8032), JCS (RFC 8785) e SHA-256, primitivas amplamente utilizadas.

Não substituem a validação de entradas, a aplicação de políticas, a admissão pelo executor,
a evidência de resultados, os controlos de completude ou a infraestrutura de identidade. São uma base
para essas camadas. Em fluxos de trabalho regulamentados ou entre várias organizações, os recibos permitem
verificar declarações específicas do emissor de forma independente, de acordo com a configuração de confiança do auditor.

A conclusão mais importante: os recibos provam que uma determinada chave assinou determinado
conteúdo. Uma data e hora incluídas são uma declaração do signatário, salvo se forem atestadas por uma fonte temporal independente. Um
recibo não prova que o seu conteúdo era verdadeiro, que uma ação foi executada ou que o
conjunto de registos está completo. Mantenha estas distinções bem claras.

## Lista de verificação para produção

Quando estiver pronto para passar desta lição à implementação de agentes com assinatura de recibos num ambiente real:

- [ ] **Retire a chave de assinatura do computador portátil do programador.** Utilize Azure Key Vault, AWS KMS ou um módulo de segurança de hardware. A chave privada que assina os seus recibos nunca deve estar no controlo de versões nem em texto simples nas máquinas da aplicação.
- [ ] **Estabeleça a confiança nas chaves de verificação.** Publique as chaves através de um conjunto JWK ou de um registo e, em seguida, faça com que as partes dependentes fixem a identidade do emissor aceite, o conjunto de chaves e a política de rotação fora dos recibos individuais. Uma chave incorporada, por si só, não é uma âncora de confiança.
- [ ] **Ancore a cadeia externamente.** Escreva periodicamente o hash da cabeça da cadeia mais recente num registo de transparência (Sigstore Rekor, autoridade de datação RFC 3161 ou um segundo sistema interno) para que uma parte externa possa confirmar «esta cadeia existia nesta altura».
- [ ] **Armazene os recibos de forma imutável.** O armazenamento de objetos apenas de acréscimo (Azure Storage com políticas de imutabilidade, AWS S3 Object Lock) impede que um utilizador interno reescreva o histórico na camada de armazenamento.
- [ ] **Defina a política de retenção.** Muitos regimes de conformidade exigem retenção por vários anos. Planeie o crescimento dos recibos (cada recibo tem ~500 bytes; um agente que faz 10K chamadas por dia produz ~1,8 GB por ano).
- [ ] **Documente o que os recibos não abrangem.** Os recibos provam a atribuição, a integridade e a ordenação. O seu manual de operações deve enumerar explicitamente os controlos adicionais (validação de entradas, aplicação de políticas, limitação da taxa, infraestrutura de identidade) que acompanham os recibos no seu modelo de governação.

### Ainda tem dúvidas sobre como proteger agentes de IA?

Junte-se ao [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Para além desta lição

Esta lição aborda a assinatura de recibos individuais e sequências encadeadas por hash. As mesmas primitivas combinam-se em vários padrões mais avançados que poderá encontrar à medida que o seu modelo de governação amadurece:

- **Divulgação seletiva.** Quando os campos de um recibo são comprometidos individualmente (árvore de Merkle ao estilo RFC 6962), pode revelar campos específicos a auditores específicos e provar que os restantes não foram alterados sem os expor. Útil quando o mesmo recibo tem de satisfazer tanto uma auditoria abrangente (que exige completude) como regulamentos de minimização de dados, como o RGPD (que exigem que o auditor veja apenas o estritamente necessário).
- **Revogação de recibos.** Se uma chave de assinatura for comprometida, precisa de uma forma de marcar todos os recibos assinados por essa chave como não fiáveis a partir de determinado momento. Padrões comuns: chaves de assinatura de curta duração com uma lista de revogação publicada, ou um registo de transparência com entradas de revogação.
- **Recibos bilaterais / com assinatura dividida.** Algumas implementações dividem a carga útil assinada em partes anteriores à execução (`authorization_*`) e posteriores à execução (`result_*`), com assinaturas independentes; isto é útil quando a decisão de autorização e o resultado observado são produzidos por atores diferentes ou em momentos diferentes. Este padrão pode ser combinado com o formato de recibo ensinado nesta lição.
- **Composição da carga útil.** Um recibo sela quaisquer bytes que coloque em `result_hash`. As cargas úteis do mundo real são muitas vezes mais ricas do que o resultado de uma única chamada de ferramenta: o raciocínio anterior à decisão (previsão do modelo, opções consideradas, evidências e respetiva completude, perfil de risco, cadeia de responsabilização, resultado da etapa de controlo) pode ser incluído na carga útil e selado por um único recibo. Isto mantém o formato do recibo mínimo, permitindo que os esquemas das cargas úteis evoluam de acordo com cada domínio.
- **Conformidade entre implementações.** Várias implementações independentes do mesmo formato de recibo (Python, TypeScript, Rust, Go) verificam-se mutuamente com vetores de teste partilhados. Se criar a sua própria implementação, a validação com vetores publicados confirma a compatibilidade do formato de transmissão.
- **Migração pós-quântica.** Ed25519 está amplamente implementado atualmente, mas não é resistente a ataques quânticos. Uma etiqueta `alg`, por si só, não constitui uma migração: um perfil tem de definir a codificação de chaves ML-DSA, os bytes assinados canónicos, a verificação, a política das partes dependentes, a resistência a retrocessos e a semântica da transição. Planeie e teste uma transição com assinatura dupla face a vetores partilhados antes de fazer afirmações de compatibilidade.

## Recursos adicionais

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Rascunho de Internet da IETF: Recibos de decisão assinados para controlo de acesso máquina a máquina</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsável para Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmo de assinatura digital de curva de Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Esquema de canonicalização JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparência de certificados</a> (construção de árvore de Merkle utilizada por recibos com divulgação seletiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Recibos de decisão verificáveis offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vetores de teste de conformidade entre implementações</a> para o formato de recibo utilizado nesta lição (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentação do PyNaCl</a> (Ed25519 em Python)

## Lição anterior

[Criar agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->