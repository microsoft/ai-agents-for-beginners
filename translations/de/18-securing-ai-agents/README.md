[Sehen Sie sich das Unterrichtsvideo an: KI-Agenten mit kryptografischen Belegen absichern](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Unterrichtsvideo und Vorschaubild werden nach dem Merge vom Microsoft-Content-Team hinzugefügt, entsprechend dem Muster von Lektion 14 / 15.)_

# KI-Agenten mit kryptografischen Belegen absichern

## Einführung

In dieser Lektion behandeln wir:

- Warum Prüfpfade für KI-Agenten für Compliance, Debugging und Vertrauen wichtig sind.
- Was ein kryptografischer Beleg ist und wie er sich von einer nicht signierten Protokollzeile unterscheidet.
- Wie Sie mit einfachem Python einen signierten Beleg für einen Tool-Aufruf eines Agenten erstellen.
- Wie Sie einen Beleg offline verifizieren und Manipulationen erkennen.
- Wie Sie Belege verketten, sodass das Entfernen oder Umordnen eines Belegs die Kette unterbricht.
- Was Belege nachweisen und was ausdrücklich nicht.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Fehlermodi erkennen, die den Bedarf an kryptografischer Herkunftsbestimmung für Agentenaktionen begründen.
- Einen Ed25519-signierten Beleg für eine kanonische JSON-Nutzlast erstellen.
- Einen Beleg unabhängig und ausschließlich mit dem öffentlichen Schlüssel des Signierers verifizieren.
- Manipulationen erkennen, indem Sie die Verifizierung eines geänderten Belegs erneut ausführen.
- Eine hashverkettete Folge von Belegen erstellen und erklären, warum die Kette wichtig ist.
- Die Grenze dessen erkennen, was Belege nachweisen (Zuordnung, Integrität, Reihenfolge) und was sie nicht nachweisen (Richtigkeit der Aktion, Angemessenheit der Richtlinie).

## Das Problem: der Prüfpfad Ihres Agenten

Stellen Sie sich vor, Sie haben einen KI-Agenten für Contoso Travel bereitgestellt. Der Agent liest Kundenanfragen, ruft eine Flugschnittstelle auf, um Optionen abzurufen, und bucht im Namen des Kunden Sitzplätze. Im letzten Quartal hat der Agent 50.000 Buchungen verarbeitet.

Heute kommt ein Prüfer. Er stellt eine einfache Frage: „Zeigen Sie mir, was Ihr Agent getan hat.“

Sie legen Ihre Protokolldateien vor. Der Prüfer sieht sie sich an und stellt die schwierigere Frage: „Woher weiß ich, dass diese Protokolle nicht bearbeitet wurden?“

Das ist das Prüfpfadproblem. Die meisten Bereitstellungen von Agenten stützen sich heute auf:

- **Anwendungsprotokolle**: die vom Agenten selbst geschrieben werden und von allen mit Zugriff auf das Dateisystem bearbeitet werden können.
- **Cloud-Protokollierungsdienste**: die auf Plattformebene manipulationssicher sind, aber nur, wenn der Prüfer dem Plattformbetreiber vertraut.
- **Datenbanktransaktionsprotokolle**: die sich für Datenbankänderungen eignen, nicht aber für beliebige Tool-Aufrufe.

Keines davon kann die Frage des Prüfers beantworten, ohne dass dieser jemandem vertrauen muss (Ihnen, Ihrem Cloud-Anbieter, Ihrem Datenbankanbieter). Für die interne Nutzung ist dieses Vertrauen oft akzeptabel. Bei regulierten Arbeitslasten (im Finanz- und Gesundheitswesen sowie bei allem, was unter das EU-KI-Gesetz fällt)ist es das nicht.

Kryptografische Belege grenzen dieses Problem ein, indem sie eine signierte Aussage unabhängig
verifizierbar machen. Der Prüfer benötigt weiterhin einen außerhalb des Systems liegenden Grund, dem Signaturschlüssel und
der Komponente zu vertrauen, die die Aussage erzeugt hat. Ein eingebetteter Schlüssel belegt die interne Konsistenz,
nicht die Identität des Ausstellers oder die Durchsetzungsinstanz.

## Was ist ein kryptografischer Beleg?

Ein Beleg ist ein JSON-Objekt, das festhält, was ein Agent getan hat, und mit einer digitalen Signatur signiert ist.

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

Ein minimaler Beleg sieht so aus:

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

Drei Eigenschaften leisten hier die entscheidende Arbeit:

1. **Die Signatur**. Der Beleg wird vom Gateway des Agenten mit einem privaten Ed25519-Schlüssel signiert. Jeder, der über den zugehörigen öffentlichen Schlüssel verfügt, kann die Signatur offline verifizieren. Eine vertrauende Partei muss diesen Schlüssel fest hinterlegen oder ihn aus einer vertrauenswürdigen, außerhalb des Belegs liegenden Registry beziehen. Wird ein signiertes Feld verändert, ist die Signatur ungültig.

