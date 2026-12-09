[Das Lehrvideo ansehen: KI-Agenten mit kryptografischen Belegen absichern](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Lehrvideo und Vorschaubild werden nach dem Merge vom Microsoft-Content-Team hinzugefügt, entsprechend dem Muster von Lektion 14 / 15.)_

# KI-Agenten mit kryptografischen Belegen absichern

## Einführung

Diese Lektion behandelt:

- Warum Prüfpfade für KI-Agenten für Compliance, Fehlerbehebung und Vertrauen wichtig sind.
- Was ein kryptografischer Beleg ist und wie er sich von einem unsignierten Protokolleintrag unterscheidet.
- Wie man mit reinem Python einen signierten Beleg für den Tool-Aufruf eines Agenten erstellt.
- Wie man einen Beleg offline verifiziert und Manipulationen erkennt.
- Wie man Belege verkettet, sodass das Entfernen oder Umordnen eines Belegs die Kette unterbricht.
- Was Belege beweisen und was sie ausdrücklich nicht beweisen.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Fehlerszenarien erkennen, die eine kryptografische Herkunftsnachweisführung für Agentenaktionen erforderlich machen.
- Einen mit Ed25519 signierten Beleg für eine kanonische JSON-Nutzlast erstellen.
- Einen Beleg unabhängig verifizieren, indem Sie nur den öffentlichen Schlüssel des Unterzeichners verwenden.
- Manipulationen erkennen, indem Sie einen veränderten Beleg erneut verifizieren.
- Eine per Hash verkettete Folge von Belegen erstellen und erklären, warum die Kette wichtig ist.
- Die Grenze zwischen dem erkennen, was Belege beweisen (Zuordnung, Integrität, Reihenfolge) und dem, was sie nicht beweisen (Korrektheit der Aktion, Angemessenheit der Richtlinie).

## Das Problem: Der Prüfpfad Ihres Agenten

Stellen Sie sich vor, Sie haben einen KI-Agenten für Contoso Travel bereitgestellt. Der Agent liest Kundenanfragen, ruft eine Flugsuche-API auf, um Optionen zu ermitteln, und bucht im Namen der Kunden Plätze. Im letzten Quartal hat der Agent 50.000 Buchungen bearbeitet.

Heute erscheint ein Prüfer. Er stellt eine einfache Frage: „Zeigen Sie mir, was Ihr Agent getan hat.“

Sie übergeben ihm Ihre Protokolldateien. Der Prüfer sieht sie sich an und stellt die schwierigere Frage: „Woher weiß ich, dass diese Protokolle nicht bearbeitet wurden?“

Das ist das Prüfpfadproblem. Die meisten heutigen Agentenbereitstellungen stützen sich auf:

- **Anwendungsprotokolle**: vom Agenten selbst geschrieben und von jedem mit Dateisystemzugriff bearbeitbar.
- **Cloud-Protokollierungsdienste**: auf Plattformebene manipulationsnachweisbar, aber nur, wenn der Prüfer dem Plattformbetreiber vertraut.
- **Datenbanktransaktionsprotokolle**: gut für Datenbankänderungen geeignet, aber nicht für beliebige Tool-Aufrufe.

Keiner dieser Ansätze kann die Frage des Prüfers beantworten, ohne dass dieser jemandem vertrauen muss (Ihnen, Ihrem Cloud-Anbieter oder Ihrem Datenbankanbieter). Für die interne Nutzung ist dieses Vertrauen oft akzeptabel. Für regulierte Arbeitslasten (Finanzwesen, Gesundheitswesen und alles, was dem EU AI Act unterliegt), ist es das nicht.

Kryptografische Belege grenzen dieses Problem ein, indem sie eine signierte Aussage unabhängig
verifizierbar machen. Der Prüfer benötigt weiterhin einen Grund außerhalb des Belegs, dem Signaturschlüssel und
der Komponente zu vertrauen, die die Aussage erzeugt hat. Ein eingebetteter Schlüssel beweist interne Konsistenz,
nicht die Identität des Ausstellers oder den Ort der Durchsetzung.

## Was ist ein kryptografischer Beleg?

Ein Beleg ist ein JSON-Objekt, das festhält, was ein Agent getan hat, und mit einer digitalen Signatur versehen ist.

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

Drei Eigenschaften sind dabei entscheidend:

1. **Die Signatur**. Der Beleg wird vom Gateway des Agenten mit einem privaten Ed25519-Schlüssel signiert. Jeder, der den zugehörigen öffentlichen Schlüssel besitzt, kann die Signatur offline verifizieren. Eine sich darauf verlassende Partei muss diesen Schlüssel fest hinterlegen oder ihn aus einer vertrauenswürdigen Registrierung außerhalb des Belegs beziehen. Eine Manipulation eines beliebigen signierten Feldes macht die Signatur ungültig.

