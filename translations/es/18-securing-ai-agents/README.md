[Ver el video de la lección: Protección de agentes de IA con recibos criptográficos](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(El equipo de contenido de Microsoft añadirá el video y la miniatura de la lección después de la fusión, siguiendo el patrón de las lecciones 14 / 15.)_

# Protección de agentes de IA con recibos criptográficos

## Introducción

Esta lección tratará:

- Por qué los registros de auditoría de los agentes de IA son importantes para el cumplimiento, la depuración y la confianza.
- Qué es un recibo criptográfico y en qué se diferencia de una línea de registro sin firmar.
- Cómo generar en Python puro un recibo firmado para una llamada a una herramienta realizada por un agente.
- Cómo verificar un recibo sin conexión y detectar manipulaciones.
- Cómo encadenar recibos para que eliminar o reordenar uno rompa la cadena.
- Qué prueban los recibos y qué es lo que explícitamente no prueban.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Identificar los modos de fallo que justifican la procedencia criptográfica de las acciones de los agentes.
- Generar un recibo firmado con Ed25519 sobre una carga útil JSON canónica.
- Verificar un recibo de forma independiente utilizando únicamente la clave pública del firmante.
- Detectar manipulaciones volviendo a verificar un recibo modificado.
- Crear una secuencia de recibos encadenados mediante hashes y explicar por qué importa la cadena.
- Reconocer el límite entre lo que prueban los recibos (atribución, integridad y orden) y lo que no prueban (corrección de la acción y solidez de la política).

## El problema: el registro de auditoría de tu agente

Imagina que has desplegado un agente de IA para Contoso Travel. El agente lee las solicitudes de los clientes, llama a una API de vuelos para buscar opciones y reserva plazas en nombre de los clientes. El trimestre pasado, el agente procesó 50.000 reservas.

Hoy llega un auditor. Hace una pregunta sencilla: "Muéstrame qué hizo tu agente".

Le entregas tus archivos de registro. El auditor los examina y plantea una pregunta más difícil: "¿Cómo sé que estos registros no se han editado?"

Este es el problema del registro de auditoría. La mayoría de los despliegues de agentes actuales dependen de:

- **Registros de aplicación**: escritos por el propio agente y editables por cualquiera que tenga acceso al sistema de archivos.
- **Servicios de registro en la nube**: permiten detectar manipulaciones a nivel de plataforma, pero solo si el auditor confía en el operador de la plataforma.
- **Registros de transacciones de bases de datos**: adecuados para cambios en bases de datos, pero no para llamadas arbitrarias a herramientas.

Ninguno de ellos puede responder a la pregunta del auditor sin exigirle que confíe en alguien (en ti, en tu proveedor de nube o en el proveedor de tu base de datos). Para uso interno, esa confianza suele ser aceptable. Para cargas de trabajo reguladas (finanzas, sanidad o cualquier actividad sujeta al Reglamento de IA de la UE), no lo es.

Los recibos criptográficos reducen este problema al crear una declaración firmada
verificable de forma independiente. El auditor sigue necesitando un motivo externo para confiar en la clave de firma y
en el componente que produjo la declaración. Una clave integrada prueba la coherencia interna,
no la identidad del emisor ni dónde se aplican los controles.

## ¿Qué es un recibo criptográfico?

Un recibo es un objeto JSON que registra lo que hizo un agente y lleva una firma digital.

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

Un recibo mínimo tiene este aspecto:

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

Tres propiedades hacen posible su funcionamiento:

1. **La firma**. La puerta de enlace del agente firma el recibo con una clave privada Ed25519. Cualquier persona que tenga la clave pública correspondiente puede verificar la firma sin conexión. Quien confíe en el recibo debe fijar esa clave o resolverla mediante un registro de confianza externo al recibo. La manipulación de cualquier campo firmado invalida la firma.

2. **Codificación canónica**. Antes de firmarlo, el recibo se serializa mediante JSON Canonicalization Scheme (JCS, RFC 8785). Esto garantiza que dos implementaciones que producen el mismo recibo lógico generen una salida idéntica byte a byte. Sin canonización, distintos serializadores JSON producirían firmas diferentes para el mismo contenido.

3. **Encadenamiento mediante hashes**. El campo `previous_receipt_hash` vincula cada recibo con el anterior. Eliminar o reordenar un recibo rompe la secuencia presentada. Para detectar el truncamiento o una reescritura controlada por el firmante también se necesita una cabecera actual de la cadena fijada previamente, un punto de control atestiguado de forma independiente o un compromiso autenticado sobre una población cerrada.

En conjunto, estas propiedades proporcionan tres garantías:

- **Atribución a una clave**: esta clave firmó este contenido. La identidad de una organización o persona requiere una vinculación de confianza con la clave.
- **Integridad**: el contenido no ha cambiado desde la firma.
- **Orden dentro de la secuencia verificada**: este recibo está vinculado a ese predecesor.

## Generación de un recibo en Python

No necesitas una biblioteca especial para generar un recibo. Las primitivas criptográficas están ampliamente disponibles y la lógica ocupa unas pocas decenas de líneas de Python.

Los ejercicios prácticos de `code_samples/18-signed-receipts.ipynb` recorren el flujo completo. El archivo bajo control de versiones `code_samples/18-signed-receipts.execution-receipt.json` registra el hash exacto del notebook, el entorno de Python, el número de celdas y las comprobaciones de la última ejecución limpia, sin cambiar las salidas guardadas de la lección. Esta es la versión resumida:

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

Ese es todo el proceso de firma. Los ejercicios del notebook explican cada paso.

## Verificación de un recibo y detección de manipulaciones

La verificación es la operación inversa:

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

Esta función recibe un recibo y la clave pública del emisor, y devuelve `True` si la firma es válida y `False` en caso contrario, incluso cuando la entrada tiene un formato incorrecto. No hay llamadas de red ni servicios de verificación: una vez que tienes la clave del emisor, la verificación es totalmente local y sin conexión. Lo que sí requiere es esa clave, obtenida de una fuente distinta del propio recibo.

Para ver la detección de manipulaciones en acción, el notebook muestra cómo:

1. Generar un recibo válido y confirmar que se verifica correctamente.
2. Modificar un byte del campo `tool_args_hash` .
3. Volver a ejecutar la verificación y observar que falla.
4. Manipularlo de nuevo, pero esta vez volver a firmarlo con una clave generada por el atacante e integrar esa clave en el recibo.

El paso 4 merece especial atención. Ese recibo es internamente coherente: su firma es auténtica para su contenido y para la clave que incluye, por lo que se verifica con la clave de su interior. Solo falla cuando se comprueba con la clave real del emisor. Los pasos 2 y 3 detectan a un atacante que no se molestó en volver a firmar; el paso 4 detecta al que sí lo hizo.

Esta es la demostración práctica de que los recibos permiten detectar manipulaciones: cualquier cambio en un campo firmado invalida la firma, siempre que verifiques con una clave que no haya proporcionado el atacante. El objeto `signature` en sí queda fuera de los bytes firmados, por lo que la clave que uses para verificar debe proceder de una fuente distinta del recibo.

## Encadenamiento de recibos para agentes de varios pasos

Un único recibo firmado protege una acción. Una cadena de recibos protege una secuencia.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Cada recibo registra el hash del recibo anterior. Para eliminar el recibo 2 sin que se note, un atacante tendría que hacer una de estas dos cosas:

- Modificar el campo `previous_receipt_hash` del recibo 3 (invalida la firma del recibo 3), O BIEN
- Falsificar una nueva firma en un recibo 3 modificado (requiere la clave privada del agente).

Si la clave privada está en un almacén de claves de hardware y los verificadores comprueban cada recibo con la clave pública del emisor, obtenida de forma independiente (un JWK Set publicado o un valor de configuración fijado), ninguno de los dos ataques es viable sin ser detectado. Publicar la clave dentro de cada recibo no es suficiente: un atacante puede volver a firmar con su propia clave e integrar esa en su lugar, como ocurre en el caso de prueba `04_resigned_receipt.json`.

El notebook explica cómo:

1. Crear una cadena de tres recibos.
2. Verificar que el campo `previous_receipt_hash` de cada recibo coincide con el hash real del recibo anterior.
3. Manipular un recibo intermedio y observar que la cadena se rompe exactamente en ese punto.

Así se genera un registro de auditoría que un auditor externo puede verificar con sus
propias claves de emisor fijadas y puntos de control de la cadena, sin confiar en tu almacén de registros modificable.

## Qué prueban los recibos (y qué no prueban)

Esta es la sección más importante de la lección. Los recibos son poderosos, pero su alcance es limitado.

**Los recibos prueban tres cosas:**

1. **Atribución**: una clave específica firmó una carga útil específica.
2. **Integridad**: la carga útil no ha cambiado desde la firma.
3. **Orden dentro de una secuencia presentada y verificada**: este recibo está vinculado a ese predecesor.

**Los recibos NO prueban:**

1. **Corrección**: que la acción del agente fuera la correcta. Un recibo puede firmarse con la misma facilidad para una respuesta incorrecta que para una correcta.
2. **Cumplimiento de políticas**: que la política mencionada en `policy_id` se haya evaluado realmente o que hubiera permitido esta acción de haberse comprobado. El recibo registra lo que se declaró, no lo que se hizo cumplir.
3. **Identidad más allá de la clave**: el recibo dice "esta clave firmó este contenido". No dice "esta persona autorizó esto". Vincular una clave con una persona u organización requiere una infraestructura de identidad independiente (un directorio, un registro de claves públicas, etc.).
4. **Veracidad de las entradas**: si el agente recibe un prompt manipulado y actúa en consecuencia, el recibo registra fielmente la acción. Los recibos se sitúan después de la validación de entradas, no la sustituyen.
5. **Ejecución o efecto en el mundo real**: un recibo posterior a una llamada registra lo que su emisor afirma que ocurrió. Probar la admisión o conciliar un efecto externo requiere pruebas del ejecutor real o del punto de interacción con el proveedor.
6. **Integridad del conjunto**: un recibo ausente puede indicar que se bloqueó, omitió, perdió o no se instrumentó. La ausencia solo se convierte en prueba dentro de una población cerrada autenticada.
7. **Hora de confianza**: una marca de tiempo firmada prueba que el firmante incluyó ese valor, no que el valor fuera correcto. La hora de confianza requiere una autoridad de tiempo independiente o un punto de control atestiguado.

**La clave del recibo no es la clave con la que verificas.** Esto se desprende del punto 3 y es el único caso en el que la distinción debe cambiar tu código, no solo tu comprensión. El campo `public_key` del ejemplo anterior está ahí para que el ejemplo sea autónomo. Un verificador nunca debe confiar en él. Cualquiera puede tomar un recibo, modificarlo, firmarlo con una clave que haya generado e integrar esa clave; el resultado se verifica perfectamente con su propia clave. Ese es el caso de prueba `04_resigned_receipt.json` de `sample_receipts/`, y por eso `verify_receipt` anterior recibe la clave como argumento en lugar de leerla del recibo. Obtén la clave del emisor de forma independiente, del JWK Set de la lista de comprobación para producción de más abajo o de otro ancla fijada previamente, y verifica con ella. Una firma comprobada con una clave que llegó en el mismo sobre solo prueba que el sobre es internamente coherente.

Este límite importa por dos razones:

- Te indica para qué son útiles los recibos: hacer que el comportamiento del agente sea auditable y permita detectar manipulaciones, incluso entre organizaciones.
- Te indica qué capas adicionales sigues necesitando: validación de entradas (Lección 6), aplicación de políticas (tratada brevemente más abajo)e infraestructura de identidad (fuera del alcance de esta lección).

Un error habitual es suponer que "tenemos recibos" significa "tenemos gobernanza". No es así. Los recibos son una base. La gobernanza es el sistema que construyes sobre ella.

## Vinculación de la firma de un aprobador a la acción exacta

El punto 3 anterior merece su propia sección: un recibo de acción dice "esta clave firmó este contenido", nunca "una persona autorizó esto". Para acciones de alto riesgo (reembolsos, eliminaciones o transferencias bancarias), una firma independiente de un aprobador puede vincular la acción exacta. Vincular esa clave con una persona y comprobar su presencia siguen siendo responsabilidades independientes.

El notebook complementario `code_samples/human-authorization-receipts.ipynb` añade un segundo tipo de recibo, `human.approval.v1`, con la misma estructura de sobre que los recibos de la lección (una carga útil tipada firmada con Ed25519 sobre sus bytes JCS canónicos, con el objeto `signature` fuera de los bytes firmados). Una clave de aprobador firma la **acción canónica completa y su digest**; una clave de agente firma una declaración que incluye el **mismo digest de acción** y un `parent_approval_ref`, el `receipt_hash` de la aprobación, siguiendo la misma convención que `previous_receipt_hash` en la cadena que creaste antes. Un único `verify_chain` recorre ambos artefactos con **registros de claves fijadas independientes** (claves de aprobadores frente a claves de agentes), de modo que se comparte la ruta de código, pero nunca las autoridades.

La propiedad que esto proporciona, expresada con precisión, es: *la clave fijada del aprobador firmó esta
acción exacta, y la clave del agente firmó posteriormente una declaración que contiene el mismo digest de acción.*
Esa es una prueba útil, pero por sí sola no demuestra que la acción se ejecutara. Para
controlar la ejecución, la aprobación exacta también debe reservarse y consumirse una sola vez en el
límite del ejecutor real; los resultados desconocidos del proveedor deben seguir siendo desconocidos en lugar de
reintentarse a ciegas. Los casos de prueba de rechazo del notebook comprueban la capa de cadena de recibos:

- manipulación, problema del intermediario confundido, claves falsificadas en cualquiera de los dos lados y entradas con formato incorrecto;
- **autoridad obsoleta**: una firma que sigue verificándose, pero se rechaza porque cambió la versión de la política, la clave del aprobador se retiró del registro fijado o la aprobación caducó antes de la hora de verificación indicada;
- **sustitución del digest**: un recibo de acción firmado válidamente que apunta a una aprobación *real* que vincula una acción canónica *diferente* .

Cada fallo produce un rechazo con un motivo distinto, de modo que un auditor que lo lea puede distinguir si la autoridad quedó obsoleta o si cambió la acción declarada. La verificación es de solo lectura y repetible: no consume la aprobación ni invoca a un proveedor. Un ejecutor independiente necesita protección duradera y atómica contra la repetición, así como resultados explícitos de éxito, fallo e indeterminación. El recibo de aprobación humana es una composición educativa definida por esta lección, no un tipo de recibo definido por `draft-farley-acta-signed-receipts`.

## Referencias para producción

El código Python de esta lección es intencionalmente mínimo para que puedas leer cada línea y entender exactamente qué está ocurriendo. En producción, tienes dos opciones:

1. **Construir directamente sobre las primitivas criptográficas.** Las 50 líneas que viste arriba son suficientes para muchos casos de uso. PyNaCl (Ed25519) y el paquete `jcs` (JSON canónico) son bibliotecas bien mantenidas y auditadas.

2. **Usar una biblioteca de recibos para producción.** Varios proyectos de código abierto implementan el mismo patrón con funciones adicionales (rotación de claves, verificación por lotes, distribución de JWK Set e integración con motores de políticas):
   - La canalización de firma utiliza las convenciones JCS y de ámbito de firma de un borrador independiente de Internet de IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisión 02). El recibo educativo plano de esta lección difiere del sobre `{payload, signature}` del borrador y no se presenta como una implementación conforme. El borrador publica un conjunto de pruebas de conformidad compartido ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para las implementaciones que se ajustan a su formato de transmisión.
   - Microsoft Agent Governance Toolkit combina recibos con decisiones de políticas basadas en Cedar; consulta el Tutorial 33 de ese repositorio para ver un ejemplo de principio a fin.
   - Los paquetes `protect-mcp` (npm) y `@veritasacta/verify` (npm) proporcionan una implementación basada en Node para firmar recibos y verificarlos sin conexión, diseñada para envolver cualquier servidor MCP con un registro de auditoría a prueba de manipulaciones. Esto incluye un flujo retenido para cosignar en el que una acción en pausa emite un recibo de aprobación vinculado al resumen de la acción (respaldado por WebAuthn en el flujo de escritorio), el mismo patrón de recibo de aprobación que el cuaderno de autorización humana anterior.
   - El SDK de Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) proporciona el mismo patrón de firma Ed25519 + JCS en Python, con integraciones de LangChain y CrewAI, incluidos vectores de prueba de validación cruzada publicados y una asignación de cumplimiento aportada mediante [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** proporciona una capa complementaria para la aplicación de acciones exactas: recibos de aprobación verificables sin conexión, autoridad WebAuthn o de cuórum fijada, consumo único en el límite del ejecutor y una ruta explícita para resultados indeterminados. Sus adaptadores de marco tratan un recibo como evidencia necesaria, no como prueba de que ocurrió un efecto externo.

La decisión entre crear tu propia solución y usar una biblioteca refleja la decisión entre escribir tu propia biblioteca JWT y usar una probada: ambas son razonables; la biblioteca ahorra tiempo y reduce la superficie de auditoría; el enfoque desde cero te obliga a entender cada primitiva. Esta lección enseña el método desde cero para que tengas los fundamentos necesarios para cualquiera de las dos opciones.

## Comprobación de conocimientos

Comprueba cuánto has entendido antes de pasar al ejercicio práctico.

**1. Un recibo se firma con la clave privada Ed25519 del agente. El auditor solo tiene la clave pública. ¿Puede el auditor verificar el recibo sin conexión?**

<details>
<summary>Respuesta</summary>

Sí, la verificación criptográfica solo requiere la clave pública y los bytes firmados. El
auditor debe obtener y fijar la clave pública aceptada de manera independiente del recibo.
Una vez establecida esa configuración de confianza, no se requiere ninguna llamada a la red.
</details>

**2. Un atacante modifica el campo `policy_id` de un recibo para afirmar que se regía por una política más permisiva. La firma se calculó sobre el contenido original. ¿Qué ocurre durante la verificación?**

<details>
<summary>Respuesta</summary>

La verificación falla. La firma se calculó sobre los bytes canónicos del contenido original; modificar cualquier campo del contenido cambia esos bytes, lo que invalida la firma. El atacante necesitaría la clave privada para generar una nueva firma válida, pero no la tiene.
</details>

**3. ¿Por qué el recibo incluye un `tool_args_hash` y un `result_hash` en lugar de los argumentos y el resultado sin procesar?**

<details>
<summary>Respuesta</summary>

Por dos motivos. Primero, puede que sea necesario archivar o transmitir el recibo en entornos donde filtrar el contenido sin procesar (información personal identificable, datos empresariales) sea un problema. El uso de hashes mantiene el recibo pequeño y el contenido privado; el auditor verifica que el hash coincida con una copia del contenido real almacenada por separado. Segundo, los hashes tienen un tamaño fijo; un recibo con hashes tiene un tamaño acotado, independientemente del tamaño de las entradas y salidas.
</details>

**4. El campo `previous_receipt_hash` vincula cada recibo con su predecesor. Si un atacante elimina silenciosamente un recibo del medio de una cadena, ¿qué queda invalidado?**

<details>
<summary>Respuesta</summary>

Todos los recibos posteriores al eliminado. Sus campos `previous_receipt_hash` ya no coinciden con la cadena real (porque el recibo al que hacían referencia ya no existe o porque la cadena ahora apunta a un predecesor distinto). Para ocultar la eliminación, el atacante tendría que volver a firmar todos los recibos posteriores, lo que requiere la clave privada del emisor. Una nueva firma con cualquier otra clave falla al comprobarse con la clave del emisor.
</details>

**5. Un recibo se verifica correctamente. ¿Eso demuestra que la acción del agente fue correcta, sólida o conforme a la política?**

<details>
<summary>Respuesta</summary>

No. Bajo una clave fijada y el contexto de la cadena, un recibo válido demuestra la atribución de la firma,
la integridad del contenido y un vínculo con el predecesor presentado. NO demuestra que la
acción fuera correcta o se ejecutara, que se evaluara la política, que la marca de tiempo sea
de confianza ni que el conjunto de registros esté completo. Este es el límite más importante de la lección.
</details>

## Ejercicio práctico

Abre `code_samples/18-signed-receipts.ipynb` y completa las cuatro secciones:

1. **Sección 1**: Firma tu primer recibo y verifícalo.
2. **Sección 2**: Manipula el recibo y observa cómo falla la verificación.
3. **Sección 3**: Crea una cadena de tres recibos y verifica su integridad.
4. **Sección 4**: Aplica el patrón a un agente creado con Microsoft Agent Framework: envuelve una llamada a una herramienta en la firma de un recibo y luego verifica el recibo de forma independiente.

**Desafío adicional 1:** Amplía el esquema del recibo con un campo adicional de tu elección (por ejemplo, un ID de solicitud para el seguimiento), actualiza la lógica de firma canónica para incluirlo y confirma que el recibo sigue completando correctamente el ciclo de ida y vuelta de la verificación. Luego modifica el campo después de firmar y confirma que la verificación falla. Esto te obliga a entender cómo cada byte de la codificación canónica contribuye a la firma.

**Desafío adicional 2:** Calcula el hash SHA-256 de dos de tus recibos (concatenando sus bytes canónicos en un orden determinista) e incrusta el resumen resultante como un campo nuevo en un tercer recibo antes de firmarlo. Verifica que los tres recibos sigan completando correctamente el ciclo de ida y vuelta. Acabas de crear una prueba de inclusión de un solo paso: cualquiera que tenga el tercer recibo puede demostrar que los dos primeros existían cuando se firmó, sin necesidad de revelar su contenido. Este es el patrón que utilizan a gran escala los recibos con divulgación selectiva (compromisos de Merkle, RFC 6962).

## Conclusión

Los recibos criptográficos proporcionan a los agentes de IA un registro de auditoría que es:

- **Verificable de forma independiente bajo una confianza fijada**: una parte que tenga claves públicas aceptadas y bytes firmados puede verificar sin depender de un servicio.
- **A prueba de manipulaciones**: cualquier modificación invalida la firma.
- **Portátil**: un recibo es un archivo JSON pequeño; se puede archivar, transmitir y verificar en cualquier lugar.
- **Alineado con los estándares**: se basa en Ed25519 (RFC 8032), JCS (RFC 8785) y SHA-256, primitivas ampliamente desplegadas.

No sustituyen la validación de entradas, la aplicación de políticas, la admisión del ejecutor,
la evidencia de resultados, los controles de integridad ni la infraestructura de identidad. Son los cimientos
de esas capas. En flujos de trabajo regulados o entre varias organizaciones, los recibos permiten verificar de forma independiente
afirmaciones específicas del emisor conforme a la configuración de confianza propia del auditor.

La conclusión más importante: los recibos demuestran que una clave específica firmó un contenido
específico. Una marca de tiempo incluida es una afirmación del firmante, salvo que se certifique el tiempo por separado. Un
recibo no demuestra que su contenido fuera verdadero, que una acción se ejecutara ni que el
conjunto de registros esté completo. Mantén esas distinciones bien claras.

## Lista de verificación para producción

Cuando estés listo para pasar de esta lección a desplegar agentes que firman recibos en un entorno real:

- [ ] **Saca la clave de firma del portátil del desarrollador.** Usa Azure Key Vault, AWS KMS o un módulo de seguridad de hardware. La clave privada que firma tus recibos nunca debe estar en el control de código fuente ni en texto sin formato en las máquinas de la aplicación.
- [ ] **Establece la confianza en las claves de verificación.** Publica las claves mediante un JWK Set o un registro; luego, haz que las partes que confían en ellas fijen la identidad del emisor aceptado, el conjunto de claves y la política de rotación fuera de cada recibo. Una clave incluida en línea por sí sola no es un ancla de confianza.
- [ ] **Ancla la cadena externamente.** Escribe periódicamente el hash más reciente de la cabeza de la cadena en un registro de transparencia (Sigstore Rekor, una autoridad de marcas de tiempo RFC 3161 o un segundo sistema interno) para que una parte externa pueda confirmar «esta cadena existía en ese momento».
- [ ] **Almacena los recibos de forma inmutable.** El almacenamiento de blobs de solo anexado (Azure Storage con políticas de inmutabilidad, AWS S3 Object Lock) impide que una persona interna reescriba el historial en la capa de almacenamiento.
- [ ] **Decide el período de conservación.** Muchos regímenes de cumplimiento exigen conservar los datos durante varios años. Planifica el crecimiento de los recibos (cada recibo ocupa unos 500 bytes; un agente que realiza 10K llamadas al día produce unos 1,8 GB al año).
- [ ] **Documenta lo que los recibos no cubren.** Los recibos demuestran atribución, integridad y orden. Tu manual de operaciones debe enumerar explícitamente los controles adicionales (validación de entradas, aplicación de políticas, limitación de frecuencia e infraestructura de identidad) que acompañan a los recibos en tu enfoque de gobernanza.

### ¿Tienes más preguntas sobre cómo proteger agentes de IA?

Únete al [Discord de Microsoft Foundry](https://aka.ms/ai-agents/discord) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Más allá de esta lección

Esta lección cubre la firma de recibos individuales y las secuencias encadenadas por hash. Las mismas primitivas se combinan en varios patrones más avanzados que puedes encontrar a medida que madura tu enfoque de gobernanza:

- **Divulgación selectiva.** Cuando los campos de un recibo se comprometen de forma independiente (árbol de Merkle al estilo RFC 6962), puedes revelar campos específicos a auditores específicos y demostrar que el resto no ha cambiado, sin exponerlo. Es útil cuando el mismo recibo debe satisfacer tanto una auditoría exhaustiva (que requiere integridad) como normativas de minimización de datos como el RGPD (que exigen que el auditor vea solo lo necesario).
- **Revocación de recibos.** Si se ve comprometida una clave de firma, necesitas una forma de marcar como no confiables todos los recibos firmados con esa clave a partir de un momento determinado. Patrones estándar: claves de firma de corta duración más una lista de revocación publicada, o un registro de transparencia con entradas de revocación.
- **Recibos bilaterales / con firma dividida.** Algunas implementaciones dividen el contenido firmado en mitades previas a la ejecución (`authorization_*`) y posteriores a la ejecución (`result_*`) con firmas independientes. Esto resulta útil cuando la decisión de autorización y el resultado observado los producen actores distintos o en momentos diferentes. Este patrón se compone de forma aditiva sobre el formato de recibo enseñado en esta lección.
- **Composición del contenido.** Un recibo sella los bytes que incluyas en `result_hash`. Los contenidos del mundo real suelen ser más completos que el resultado de una sola llamada a una herramienta: el razonamiento previo a la decisión (predicción del modelo, opciones consideradas, evidencia y su integridad, postura ante el riesgo, cadena de rendición de cuentas y resultado de la verificación) puede incluirse en el contenido y quedar sellado por un único recibo. Así se mantiene mínimo el formato del recibo y se permite que los esquemas de contenido evolucionen en cada dominio.
- **Conformidad entre implementaciones.** Varias implementaciones independientes del mismo formato de recibo (Python, TypeScript, Rust, Go) se verifican entre sí con vectores de prueba compartidos. Si creas tu propia implementación, validarla con vectores publicados confirma la compatibilidad del formato de transmisión.
- **Migración poscuántica.** Ed25519 está ampliamente desplegado hoy, pero no es resistente a la computación cuántica. Una etiqueta `alg` por sí sola no constituye una migración: un perfil debe definir la codificación de claves ML-DSA, los bytes canónicos firmados, la verificación, la política de las partes que confían en ellas, la resistencia a las degradaciones y la semántica de transición. Planifica y prueba una transición con doble firma frente a vectores compartidos antes de afirmar que hay compatibilidad.

## Recursos adicionales

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Borrador de Internet de IETF: Recibos de decisiones firmados para el control de acceso entre máquinas</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsable para Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmo de firma digital de curva de Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Esquema de canonicalización de JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparencia de certificados</a> (construcción de árbol de Merkle utilizada por los recibos con divulgación selectiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Recibos de decisiones verificables sin conexión</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vectores de prueba de conformidad entre implementaciones</a> para el formato de recibo utilizado en esta lección (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentación de PyNaCl</a> (Ed25519 en Python)

## Lección anterior

[Creación de agentes de IA locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->