2. **Kanonische Kodierung**. Vor der Signierung wird der Beleg mit dem JSON Canonicalization Scheme serialisiert (JCS, RFC 8785). Dadurch erzeugen zwei Implementierungen, die denselben logischen Beleg darstellen, byteidentische Ausgaben. Ohne Kanonisierung würden verschiedene JSON-Serializer für denselben Inhalt unterschiedliche Signaturen erzeugen.

3. **Hash-Verkettung**. Das `previous_receipt_hash` Feld verknüpft jeden Beleg mit dem vorherigen. Wird ein Beleg entfernt oder umgeordnet, wird die vorgelegte Folge ungültig. Um eine Kürzung oder eine vom Signierer kontrollierte Neufassung zu erkennen, ist außerdem ein festgelegter aktueller Kettenkopf, ein unabhängig bezeugter Prüfpunkt oder eine authentifizierte Verpflichtung für die abgeschlossene Menge erforderlich.

Zusammen bieten diese Eigenschaften drei Garantien:

- **Zuordnung zu einem Schlüssel**: Dieser Schlüssel hat diesen Inhalt signiert. Für die Zuordnung zu einer Organisation oder Person ist eine vertrauenswürdige Schlüsselbindung erforderlich.
- **Integrität**: Der Inhalt wurde seit der Signierung nicht verändert.
- **Reihenfolge innerhalb der verifizierten Folge**: Dieser Beleg ist mit jenem vorherigen Beleg verknüpft.

## Einen Beleg mit Python erstellen

Für die Erstellung eines Belegs benötigen Sie keine spezielle Bibliothek. Die kryptografischen Grundbausteine sind weit verbreitet, und die Logik umfasst nur ein paar Dutzend Python-Zeilen.

Die praktischen Übungen in `code_samples/18-signed-receipts.ipynb` führen Sie durch den gesamten Ablauf. Die quellcodeverwaltete `code_samples/18-signed-receipts.execution-receipt.json` hält den genauen Notebook-Hash, die Python-Umgebung, die Anzahl der Zellen und die Prüfungen der letzten fehlerfreien Ausführung fest, ohne die gespeicherten Ausgaben der Lektion zu ändern. Die Kurzfassung:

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

Das ist die gesamte Signatur-Pipeline. In den Übungen im Notebook wird jeder Schritt erläutert.

## Einen Beleg verifizieren und Manipulationen erkennen

Die Verifizierung ist der umgekehrte Vorgang:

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

Diese Funktion nimmt einen Beleg und den öffentlichen Schlüssel des Ausstellers entgegen und gibt zurück, `True` ob die Signatur gültig ist, und `False` andernfalls, auch wenn die Eingabe fehlerhaft ist. Kein Netzwerkaufruf und kein Verifizierungsdienst: Sobald Sie über den Schlüssel des Ausstellers verfügen, erfolgt die Verifizierung vollständig lokal und offline. Erforderlich ist weiterhin dieser Schlüssel, der aus einer anderen Quelle als dem Beleg selbst stammen muss.

Um die Erkennung von Manipulationen in Aktion zu sehen, führt das Notebook durch folgende Schritte:

1. Einen gültigen Beleg erstellen und bestätigen, dass er sich verifizieren lässt.
2. Ein Byte des Felds `tool_args_hash` ändern.
3. Die Verifizierung erneut ausführen und feststellen, dass sie fehlschlägt.
4. Erneut eine Manipulation vornehmen, diesmal aber mit einem vom Angreifer erzeugten Schlüssel neu signieren und diesen Schlüssel in den Beleg einbetten.

Schritt 4 verdient besondere Beachtung. Dieser Beleg ist in sich stimmig: Seine Signatur ist für seinen Inhalt und den darin enthaltenen Schlüssel echt, sodass er sich mit dem eingebetteten Schlüssel verifizieren lässt. Er schlägt nur fehl, wenn er mit dem echten Schlüssel des Ausstellers geprüft wird. Die Schritte 2 und 3 erkennen einen Angreifer, der nicht neu signiert hat; Schritt 4 erkennt denjenigen, der es getan hat.

Das ist der praktische Beweis dafür, dass Belege manipulationssicher sind: Jede Änderung an einem signierten Feld macht die Signatur ungültig, sofern Sie mit einem Schlüssel verifizieren, den der Angreifer nicht bereitgestellt hat. Das `signature` Objekt selbst gehört nicht zu den signierten Bytes. Deshalb muss der Schlüssel, mit dem Sie verifizieren, aus einer anderen Quelle als dem Beleg stammen.

## Belege für Agenten mit mehreren Schritten verketten