2. **Kanonische Kodierung**. Vor dem Signieren wird der Beleg mithilfe des JSON Canonicalization Scheme serialisiert (JCS, RFC 8785). Dadurch wird sichergestellt, dass zwei Implementierungen, die denselben logischen Beleg erzeugen, byteidentische Ausgaben liefern. Ohne Kanonisierung würden verschiedene JSON-Serialisierer für denselben Inhalt unterschiedliche Signaturen erzeugen.

3. **Hash-Verkettung**. Das Feld `previous_receipt_hash` verknüpft jeden Beleg mit seinem Vorgänger. Das Entfernen oder Umordnen eines Belegs unterbricht die vorgelegte Folge. Um eine Verkürzung oder eine vom Unterzeichner kontrollierte Neufassung zu erkennen, ist zusätzlich ein fest hinterlegter aktueller Kettenkopf, ein unabhängig bezeugter Prüfpunkt oder eine authentifizierte Festlegung einer abgeschlossenen Grundgesamtheit erforderlich.

Zusammen bieten diese Eigenschaften drei Garantien:

- **Zuordnung zu einem Schlüssel**: Dieser Schlüssel hat diesen Inhalt signiert. Für die Zuordnung zu einer Organisation oder Person ist eine vertrauenswürdige Schlüsselbindung erforderlich.
- **Integrität**: Der Inhalt hat sich seit der Signierung nicht verändert.
- **Reihenfolge innerhalb der verifizierten Folge**: Dieser Beleg verweist auf jenen Vorgänger.

## Einen Beleg in Python erstellen

Sie benötigen keine spezielle Bibliothek, um einen Beleg zu erstellen. Die kryptografischen Grundfunktionen sind weithin verfügbar, und die Logik umfasst nur einige Dutzend Zeilen Python.

Die praktischen Übungen in `code_samples/18-signed-receipts.ipynb` führen durch den gesamten Ablauf. Die in der Versionsverwaltung geführte Datei `code_samples/18-signed-receipts.execution-receipt.json` hält den exakten Notebook-Hash, die Python-Umgebung, die Anzahl der Zellen und die Prüfungen der letzten sauberen Ausführung fest, ohne die gespeicherten Ausgaben der Lektion zu verändern. Die Kurzfassung:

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

Das ist der gesamte Signierablauf. Die Übungen im Notebook führen durch jeden Schritt.

## Einen Beleg verifizieren und Manipulationen erkennen

Die Verifizierung ist die umgekehrte Operation:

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

Diese Funktion nimmt einen Beleg und den öffentlichen Schlüssel des Ausstellers entgegen und gibt `True` zurück, wenn die Signatur gültig ist, und `False` andernfalls, auch bei fehlerhafter Eingabe. Kein Netzwerkaufruf und kein Verifizierungsdienst: Sobald Sie den Schlüssel des Ausstellers besitzen, erfolgt die Verifizierung vollständig lokal und offline. Erforderlich bleibt allerdings dieser Schlüssel, den Sie aus einer anderen Quelle als dem Beleg selbst beziehen müssen.

Um die Manipulationserkennung in Aktion zu sehen, führt das Notebook durch folgende Schritte:

1. Einen gültigen Beleg erstellen und bestätigen, dass die Verifizierung erfolgreich ist.
2. Ein Byte des Feldes `tool_args_hash` verändern.
3. Die Verifizierung erneut ausführen und feststellen, dass sie fehlschlägt.
4. Erneut manipulieren, diesmal aber mit einem vom Angreifer erzeugten Schlüssel neu signieren und diesen Schlüssel in den Beleg einbetten.

Schritt 4 verdient besondere Aufmerksamkeit. Dieser Beleg ist intern konsistent: Seine Signatur ist für seinen Inhalt und den enthaltenen Schlüssel gültig, sodass die Verifizierung mit dem darin enthaltenen Schlüssel erfolgreich ist. Sie schlägt erst bei der Prüfung mit dem echten Schlüssel des Ausstellers fehl. Die Schritte 2 und 3 erkennen einen Angreifer, der nicht neu signiert hat; Schritt 4 erkennt denjenigen, der es getan hat.

Dies zeigt praktisch, dass Belege Manipulationen erkennbar machen: Jede Änderung an einem signierten Feld macht die Signatur ungültig, sofern Sie mit einem Schlüssel verifizieren, den der Angreifer nicht bereitgestellt hat. Das Objekt `signature` selbst liegt außerhalb der signierten Bytes. Deshalb muss der Schlüssel für die Verifizierung aus einer anderen Quelle als dem Beleg stammen.

## Belege für mehrstufige Agenten verketten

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

Jeder Beleg enthält den Hash des vorangehenden Belegs. Um Beleg 2 unbemerkt zu entfernen, müsste ein Angreifer entweder:

- Das Feld `previous_receipt_hash` von Beleg 3 verändern (macht die Signatur von Beleg 3 ungültig), ODER
- Eine neue Signatur für einen veränderten Beleg 3 fälschen (erfordert den privaten Schlüssel des Agenten).

Wenn der private Schlüssel in einem Hardware-Schlüsseltresor liegt und Prüfer jeden Beleg mit dem unabhängig bezogenen öffentlichen Schlüssel des Ausstellers prüfen (einem veröffentlichten JWK Set oder einem fest hinterlegten Konfigurationswert), ist keiner der beiden Angriffe unbemerkt möglich. Es reicht nicht aus, den Schlüssel in jedem Beleg zu veröffentlichen: Ein Angreifer kann mit seinem eigenen Schlüssel neu signieren und stattdessen diesen einbetten; genau das zeigt das Testbeispiel `04_resigned_receipt.json`.

Das Notebook führt durch folgende Schritte:

1. Eine Kette aus drei Belegen erstellen.
2. Verifizieren, dass das Feld `previous_receipt_hash` jedes Belegs mit dem tatsächlichen Hash des vorherigen Belegs übereinstimmt.
3. Einen Beleg in der Mitte manipulieren und beobachten, wie die Kette genau an dieser Stelle bricht.

So erstellen Sie einen Prüfpfad, den ein externer Prüfer mit seinen
eigenen fest hinterlegten Ausstellerschlüsseln und Kettenprüfpunkten verifizieren kann, ohne Ihrem veränderbaren Protokollspeicher zu vertrauen.

## Was Belege beweisen (und was nicht)

Dies ist der wichtigste Abschnitt dieser Lektion. Belege sind leistungsfähig, aber ihre Aussagekraft ist begrenzt.

**Belege beweisen drei Dinge:**

1. **Zuordnung**: Ein bestimmter Schlüssel hat eine bestimmte Nutzlast signiert.
2. **Integrität**: Die Nutzlast hat sich seit der Signierung nicht verändert.
3. **Reihenfolge innerhalb einer vorgelegten, verifizierten Folge**: Dieser Beleg verweist auf jenen Vorgänger.

**Belege beweisen NICHT:**

1. **Korrektheit**: Dass die Aktion des Agenten die richtige war. Ein Beleg kann für eine falsche Antwort ebenso einwandfrei signiert werden wie für eine richtige.
2. **Einhaltung von Richtlinien**: Dass die in `policy_id` referenzierte Richtlinie tatsächlich ausgewertet wurde oder dass sie diese Aktion bei einer Prüfung erlaubt hätte. Der Beleg hält fest, was behauptet wurde, nicht was durchgesetzt wurde.
3. **Identität über den Schlüssel hinaus**: Der Beleg besagt: „Dieser Schlüssel hat diesen Inhalt signiert.“ Er besagt nicht: „Dieser Mensch hat dies genehmigt.“ Die Verbindung eines Schlüssels mit einer Person oder Organisation erfordert eine separate Identitätsinfrastruktur (ein Verzeichnis, eine Registrierung öffentlicher Schlüssel usw.).
4. **Wahrheitsgehalt der Eingaben**: Wenn der Agent einen manipulierten Prompt erhält und darauf reagiert, hält der Beleg die Aktion wahrheitsgetreu fest. Belege setzen nach der Eingabevalidierung an und sind kein Ersatz dafür.
5. **Ausführung oder Wirkung in der realen Welt**: Ein nach dem Aufruf ausgestellter Beleg hält fest, was laut seinem Aussteller geschehen ist. Der Nachweis einer Zulassung oder der Abgleich einer externen Wirkung erfordert Belege von der tatsächlichen Ausführungs- oder Anbietergrenze.
6. **Vollständigkeit**: Ein fehlender Beleg kann bedeuten, dass etwas blockiert, ausgelassen, verloren oder nicht instrumentiert wurde. Ein Fehlen wird nur innerhalb einer authentifizierten abgeschlossenen Grundgesamtheit zum Nachweis.
7. **Vertrauenswürdige Zeit**: Ein signierter Zeitstempel beweist, dass der Unterzeichner diesen Wert verwendet hat, nicht, dass der Wert korrekt war. Vertrauenswürdige Zeit erfordert eine separate Zeitinstanz oder einen bezeugten Prüfpunkt.