Ein einzelner signierter Beleg schützt eine Aktion. Eine Belegkette schützt eine Folge von Aktionen.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Jeder Beleg speichert den Hash des vorherigen Belegs. Um Beleg 2 unbemerkt zu entfernen, müsste ein Angreifer entweder:

- das Feld von Beleg 3 `previous_receipt_hash` ändern (— dadurch würde die Signatur von Beleg 3 ungültig), ODER
- eine neue Signatur für einen geänderten Beleg 3 fälschen (— dafür wäre der private Schlüssel des Agenten erforderlich).

Wenn der private Schlüssel in einem Hardware-Schlüsseltresor liegt und Verifizierer jeden Beleg mit dem unabhängig bezogenen öffentlichen Schlüssel des Ausstellers prüfen (einem veröffentlichten JWK Set oder einem fest hinterlegten Konfigurationswert), ist keiner der beiden Angriffe ohne Entdeckung möglich. Den Schlüssel in jedem Beleg zu veröffentlichen, reicht nicht aus: Ein Angreifer kann mit seinem eigenen Schlüssel neu signieren und stattdessen diesen einbetten; genau das ist ein Fixture `04_resigned_receipt.json`.

Das Notebook führt durch folgende Schritte:

1. Eine Kette aus drei Belegen erstellen.
2. Verifizieren, dass der `previous_receipt_hash` jedes Belegs dem tatsächlichen Hash des vorherigen Belegs entspricht.
3. Einen Beleg in der Mitte manipulieren und sehen, dass die Kette genau an dieser Stelle unterbrochen wird.

So erstellen Sie einen Prüfpfad, den ein externer Prüfer anhand seiner
eigenen fest hinterlegten Ausstellerschlüssel und Kettenprüfpunkte verifizieren kann, ohne Ihrem veränderlichen Protokollspeicher zu vertrauen.

## Was Belege nachweisen (und was nicht)

Dies ist der wichtigste Abschnitt dieser Lektion. Belege sind leistungsfähig, aber ihre Aussagekraft ist begrenzt.

**Belege weisen drei Dinge nach:**

1. **Zuordnung**: Ein bestimmter Schlüssel hat eine bestimmte Nutzlast signiert.
2. **Integrität**: Die Nutzlast wurde seit der Signierung nicht verändert.
3. **Reihenfolge innerhalb einer vorgelegten, verifizierten Folge**: Dieser Beleg ist mit jenem vorherigen Beleg verknüpft.

**Belege weisen NICHT nach:**

1. **Richtigkeit**: dass die Aktion des Agenten die richtige war. Ein Beleg kann genauso sauber für eine falsche Antwort signiert werden wie für eine richtige.
2. **Einhaltung von Richtlinien**: dass die in `policy_id` angegebene Richtlinie tatsächlich ausgewertet wurde oder dass sie diese Aktion erlaubt hätte, wenn sie geprüft worden wäre. Der Beleg hält fest, was behauptet wurde, nicht was durchgesetzt wurde.
3. **Identität über den Schlüssel hinaus**: Der Beleg sagt: „Dieser Schlüssel hat diesen Inhalt signiert.“ Er sagt nicht: „Diese Person hat dies autorisiert.“ Um einen Schlüssel einer Person oder Organisation zuzuordnen, ist eine separate Identitätsinfrastruktur erforderlich (etwa ein Verzeichnis, eine Registrierung öffentlicher Schlüssel usw.).
4. **Wahrheitsgemäße Eingaben**: Wenn der Agent eine manipulierte Eingabeaufforderung erhält und danach handelt, dokumentiert der Beleg die Aktion korrekt. Belege entstehen nach der Eingabevalidierung und ersetzen sie nicht.
5. **Ausführung oder Auswirkung in der realen Welt**: Ein nach dem Aufruf erstellter Beleg dokumentiert, was sein Aussteller als geschehen angibt. Um die Annahme nachzuweisen oder eine externe Auswirkung abzugleichen, sind Nachweise von der tatsächlichen Ausführungs- oder Anbietergrenze erforderlich.
6. **Vollständigkeit**: Ein fehlender Beleg kann bedeuten, dass eine Aktion blockiert, ausgelassen, verloren oder nicht instrumentiert wurde. Abwesenheit wird nur innerhalb einer authentifizierten, abgeschlossenen Menge zum Beweismittel.
7. **Vertrauenswürdiger Zeitstempel**: Ein signierter Zeitstempel beweist, dass der Signierer diesen Wert mitgeführt hat, nicht, dass der Wert korrekt war. Vertrauenswürdige Zeit erfordert eine separate Zeitinstanz oder einen bezeugten Prüfpunkt.