**Der Schlüssel im Beleg ist nicht der Schlüssel für die Verifizierung.** Dies folgt aus Punkt 3 und ist die Stelle, an der die Unterscheidung nicht nur Ihr Verständnis, sondern auch Ihren Code verändern muss. Der Schlüssel `public_key` im obigen Beispiel sorgt dafür, dass das Beispiel in sich abgeschlossen ist. Ein Prüfer darf ihm niemals vertrauen. Jeder kann einen Beleg nehmen, ihn verändern, mit einem selbst erzeugten Schlüssel signieren und diesen Schlüssel einbetten; das Ergebnis lässt sich mit sich selbst einwandfrei verifizieren. Das zeigt das Testbeispiel `04_resigned_receipt.json` in `sample_receipts/`, und deshalb nimmt `verify_receipt` oben den Schlüssel als Argument entgegen, statt ihn aus dem Beleg zu lesen. Beziehen Sie den Schlüssel des Ausstellers unabhängig, aus dem JWK Set in der nachstehenden Produktionscheckliste oder einem anderen zuvor fest hinterlegten Vertrauensanker, und verifizieren Sie damit. Eine mit einem Schlüssel aus demselben Umschlag geprüfte Signatur beweist nur, dass der Umschlag in sich konsistent ist.

Diese Grenze ist aus zwei Gründen wichtig:

- Sie zeigt, wofür Belege nützlich sind: um das Verhalten von Agenten auch über Organisationsgrenzen hinweg prüfbar und Manipulationen erkennbar zu machen.
- Sie zeigt, welche zusätzlichen Ebenen Sie weiterhin benötigen: Eingabevalidierung (Lektion 6), Richtliniendurchsetzung (weiter unten kurz behandelt)und Identitätsinfrastruktur (nicht Gegenstand dieser Lektion).

Ein häufiger Fehler ist die Annahme, dass „wir haben Belege“ gleichbedeutend mit „wir haben Governance“ ist. Das ist es nicht. Belege sind eine Grundlage. Governance ist das System, das Sie darauf aufbauen.

## Die Signatur einer genehmigenden Person an die genaue Aktion binden

Punkt 3 oben verdient einen eigenen Abschnitt: Ein Aktionsbeleg besagt „Dieser Schlüssel hat diesen Inhalt signiert“, niemals „Ein Mensch hat dies genehmigt“. Bei risikoreichen Aktionen (Erstattungen, Löschungen, Überweisungen)kann eine separate Signatur einer genehmigenden Person die genaue Aktion binden. Die Verbindung dieses Schlüssels mit einem Menschen und die Prüfung der menschlichen Anwesenheit bleiben separate Aufgaben.

Das anschließende Notebook `code_samples/human-authorization-receipts.ipynb` fügt eine zweite Belegart hinzu, `human.approval.v1`, mit derselben Umschlagstruktur wie die Belege dieser Lektion (eine typisierte Nutzlast, deren kanonische JCS-Bytes mit Ed25519 signiert werden, wobei das Objekt `signature` außerhalb der signierten Bytes liegt). Ein Genehmigungsschlüssel signiert die **vollständige kanonische Aktion und ihren Digest**; ein Agentenschlüssel signiert eine Aussage mit demselben **Aktions-Digest** und einem `parent_approval_ref`, dem `receipt_hash` der Genehmigung, nach derselben Konvention wie `previous_receipt_hash` in der oben erstellten Kette. Ein einzelnes `verify_chain` prüft beide Artefakte anhand **separater fest hinterlegter Schlüsselregistrierungen** (Genehmigungsschlüssel gegenüber Agentenschlüsseln), sodass der Codepfad gemeinsam ist, die zuständigen Instanzen aber stets getrennt bleiben.

Die dadurch erreichte Eigenschaft, sorgfältig formuliert: *Der fest hinterlegte Genehmigungsschlüssel hat genau diese
Aktion signiert, und der Agentenschlüssel hat später eine Aussage mit demselben Aktions-Digest signiert.*
Das ist ein nützlicher Nachweis, aber für sich genommen kein Beweis dafür, dass die Aktion ausgeführt wurde. Um
die Ausführung zu kontrollieren, muss die genaue Genehmigung außerdem an der tatsächlichen
Ausführungsgrenze reserviert und einmalig verbraucht werden; unbekannte Anbieterergebnisse müssen unbekannt bleiben, statt
blind erneut versucht zu werden. Die Ablehnungstestfälle des Notebooks prüfen die Belegkettenebene:

- Manipulation, Confused-Deputy-Angriffe, gefälschte Schlüssel auf beiden Seiten und fehlerhafte Eingaben;
- **Veraltete Autorisierung**: Eine weiterhin gültige Signatur wird dennoch abgelehnt, weil sich die Richtlinienversion geändert hat, der Genehmigungsschlüssel aus der fest hinterlegten Registrierung entfernt wurde oder die Genehmigung vor dem angegebenen Verifizierungszeitpunkt abgelaufen ist;
- **Digest-Austausch**: Ein gültig signierter Aktionsbeleg verweist auf eine *echte* Genehmigung, die eine *andere* kanonische Aktion bindet.

Jeder Fehler führt zu einer Ablehnung mit einem eigenen Grund, sodass ein Prüfer erkennen kann, ob die Autorisierung veraltet ist oder sich die behauptete Aktion geändert hat. Die Verifizierung ist schreibgeschützt und wiederholbar: Sie verbraucht die Genehmigung nicht und ruft keinen Anbieter auf. Eine separate Ausführungskomponente benötigt einen dauerhaften, atomaren Schutz vor erneuter Verwendung sowie explizite Ergebnisse für Erfolg, Misserfolg und unbestimmte Ausgänge. Der Beleg für menschliche Genehmigung ist eine für diese Lektion definierte Lehrkonstruktion und kein Belegtyp, der definiert wird durch `draft-farley-acta-signed-receipts`.

## Referenzen für den Produktionseinsatz

Der Python-Code in dieser Lektion ist bewusst minimal gehalten, damit Sie jede Zeile lesen und genau verstehen können, was passiert. Für den Produktiveinsatz haben Sie zwei Möglichkeiten:

1. **Direkt auf den kryptografischen Primitiven aufbauen.** Die 50 Zeilen, die Sie oben gesehen haben, reichen für viele Anwendungsfälle aus. PyNaCl (Ed25519) und das Paket `jcs` (kanonisches JSON) sind gut gepflegte und geprüfte Bibliotheken.

2. **Eine Receipt-Bibliothek für den Produktiveinsatz verwenden.** Mehrere Open-Source-Projekte implementieren dasselbe Muster mit zusätzlichen Funktionen (Schlüsselrotation, Stapelverifizierung, Verteilung von JWK Sets, Integration mit Policy-Engines):
   - Die Signatur-Pipeline verwendet die JCS- und Signature-Scope-Konventionen eines unabhängigen IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), Revision 02). Das einfache, didaktische Receipt dieser Lektion unterscheidet sich vom `{payload, signature}`-Envelope des Drafts und wird nicht als konforme Implementierung präsentiert. Der Draft veröffentlicht eine gemeinsame Konformitätstestsuite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) für Implementierungen, die auf sein Wire-Format abzielen.
   - Das Microsoft Agent Governance Toolkit verknüpft Receipts mit Cedar-basierten Policy-Entscheidungen; ein durchgängiges Beispiel finden Sie in Tutorial 33 dieses Repositorys.
   - Die Pakete `protect-mcp` (npm) und `@veritasacta/verify` (npm) bieten eine Node-basierte Implementierung der Receipt-Signierung und Offline-Verifizierung. Sie sind dafür vorgesehen, jeden MCP-Server mit einer manipulationssicheren Prüfspur zu versehen. Dazu gehört auch ein Ablauf, bei dem eine Aktion zur gemeinsamen Signierung zurückgehalten wird und eine pausierte Aktion ein an den Aktionsdigest gebundenes Genehmigungs-Receipt ausgibt (im Desktop-Ablauf durch WebAuthn abgesichert). Dabei kommt dasselbe Muster für Genehmigungs-Receipts zum Einsatz wie im Notebook zur menschlichen Autorisierung oben.
   - Das Python-SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) bietet dasselbe Ed25519- und JCS-Signaturmuster in Python mit LangChain- und CrewAI-Integrationen, einschließlich veröffentlichter Testvektoren für die Kreuzvalidierung und eines über [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) beigesteuerten Compliance-Mappings.
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** bietet eine ergänzende Durchsetzungsschicht für exakte Aktionen: offline verifizierbare Genehmigungs-Receipts, angeheftete WebAuthn- oder Quorum-Autorität, einmalige Verwendung an der Executor-Grenze und einen expliziten Pfad für unbestimmte Ergebnisse. Die Framework-Adapter behandeln ein Receipt als erforderlichen Nachweis, nicht als Beweis dafür, dass eine externe Wirkung eingetreten ist.

Die Entscheidung zwischen einer Eigenentwicklung und der Verwendung einer Bibliothek ähnelt der Entscheidung, ob man eine eigene JWT-Bibliothek schreibt oder eine geprüfte verwendet: Beides ist vertretbar; die Bibliothek spart Zeit und verringert den Prüfaufwand; der Ansatz von Grund auf zwingt Sie dazu, jedes Primitiv zu verstehen. Diese Lektion vermittelt den Ansatz von Grund auf, damit Sie für beide Möglichkeiten eine solide Grundlage haben.

## Wissensüberprüfung

Überprüfen Sie Ihr Verständnis, bevor Sie mit der Übung fortfahren.

**1. Ein Receipt wird mit dem privaten Ed25519-Schlüssel des Agenten signiert. Dem Auditor liegt nur der öffentliche Schlüssel vor. Kann der Auditor das Receipt offline verifizieren?**

<details>
<summary>Antwort</summary>