**Der im Beleg enthaltene Schlüssel ist nicht der Schlüssel, mit dem Sie verifizieren.** Das folgt aus Punkt 3 und ist die eine Stelle, an der die Unterscheidung Ihren Code und nicht nur Ihr Verständnis verändern muss. Das `public_key` im obigen Beispiel ist dafür da, dass das Beispiel in sich abgeschlossen ist. Ein Verifizierer darf ihm niemals vertrauen. Jeder kann einen Beleg nehmen, ihn ändern, mit einem selbst erzeugten Schlüssel signieren und diesen Schlüssel einbetten; das Ergebnis lässt sich problemlos anhand seiner selbst verifizieren. Genau das ist ein Fixture `04_resigned_receipt.json` in `sample_receipts/`; deshalb `verify_receipt` oben den Schlüssel als Argument entgegennimmt, statt ihn aus dem Beleg auszulesen. Beziehen Sie den Schlüssel des Ausstellers unabhängig, etwa aus dem JWK Set in der Produktions-Checkliste weiter unten oder aus einem anderen zuvor festgelegten Vertrauensanker, und verifizieren Sie damit. Eine Signatur, die mit einem Schlüssel geprüft wird, der im selben Umschlag mitgeliefert wurde, beweist lediglich, dass der Umschlag in sich stimmig ist.

Diese Abgrenzung ist aus zwei Gründen wichtig:

- Sie zeigt, wofür Belege nützlich sind: Agentenverhalten überprüfbar und manipulationssicher zu machen, auch über Organisationsgrenzen hinweg.
- Sie zeigt, welche zusätzlichen Ebenen Sie weiterhin benötigen: Eingabevalidierung (Lektion 6), Richtliniendurchsetzung (weiter unten kurz behandelt)und Identitätsinfrastruktur (außerhalb des Umfangs dieser Lektion).

Ein verbreiteter Fehler ist die Annahme, dass „wir Belege haben“ bedeutet, dass „wir einer Governance unterliegen“. Das ist nicht der Fall. Belege sind eine Grundlage. Governance ist das System, das Sie darauf aufbauen.

## Die Signatur eines Genehmigenden an die exakte Aktion binden

Punkt 3 oben verdient einen eigenen Abschnitt: Ein Aktionsbeleg sagt „Dieser Schlüssel hat diesen Inhalt signiert“, niemals „Ein Mensch hat dies autorisiert“. Bei Aktionen mit hohem Risiko (Rückerstattungen, Löschungen, Überweisungen)kann eine separate Signatur eines Genehmigenden die exakte Aktion binden. Den Schlüssel einer Person zuzuordnen und deren Anwesenheit zu prüfen, bleiben separate Aufgaben.

Das ergänzende Notebook `code_samples/human-authorization-receipts.ipynb` fügt eine zweite Belegart hinzu, `human.approval.v1`im selben Umschlagformat wie die Belege dieser Lektion (eine typisierte, mit Ed25519 über ihre kanonischen JCS-Bytes signierte Nutzlast, wobei das `signature` Objekt außerhalb der signierten Bytes liegt). Ein Genehmigungsschlüssel signiert die **vollständige kanonische Aktion und ihren Digest**; ein Agentenschlüssel signiert eine Behauptung, die denselben **Aktionsdigest** und ein `parent_approval_ref`enthält; der `receipt_hash` der Genehmigung folgt derselben Konvention wie `previous_receipt_hash` in der oben erstellten Kette. Ein `verify_chain` prüft beide Artefakte anhand von **separaten, fest hinterlegten Schlüsselregistern** (Genehmigungsschlüssel gegenüber Agentenschlüsseln), sodass der Codepfad gemeinsam genutzt wird, die Berechtigungen jedoch stets getrennt bleiben.

Die Eigenschaft, die dadurch erreicht wird, lautet genau formuliert: *Der fest hinterlegte Genehmigungsschlüssel hat diese exakte
Aktion signiert, und der Agentenschlüssel hat später eine Aussage signiert, die denselben Aktionsdigest enthält.*
Das sind nützliche Nachweise, aber für sich genommen kein Beweis dafür, dass die Aktion ausgeführt wurde. Um die
Ausführung zu kontrollieren, muss die exakte Genehmigung außerdem an der tatsächlichen Ausführungsgrenze reserviert und einmalig verbraucht werden; unbekannte Ergebnisse des Anbieters müssen unbekannt bleiben, statt
blind erneut versucht zu werden. Die Verweigerungs-Fixtures des Notebooks testen die Belegkettenebene:
Manipulationen, den Confused-Deputy-Angriff, gefälschte Schlüssel auf beiden Seiten und fehlerhafte Eingaben;