Ja, für die kryptografische Verifizierung sind nur der öffentliche Schlüssel und die signierten Bytes erforderlich. Der
Auditor muss den akzeptierten öffentlichen Schlüssel dennoch unabhängig vom Receipt beziehen und anheften.
Nach Einrichtung dieser Vertrauenskonfiguration ist kein Netzwerkaufruf erforderlich.
</details>

**2. Ein Angreifer ändert das Feld `policy_id` eines Receipts, um zu behaupten, es unterliege einer großzügigeren Policy. Die Signatur wurde über den ursprünglichen Payload erstellt. Was geschieht bei der Verifizierung?**

<details>
<summary>Antwort</summary>

Die Verifizierung schlägt fehl. Die Signatur wurde über den kanonischen Byteinhalt des ursprünglichen Payloads berechnet. Durch das Ändern eines beliebigen Payload-Felds ändern sich diese Bytes, wodurch die Signatur ungültig wird. Der Angreifer müsste den privaten Schlüssel besitzen, um eine neue gültige Signatur zu erstellen, hat ihn aber nicht.
</details>

**3. Warum enthält das Receipt ein `tool_args_hash` und ein `result_hash` anstelle der rohen Argumente und des Ergebnisses?**

<details>
<summary>Antwort</summary>

Dafür gibt es zwei Gründe. Erstens muss das Receipt möglicherweise in Umgebungen archiviert oder übertragen werden, in denen die Offenlegung des Rohinhalts (personenbezogene Daten, Geschäftsdaten) problematisch ist. Hashing hält das Receipt klein und den Inhalt privat; der Auditor prüft, ob der Hash mit einer separat gespeicherten Kopie des tatsächlichen Inhalts übereinstimmt. Zweitens haben Hashes eine feste Größe; ein Receipt mit Hashes hat unabhängig von der Größe der Ein- und Ausgaben eine begrenzte Größe.
</details>

**4. Das Feld `previous_receipt_hash` verknüpft jedes Receipt mit seinem Vorgänger. Wenn ein Angreifer unbemerkt ein Receipt aus der Mitte einer Kette löscht, was wird ungültig?**

<details>
<summary>Antwort</summary>

Jedes Receipt, das auf das gelöschte folgt. Seine Felder `previous_receipt_hash` stimmen nicht mehr mit der tatsächlichen Kette überein (weil das referenzierte Receipt nicht mehr existiert oder die Kette nun auf einen anderen Vorgänger verweist). Um die Löschung zu verbergen, müsste der Angreifer jedes spätere Receipt neu signieren, wofür er den privaten Schlüssel des Ausstellers benötigt. Eine Neusignierung mit einem anderen Schlüssel schlägt fehl, wenn sie mit dem Schlüssel des Ausstellers geprüft wird.
</details>

**5. Ein Receipt wird erfolgreich verifiziert. Beweist das, dass die Aktion des Agenten korrekt, fundiert oder richtlinienkonform war?**

<details>
<summary>Antwort</summary>

Nein. Unter einem angehefteten Schlüssel und Kettenkontext beweist ein gültiges Receipt die Zuordnung der Signatur,
die Integrität des Inhalts und die Verknüpfung mit dem vorgelegten Vorgänger. Es beweist NICHT, dass die
Aktion korrekt war oder ausgeführt wurde, dass die Policy ausgewertet wurde, dass der Zeitstempel
vertrauenswürdig ist oder dass der Datensatz vollständig ist. Dies ist die wichtigste Einschränkung dieser Lektion.
</details>

## Übungsaufgabe

Öffnen Sie `code_samples/18-signed-receipts.ipynb` und bearbeiten Sie alle vier Abschnitte:

1. **Abschnitt 1**: Signieren Sie Ihr erstes Receipt und verifizieren Sie es.
2. **Abschnitt 2**: Manipulieren Sie das Receipt und beobachten Sie, wie die Verifizierung fehlschlägt.
3. **Abschnitt 3**: Erstellen Sie eine Kette aus drei Receipts und überprüfen Sie die Integrität der Kette.
4. **Abschnitt 4**: Wenden Sie das Muster auf einen mit dem Microsoft Agent Framework erstellten Agenten an: Umhüllen Sie einen Tool-Aufruf mit Receipt-Signierung und verifizieren Sie das Receipt anschließend unabhängig.

**Zusatzaufgabe 1:** Erweitern Sie das Receipt-Schema um ein zusätzliches Feld Ihrer Wahl (beispielsweise eine Anforderungs-ID zur Nachverfolgung), aktualisieren Sie die kanonische Signaturlogik, sodass sie dieses Feld einschließt, und bestätigen Sie, dass das Receipt weiterhin die Verifizierung besteht. Ändern Sie anschließend das Feld nach dem Signieren und bestätigen Sie, dass die Verifizierung fehlschlägt. So müssen Sie verstehen, wie jedes Byte der kanonischen Kodierung zur Signatur beiträgt.

**Zusatzaufgabe 2:** Erstellen Sie einen SHA-256-Hash aus zwei Ihrer Receipts (durch Verkettung ihrer kanonischen Bytes in einer deterministischen Reihenfolge) und betten Sie den resultierenden Digest vor dem Signieren als neues Feld in ein drittes Receipt ein. Überprüfen Sie, ob alle drei Receipts weiterhin die Verifizierung bestehen. Damit haben Sie einen Inklusionsnachweis in einem Schritt erstellt: Jeder, der das dritte Receipt besitzt, kann beweisen, dass die ersten beiden zum Zeitpunkt der Signierung existierten, ohne ihre Inhalte offenlegen zu müssen. Dieses Muster verwenden Receipts mit selektiver Offenlegung in großem Maßstab (Merkle-Commitments, RFC 6962).

## Fazit

Kryptografische Receipts liefern KI-Agenten eine Prüfspur, die:

- **Unter angeheftetem Vertrauen unabhängig verifizierbar** ist: Eine Partei mit akzeptierten öffentlichen Schlüsseln und signierten Bytes kann die Verifizierung ohne Abhängigkeit von einem Dienst durchführen.
- **Manipulationen erkennbar macht**: Jede Änderung macht die Signatur ungültig.
- **Übertragbar** ist: Ein Receipt ist eine kleine JSON-Datei; es kann archiviert, übertragen und überall verifiziert werden.
- **An Standards ausgerichtet** ist: Sie basiert auf Ed25519 (RFC 8032), JCS (RFC 8785) und SHA-256, allesamt weit verbreitete Primitive.

Sie sind kein Ersatz für Eingabevalidierung, Policy-Durchsetzung, Zulassung durch den Executor,
Nachweise für Ergebnisse, Vollständigkeitskontrollen oder Identitätsinfrastruktur. Sie bilden eine Grundlage
für diese Schichten. In regulierten oder organisationsübergreifenden Workflows machen Receipts konkrete
Aussagen des Ausstellers anhand der eigenen Vertrauenskonfiguration des Auditors unabhängig überprüfbar.

Die wichtigste Erkenntnis: Receipts beweisen, dass ein bestimmter Schlüssel bestimmte
Inhalte signiert hat. Ein mitgeführter Zeitstempel ist eine Aussage des Signierenden, sofern er nicht separat mit einem Zeitstempel beglaubigt wurde. Ein
Receipt beweist weder, dass sein Inhalt wahr war, noch dass eine Aktion ausgeführt wurde oder dass der
Datensatz vollständig ist. Behalten Sie diese Unterschiede stets im Blick.

## Checkliste für den Produktiveinsatz

Wenn Sie bereit sind, von dieser Lektion zum Einsatz von mit Receipts signierten Agenten in einer realen Umgebung überzugehen:

- [ ] **Verlagern Sie den Signaturschlüssel vom Entwickler-Laptop.** Verwenden Sie Azure Key Vault, AWS KMS oder ein Hardware-Sicherheitsmodul. Der private Schlüssel, mit dem Ihre Receipts signiert werden, darf sich niemals in der Quellcodeverwaltung oder im Klartext auf Anwendungsrechnern befinden.
- [ ] **Richten Sie das Vertrauen in Verifizierungsschlüssel ein.** Veröffentlichen Sie Schlüssel über ein JWK Set oder eine Registry und lassen Sie vertrauende Parteien anschließend die akzeptierte Ausstelleridentität, den Schlüsselsatz und die Rotationsrichtlinie unabhängig von einzelnen Receipts anheften. Ein eingebetteter Schlüssel allein ist kein Vertrauensanker.
- [ ] **Verankern Sie die Kette extern.** Schreiben Sie regelmäßig den Hash des aktuellen Kettenkopfs in ein Transparenzprotokoll (Sigstore Rekor, eine RFC-3161-Zeitstempelstelle oder ein zweites internes System), damit eine externe Partei bestätigen kann: „Diese Kette existierte zu diesem Zeitpunkt.“
- [ ] **Speichern Sie Receipts unveränderlich.** Ein Nur-Anhängen-Blob-Speicher (Azure Storage mit Unveränderlichkeitsrichtlinien, AWS S3 Object Lock) verhindert, dass ein Insider die Historie auf Speicherebene umschreibt.
- [ ] **Legen Sie die Aufbewahrungsdauer fest.** Viele Compliance-Regelungen verlangen eine mehrjährige Aufbewahrung. Planen Sie das Wachstum der Receipts ein (jedes Receipt ist etwa 500 Bytes groß; ein Agent mit 10.000 Aufrufen pro Tag erzeugt etwa 1,8 GB pro Jahr).
- [ ] **Dokumentieren Sie, was Receipts nicht abdecken.** Receipts belegen Zuordnung, Integrität und Reihenfolge. Ihr Runbook sollte ausdrücklich aufführen, welche zusätzlichen Kontrollen (Eingabevalidierung, Policy-Durchsetzung, Ratenbegrenzung, Identitätsinfrastruktur) Ihre Governance zusätzlich zu Receipts umfasst.