- Manipulationen, Confused-Deputy-Angriffe, gefälschte Schlüssel auf beiden Seiten und fehlerhafte Eingaben;
- **veraltete Berechtigung**: eine Signatur, die sich weiterhin verifizieren lässt, aber trotzdem abgewiesen wird, weil sich die Richtlinienversion geändert hat, der Genehmigungsschlüssel aus dem fest hinterlegten Register entfernt wurde oder die Genehmigung vor dem angegebenen Verifizierungszeitpunkt abgelaufen ist;
- **Digest-Ersetzung**: ein gültig signierter Aktionsbeleg, der auf eine *echte* Genehmigung verweist, die eine *andere* kanonische Aktion bindet.

Jeder Fehler führt zu einer Verweigerung mit einem eigenen Grund, sodass ein Prüfer anhand einer Verweigerung erkennen kann, ob die Berechtigung veraltet oder die behauptete Aktion geändert wurde. Die Verifizierung ist schreibgeschützt und wiederholbar: Sie verbraucht die Genehmigung nicht und ruft keinen Anbieter auf. Eine separate Ausführungskomponente benötigt dauerhaften, atomaren Wiederholungsschutz sowie explizite Ergebnisse für Erfolg, Fehlschlag und unbestimmten Ausgang. Der Beleg für die menschliche Genehmigung ist eine zu Lehrzwecken definierte Komposition dieser Lektion und kein Belegtyp, der von `draft-farley-acta-signed-receipts`.

## Produktionsreferenzen

Der Python-Code in dieser Lektion ist absichtlich minimal gehalten, damit du jede Zeile lesen und genau verstehen kannst, was passiert. Für den Produktiveinsatz hast du zwei Möglichkeiten:

1. **Direkt auf den kryptografischen Primitiven aufbauen.** Die 50 Zeilen, die du oben gesehen hast, reichen für viele Anwendungsfälle aus. PyNaCl (Ed25519) und das `jcs` Paket für (kanonisches JSON) sind gut gepflegte und geprüfte Bibliotheken.