### Haben Sie noch Fragen zur Absicherung von KI-Agenten?

Treten Sie dem [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Über diese Lektion hinaus

Diese Lektion behandelt die Signierung einzelner Receipts und Hash-verkettete Sequenzen. Dieselben Primitive lassen sich zu mehreren fortgeschritteneren Mustern kombinieren, auf die Sie bei der Weiterentwicklung Ihrer Governance möglicherweise stoßen:

- **Selektive Offenlegung.** Wenn die Felder eines Receipts unabhängig voneinander festgeschrieben werden (Merkle-Baum nach Art von RFC 6962), können Sie bestimmten Auditoren bestimmte Felder offenlegen und nachweisen, dass die übrigen unverändert sind, ohne sie offenzulegen. Das ist nützlich, wenn dasselbe Receipt sowohl eine umfassende Prüfung (die Vollständigkeit verlangt) als auch Datenschutzbestimmungen wie die DSGVO erfüllen muss (die verlangen, dass der Auditor so wenig wie nötig sieht).
- **Widerruf von Receipts.** Wird ein Signaturschlüssel kompromittiert, benötigen Sie eine Möglichkeit, alle mit diesem Schlüssel signierten Receipts ab einem bestimmten Zeitpunkt als nicht vertrauenswürdig zu kennzeichnen. Übliche Muster: kurzlebige Signaturschlüssel mit einer veröffentlichten Widerrufsliste oder ein Transparenzprotokoll mit Widerrufseinträgen.
- **Bilaterale Receipts / Receipts mit geteilter Signatur.** Bei einigen Implementierungen wird der signierte Payload in eine Hälfte vor der Ausführung (`authorization_*`) und eine Hälfte nach der Ausführung (`result_*`) aufgeteilt, die jeweils unabhängig signiert werden. Das ist nützlich, wenn die Autorisierungsentscheidung und das beobachtete Ergebnis von verschiedenen Akteuren oder zu verschiedenen Zeitpunkten erzeugt werden. Dieses Muster lässt sich zusätzlich auf das in dieser Lektion vermittelte Receipt-Format aufsetzen.
- **Zusammensetzung von Payloads.** Ein Receipt versiegelt beliebige Bytes, die Sie in `result_hash` einfügen. Payloads in der Praxis sind oft umfangreicher als das Ergebnis eines einzelnen Tool-Aufrufs: Überlegungen vor der Entscheidung (Modellvorhersage, erwogene Optionen, Nachweise und ihre Vollständigkeit, Risikoeinschätzung, Verantwortlichkeitskette, Ergebnis der Kontrollinstanz) können alle im Payload enthalten und mit einem einzigen Receipt versiegelt werden. So bleibt das Receipt-Format minimal, während sich Payload-Schemas je nach Fachgebiet weiterentwickeln können.
- **Konformität über mehrere Implementierungen hinweg.** Mehrere unabhängige Implementierungen desselben Receipt-Formats (Python, TypeScript, Rust, Go) verifizieren sich gegenseitig anhand gemeinsamer Testvektoren. Wenn Sie eine eigene Implementierung erstellen, bestätigt die Validierung anhand veröffentlichter Vektoren die Kompatibilität des Wire-Formats.
- **Migration in die Post-Quanten-Kryptografie.** Ed25519 ist heute weit verbreitet, aber nicht quantenresistent. Eine Kennzeichnung als `alg` allein ist keine Migration: Ein Profil muss die ML-DSA-Schlüsselcodierung, die kanonischen signierten Bytes, die Verifizierung, die Richtlinien für vertrauende Parteien, die Downgrade-Resistenz und die Übergangssemantik definieren. Planen und testen Sie einen Übergang mit Doppelsignatur anhand gemeinsamer Vektoren, bevor Sie Kompatibilitätsversprechen machen.

## Zusätzliche Ressourcen

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signierte Entscheidungs-Receipts für die maschinelle Zugriffskontrolle</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwortungsvolle KI für Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digitaler Signaturalgorithmus auf Basis elliptischer Kurven (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-Kanonisierungsschema (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Zertifikattransparenz</a> (Merkle-Baum-Konstruktion für Receipts mit selektiver Offenlegung)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline verifizierbare Entscheidungs-Receipts</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Konformitätstestvektoren für mehrere Implementierungen</a> für das in dieser Lektion verwendete Receipt-Format (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-Dokumentation</a> (Ed25519 in Python)

## Vorherige Lektion

[Lokale KI-Agenten erstellen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->