2. **Eine Receipt-Bibliothek für den Produktiveinsatz verwenden.** Mehrere Open-Source-Projekte implementieren dasselbe Muster mit zusätzlichen Funktionen (Schlüsselrotation, Batch-Verifizierung, JWK-Set-Verteilung, Integration mit Policy-Engines):
   - Die Signaturpipeline verwendet die JCS- und Signaturbereichskonventionen eines unabhängigen IETF-Internet-Drafts ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), Revision 02). Der einfache, zu Lehrzwecken erstellte Beleg dieser Lektion unterscheidet sich vom `{payload, signature}` Envelope des Drafts und wird nicht als konforme Implementierung präsentiert. Der Draft veröffentlicht eine gemeinsame Conformance-Test-Suite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) für Implementierungen, die auf sein Wire-Format abzielen.
   - Das Microsoft Agent Governance Toolkit kombiniert Belege mit Cedar-basierten Policy-Entscheidungen; ein durchgängiges Beispiel findest du in Tutorial 33 dieses Repositorys.
   - Die `protect-mcp` (npm) und `@veritasacta/verify` (npm) Pakete bieten eine Node-basierte Implementierung zum Signieren von Belegen und zur Offline-Verifizierung. Sie sind dafür gedacht, beliebige MCP-Server mit einer manipulationssicheren Auditspur zu versehen, einschließlich eines Ablaufs zur Zurückstellung zwecks Gegenzeichnung, bei dem eine pausierte Aktion einen an den Aktionsdigest gebundenen Genehmigungsbeleg ausgibt (im Desktop-Ablauf durch WebAuthn abgesichert), nach demselben Muster für Genehmigungsbelege wie im obigen Notebook zur menschlichen Autorisierung.
   - Das **[nobulex](https://github.com/arian-gogani/nobulex)** Python-SDK (`pip install nobulex`) bietet dasselbe Signaturmuster mit Ed25519 + JCS in Python und Integrationen für LangChain und CrewAI, einschließlich veröffentlichter Testvektoren zur gegenseitigen Validierung und eines über [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Das EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** bietet eine ergänzende Durchsetzungsebene für exakt festgelegte Aktionen: offline überprüfbare Genehmigungsbelege, festgelegte WebAuthn- oder Quorum-Autorität, einmalige Verwendung an der Ausführungsgrenze und einen expliziten Pfad für unbestimmte Ergebnisse. Die Framework-Adapter behandeln einen Beleg als erforderlichen Nachweis, nicht als Beweis dafür, dass eine externe Wirkung eingetreten ist.

Die Entscheidung, ob man selbst etwas entwickelt oder eine Bibliothek verwendet, ähnelt der Entscheidung, ob man eine eigene JWT-Bibliothek schreibt oder eine getestete verwendet: Beides ist vertretbar; die Bibliothek spart Zeit und verringert den Prüfaufwand; der Ansatz von Grund auf zwingt dich, jedes Primitiv zu verstehen. Diese Lektion vermittelt den Ansatz von Grund auf, damit du für beide Möglichkeiten eine solide Grundlage hast.

## Wissensüberprüfung

Teste dein Verständnis, bevor du mit der Übungsaufgabe weitermachst.

**1. Ein Beleg wird mit dem privaten Ed25519-Schlüssel des Agenten signiert. Der Auditor verfügt nur über den öffentlichen Schlüssel. Kann der Auditor den Beleg offline verifizieren?**

<details>
<summary>Antwort</summary>

Ja, für die kryptografische Verifizierung werden nur der öffentliche Schlüssel und die signierten Bytes benötigt. Der
Auditor muss den akzeptierten öffentlichen Schlüssel weiterhin unabhängig vom Beleg beziehen und festlegen.
Sobald diese Vertrauenskonfiguration eingerichtet ist, ist kein Netzwerkaufruf erforderlich.
</details>

**2. Ein Angreifer ändert das `policy_id` Feld eines Belegs, um zu behaupten, dass dafür eine freizügigere Policy galt. Die Signatur wurde über dem ursprünglichen Payload gebildet. Was passiert bei der Verifizierung?**

<details>
<summary>Antwort</summary>

Die Verifizierung schlägt fehl. Die Signatur wurde über den kanonischen Bytes des ursprünglichen Payloads berechnet. Jede Änderung an einem Payload-Feld verändert diese Bytes und macht dadurch die Signatur ungültig. Der Angreifer bräuchte den privaten Schlüssel, um eine neue gültige Signatur zu erzeugen, über den er nicht verfügt.
</details>

**3. Warum enthält der Beleg einen `tool_args_hash` und einen `result_hash` statt der rohen Argumente und des Ergebnisses?**

<details>
<summary>Antwort</summary>

Dafür gibt es zwei Gründe. Erstens muss der Beleg möglicherweise in Umgebungen archiviert oder übertragen werden, in denen das Offenlegen der Rohdaten (personenbezogene Daten (PII), Geschäftsdaten) problematisch ist. Durch das Hashing bleibt der Beleg klein und der Inhalt vertraulich; der Auditor prüft, ob der Hash mit einer separat gespeicherten Kopie des tatsächlichen Inhalts übereinstimmt. Zweitens haben Hashes eine feste Größe. Ein Beleg mit Hashes hat daher unabhängig von der Größe der Ein- und Ausgaben eine begrenzte Größe.
</details>

**4. Das `previous_receipt_hash` Feld verknüpft jeden Beleg mit seinem Vorgänger. Wenn ein Angreifer unbemerkt einen Beleg aus der Mitte einer Kette löscht, was wird dadurch ungültig?**

<details>
<summary>Antwort</summary>

Jeder Beleg, der auf den gelöschten folgt. Ihre `previous_receipt_hash` Felder stimmen dann nicht mehr mit der tatsächlichen Kette überein (weil der referenzierte Beleg nicht mehr existiert oder die Kette nun auf einen anderen Vorgänger verweist). Um die Löschung zu verbergen, müsste der Angreifer jeden nachfolgenden Beleg erneut signieren, wofür der private Schlüssel des Ausstellers erforderlich ist. Eine Neusignatur mit einem anderen Schlüssel schlägt fehl, wenn sie mit dem Schlüssel des Ausstellers geprüft wird.
</details>

**5. Ein Beleg wird erfolgreich verifiziert. Beweist das, dass die Aktion des Agenten korrekt, fundiert oder richtlinienkonform war?**

<details>
<summary>Antwort</summary>

Nein. Unter einem festgelegten Schlüssel und Kettenkontext beweist ein gültiger Beleg die Zuordnung zur Signatur,
die Integrität des Inhalts und die Verknüpfung mit dem vorgelegten Vorgänger. Er beweist NICHT, dass die
Aktion korrekt war oder ausgeführt wurde, dass die Policy ausgewertet wurde, dass der Zeitstempel
vertrauenswürdig ist oder dass der Datensatz vollständig ist. Dies ist die wichtigste Einschränkung dieser Lektion.
</details>

## Übungsaufgabe

Öffne `code_samples/18-signed-receipts.ipynb` und bearbeite alle vier Abschnitte:

1. **Abschnitt 1**: Signiere deinen ersten Beleg und verifiziere ihn.
2. **Abschnitt 2**: Manipuliere den Beleg und beobachte, dass die Verifizierung fehlschlägt.
3. **Abschnitt 3**: Erstelle eine Kette aus drei Belegen und überprüfe ihre Integrität.
4. **Abschnitt 4**: Wende das Muster auf einen mit dem Microsoft Agent Framework erstellten Agenten an: Umhülle einen Tool-Aufruf mit der Belegsignierung und verifiziere den Beleg anschließend unabhängig.

**Zusatzaufgabe 1:** Erweitere das Belegschema um ein zusätzliches Feld deiner Wahl (zum Beispiel eine Anforderungs-ID für die Ablaufverfolgung), aktualisiere die kanonische Signaturlogik so, dass sie das Feld einschließt, und bestätige, dass sich der Beleg weiterhin durch Verifizierung unverändert zurückwandeln lässt. Ändere anschließend das Feld nach der Signierung und bestätige, dass die Verifizierung fehlschlägt. So musst du verstehen, wie jedes Byte der kanonischen Kodierung zur Signatur beiträgt.

**Zusatzaufgabe 2:** Bilde den SHA-256-Hash aus zwei deiner Belege (und verkette ihre kanonischen Bytes in einer deterministischen Reihenfolge) und füge den resultierenden Digest vor der Signierung als neues Feld in einen dritten Beleg ein. Überprüfe, dass alle drei Belege weiterhin die Verifizierung bestehen. Damit hast du einen einstufigen Inklusionsnachweis erstellt: Jeder, der den dritten Beleg besitzt, kann nachweisen, dass die ersten beiden zum Zeitpunkt seiner Signierung existierten, ohne ihren Inhalt offenlegen zu müssen. Dieses Muster verwenden Receipts mit selektiver Offenlegung in großem Maßstab (Merkle-Commitments, RFC 6962).

## Fazit

Kryptografische Belege bieten KI-Agenten eine Auditspur, die:

- **unter festgelegtem Vertrauen unabhängig verifizierbar ist**: Eine Partei mit akzeptierten öffentlichen Schlüsseln und signierten Bytes kann die Verifizierung ohne Abhängigkeit von einem Dienst durchführen.
- **Manipulationen erkennbar macht**: Jede Änderung macht die Signatur ungültig.
- **portabel ist**: Ein Beleg ist eine kleine JSON-Datei; er kann überall archiviert, übertragen und verifiziert werden.
- **an Standards ausgerichtet ist**: und auf Ed25519 (RFC 8032), JCS (RFC 8785)und SHA-256 basiert – allesamt weit verbreitete Primitive.

Sie sind kein Ersatz für Eingabevalidierung, Policy-Durchsetzung, Zulassung durch den Executor,
Nachweise über Ergebnisse, Vollständigkeitskontrollen oder Identitätsinfrastruktur. Sie bilden eine Grundlage
für diese Ebenen. In regulierten oder organisationsübergreifenden Abläufen ermöglichen Belege, bestimmte
Aussagen des Ausstellers unabhängig anhand der eigenen Vertrauenskonfiguration des Auditors zu überprüfen.

Die wichtigste Erkenntnis: Belege beweisen, dass ein bestimmter Schlüssel bestimmte
Inhalte signiert hat. Ein mitgeführter Zeitstempel ist eine Aussage des Signierenden, sofern er nicht separat mit einem Zeitnachweis versehen wurde. Ein
Beleg beweist weder, dass sein Inhalt wahr war, noch dass eine Aktion ausgeführt wurde oder dass der
Datensatz vollständig ist. Achte genau auf diese Unterscheidungen.

## Checkliste für den Produktiveinsatz

Wenn du bereit bist, diese Lektion hinter dir zu lassen und Agenten mit signierten Belegen in einer realen Umgebung bereitzustellen:

- [ ] **Verlagere den Signaturschlüssel vom Entwickler-Laptop.** Verwende Azure Key Vault, AWS KMS oder ein Hardware-Sicherheitsmodul. Der private Schlüssel, mit dem deine Belege signiert werden, darf niemals in der Quellcodeverwaltung oder unverschlüsselt auf Anwendungsrechnern liegen.
- [ ] **Vertrauen in Verifizierungsschlüssel einrichten.** Veröffentliche Schlüssel über ein JWK-Set oder eine Registry und lasse vertrauende Parteien anschließend die akzeptierte Ausstelleridentität, den Schlüsselsatz und die Rotationsrichtlinie unabhängig von einzelnen Belegen festlegen. Ein eingebetteter Schlüssel allein ist kein Vertrauensanker.
- [ ] **Die Kette extern verankern.** Schreibe den Hash des aktuellen Kettenkopfs regelmäßig in ein Transparenzprotokoll (Sigstore Rekor, eine RFC-3161-Zeitstempelstelle oder ein zweites internes System) damit eine externe Partei bestätigen kann: „Diese Kette existierte zu diesem Zeitpunkt.“
- [ ] **Belege unveränderlich speichern.** In einem Speicher mit ausschließlich anhängbaren Daten (Azure Storage mit Unveränderlichkeitsrichtlinien, AWS S3 Object Lock) wird verhindert, dass ein Insider den Verlauf auf Speicherebene umschreibt.
- [ ] **Aufbewahrungsdauer festlegen.** Viele Compliance-Regelungen verlangen eine mehrjährige Aufbewahrung. Plane das Wachstum der Belege ein (jeder Beleg ist ~500 Bytes groß; ein Agent mit 10.000 Aufrufen pro Tag erzeugt ~1,8 GB pro Jahr).
- [ ] **Dokumentieren, was Belege nicht abdecken.** Belege weisen Zuordnung, Integrität und Reihenfolge nach. Dein Runbook sollte ausdrücklich aufführen, welche zusätzlichen Kontrollen (Eingabevalidierung, Policy-Durchsetzung, Ratenbegrenzung, Identitätsinfrastruktur) in deiner Governance zusätzlich zu den Belegen vorhanden sind.

### Noch Fragen zur Absicherung von KI-Agenten?

Tritt dem [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Über diese Lektion hinaus

Diese Lektion behandelt die Signierung einzelner Belege und hashverkettete Sequenzen. Dieselben Primitive lassen sich zu einigen fortgeschritteneren Mustern kombinieren, denen du begegnen kannst, wenn deine Governance weiterentwickelt wird:

- **Selektive Offenlegung.** Wenn die Felder eines Belegs unabhängig voneinander committed werden (nach Art eines Merkle-Baums gemäß RFC 6962), kannst du bestimmten Auditoren ausgewählte Felder offenlegen und nachweisen, dass die übrigen unverändert sind, ohne sie preiszugeben. Das ist nützlich, wenn derselbe Beleg sowohl eine umfassende Prüfung erfüllen muss (die Vollständigkeit verlangt) als auch Datenschutzbestimmungen wie die DSGVO (die verlangen, dass der Auditor so wenig wie nötig sieht).
- **Widerruf von Belegen.** Wenn ein Signaturschlüssel kompromittiert wird, brauchst du eine Möglichkeit, alle mit diesem Schlüssel signierten Belege ab einem bestimmten Zeitpunkt als nicht vertrauenswürdig zu kennzeichnen. Übliche Muster: kurzlebige Signaturschlüssel in Verbindung mit einer veröffentlichten Widerrufsliste oder ein Transparenzprotokoll mit Widerrufseinträgen.
- **Zweiseitige / Belege mit geteilten Signaturen.** Bei manchen Implementierungen wird der signierte Payload in eine Phase vor der Ausführung (`authorization_*`) und eine Phase nach der Ausführung (`result_*`) aufgeteilt, die jeweils unabhängig signiert werden. Das ist nützlich, wenn die Autorisierungsentscheidung und das beobachtete Ergebnis von verschiedenen Akteuren oder zu unterschiedlichen Zeitpunkten erzeugt werden. Dieses Muster lässt sich zusätzlich zum in dieser Lektion vermittelten Belegformat einsetzen.
- **Zusammensetzung von Payloads.** Ein Beleg versiegelt beliebige Bytes, die du hineinlegst `result_hash`. Payloads in der Praxis sind oft umfangreicher als das Ergebnis eines einzelnen Tool-Aufrufs: Schlussfolgerungen vor der Entscheidung (Modellvorhersage, erwogene Optionen, Nachweise und deren Vollständigkeit, Risikoprofil, Verantwortlichkeitskette, Ergebnis des Entscheidungstors) können alle im Payload enthalten sein und mit einem einzigen Beleg versiegelt werden. So bleibt das Belegformat minimal, während sich Payload-Schemas je nach Anwendungsbereich weiterentwickeln können.
- **Konformität zwischen Implementierungen.** Mehrere unabhängige Implementierungen desselben Belegformats (Python, TypeScript, Rust, Go) verifizieren sich gegenseitig anhand gemeinsamer Testvektoren. Wenn du eine eigene Implementierung erstellst, bestätigt die Validierung anhand veröffentlichter Vektoren die Wire-Kompatibilität.
- **Migration nach der Quantenära.** Ed25519 ist heute weit verbreitet, aber nicht quantenresistent. Eine `alg` Kennzeichnung allein ist keine Migration: Ein Profil muss die ML-DSA-Schlüsselkodierung, die kanonischen signierten Bytes, die Verifizierung, die Richtlinien für vertrauende Parteien, den Schutz vor Downgrade-Angriffen und die Semantik des Übergangs festlegen. Plane und teste einen Übergang mit Doppelsignaturen anhand gemeinsamer Vektoren, bevor du Kompatibilität zusicherst.

## Weitere Ressourcen

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF-Internet-Draft: Signierte Entscheidungsbelege für die maschinelle Zugriffskontrolle</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwortungsvolle KI für Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digitale Signaturalgorithmus auf Edwards-Kurven (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Kanonisierungsschema für JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Merkle-Baum-Konstruktion für Belege mit selektiver Offenlegung)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline überprüfbare Entscheidungsbelege</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Conformance-Testvektoren für Implementierungen</a> für das in dieser Lektion verwendete Belegformat (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-Dokumentation</a> (Ed25519 in Python)

## Vorherige Lektion

[Lokale KI-Agenten erstellen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->