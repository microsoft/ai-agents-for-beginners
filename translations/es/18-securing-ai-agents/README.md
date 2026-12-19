[Ver el video de la lección: Protección de agentes de IA con recibos criptográficos](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(El equipo de contenido de Microsoft añadirá el video de la lección y la miniatura después de la integración, siguiendo el patrón de la lección 14 / 15.)_

# Protección de agentes de IA con recibos criptográficos

## Introducción

En esta lección veremos:

- Por qué los registros de auditoría de los agentes de IA son importantes para el cumplimiento, la depuración y la confianza.
- Qué es un recibo criptográfico y en qué se diferencia de una línea de registro sin firmar.
- Cómo generar un recibo firmado para una llamada a una herramienta de un agente usando Python básico.
- Cómo verificar un recibo sin conexión y detectar manipulaciones.
- Cómo encadenar recibos para que eliminar o reordenar uno rompa la cadena.
- Qué prueban los recibos y qué no prueban explícitamente.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Identificar los modos de fallo que motivan la procedencia criptográfica de las acciones de los agentes.
- Generar un recibo firmado con Ed25519 sobre una carga JSON canónica.
- Verificar un recibo de forma independiente usando únicamente la clave pública del firmante.
- Detectar manipulaciones volviendo a ejecutar la verificación en un recibo modificado.
- Crear una secuencia de recibos encadenados mediante hashes y explicar por qué es importante la cadena.
- Reconocer el límite entre lo que prueban los recibos (atribución, integridad, orden) y lo que no prueban (corrección de la acción, solidez de la política).

## El problema: el registro de auditoría de tu agente

Imagina que has implementado un agente de IA para Contoso Travel. El agente lee las solicitudes de los clientes, llama a una API de vuelos para consultar opciones y reserva asientos en nombre del cliente. El trimestre pasado, el agente procesó 50 000 reservas.

Hoy llega un auditor. Hace una pregunta sencilla: «Muéstrame qué hizo tu agente».

Le entregas tus archivos de registro. El auditor los mira y hace la pregunta más difícil: «¿Cómo sé que estos registros no se editaron?»

Este es el problema de los registros de auditoría. La mayoría de las implementaciones de agentes actuales dependen de:

- **Registros de la aplicación**: escritos por el propio agente, editables por cualquiera que tenga acceso al sistema de archivos.
- **Servicios de registro en la nube**: a prueba de manipulaciones en la plataforma, pero solo si el auditor confía en el operador de la plataforma.
- **Registros de transacciones de bases de datos**: adecuados para los cambios en bases de datos, pero no para llamadas arbitrarias a herramientas.

Ninguno de estos puede responder a la pregunta del auditor sin exigirle que confíe en alguien (tú, tu proveedor de nube, tu proveedor de bases de datos). Para uso interno, esa confianza suele ser aceptable. En cargas de trabajo reguladas (finanzas, atención sanitaria, cualquier actividad sujeta a la Ley de IA de la UE), no lo es.

Los recibos criptográficos acotan este problema al hacer que una declaración firmada sea verificable de forma independiente. El auditor sigue necesitando una razón externa al sistema para confiar en la clave de firma y
en el componente que generó la declaración. Una clave integrada demuestra coherencia interna,
no la identidad del emisor ni dónde se aplicó la medida.
ni la ubicación de la aplicación de la medida.

## ¿Qué es un recibo criptográfico?

Un recibo es un objeto JSON que registra lo que hizo un agente y está firmado con una firma digital.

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

Tres propiedades hacen el trabajo:

1. **La firma**. El recibo está firmado por la pasarela del agente con una clave privada Ed25519. Cualquiera que tenga la clave pública correspondiente puede verificar la firma sin conexión. La parte que confía debe fijar esa clave o resolverla desde un registro de confianza externo al recibo. La manipulación de cualquier campo firmado invalida la firma.

2. **Codificación canónica**. Antes de firmar, el recibo se serializa usando JSON Canonicalization Scheme (JCS, RFC 8785). Esto garantiza que dos implementaciones que producen el mismo recibo lógico generen una salida idéntica byte por byte. Sin canonicalización, distintos serializadores JSON producirían firmas diferentes para el mismo contenido.

3. **Encadenamiento de hashes**. El campo `previous_receipt_hash` vincula cada recibo con el anterior. Eliminar o reordenar un recibo rompe la secuencia presentada. Detectar el truncamiento o una reescritura controlada por el firmante también requiere un encabezado de cadena actual fijado, un punto de control presenciado de forma independiente o un compromiso autenticado de una población cerrada.

En conjunto, estas propiedades ofrecen tres garantías:

- **Atribución a una clave**: esta clave firmó este contenido. La identidad de una organización o persona requiere una asociación de claves de confianza.
- **Integridad**: el contenido no ha cambiado desde que se firmó.
- **Orden dentro de la secuencia verificada**: este recibo enlaza con ese predecesor.

## Generar un recibo en Python

No necesitas una biblioteca especial para generar un recibo. Las primitivas criptográficas están ampliamente disponibles y la lógica ocupa unas pocas decenas de líneas de Python.

Los ejercicios prácticos de `code_samples/18-signed-receipts.ipynb` recorren todo el proceso. El `code_samples/18-signed-receipts.execution-receipt.json` controlado por el código fuente registra el hash exacto del cuaderno, el entorno de Python, el número de celdas y las comprobaciones de la última ejecución limpia, sin cambiar los resultados guardados de la lección. En resumen:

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

Ese es todo el proceso de firma. Los ejercicios del cuaderno recorren cada paso.

## Verificar un recibo y detectar manipulaciones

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

Esta función recibe un recibo y la clave pública del emisor, y devuelve `True` si la firma es válida y `False` en caso contrario, incluso si la entrada está mal formada. No hay llamadas de red ni servicios de verificación: una vez que tienes la clave del emisor, la verificación se realiza íntegramente de forma local y sin conexión. Lo que aún se necesita es esa clave, obtenida de un lugar distinto del propio recibo.

Para ver la detección de manipulaciones en acción, el cuaderno recorre estos pasos:

1. Generar un recibo válido y confirmar que se verifica.
2. Modificar un byte del campo `tool_args_hash` .
3. Volver a ejecutar la verificación y ver que falla.
4. Volver a manipularlo, pero esta vez volver a firmarlo con una clave generada por el atacante e incluir esa clave en el recibo.

Vale la pena detenerse en el paso 4. Ese recibo es internamente coherente: su firma es auténtica para su contenido y para la clave que incluye, así que se verifica con la clave que contiene. Solo falla cuando se comprueba con la clave real del emisor. Los pasos 2 y 3 detectan a un atacante que no se molestó en volver a firmar; el paso 4 detecta al que sí lo hizo.

Esta es la demostración práctica de que los recibos permiten detectar manipulaciones: cualquier cambio en un campo firmado rompe la firma, siempre que se verifique con una clave que el atacante no haya proporcionado. El objeto `signature` en sí queda fuera de los bytes firmados, por eso la clave con la que verificas debe proceder de un lugar distinto del recibo.

## Encadenar recibos para agentes con varios pasos

Un recibo firmado protege una acción. Una cadena de recibos protege una secuencia.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Cada recibo registra el hash del recibo anterior. Para eliminar silenciosamente el recibo 2, un atacante tendría que hacer una de estas cosas:

- Modificar el campo `previous_receipt_hash` del recibo 3 (rompe la firma del recibo 3), O
- Falsificar una nueva firma en un recibo 3 modificado (requiere la clave privada del agente).

Si la clave privada está en una bóveda de claves de hardware y los verificadores comprueban cada recibo con la clave pública del emisor, obtenida de forma independiente (un conjunto JWK publicado o un valor de configuración fijado), ninguno de los ataques es viable sin que se detecte. No basta con publicar la clave dentro de cada recibo: un atacante puede volver a firmarlo con su propia clave e incluir esa clave en su lugar, lo cual es un artefacto de prueba `04_resigned_receipt.json`.

El cuaderno recorre estos pasos:

1. Crear una cadena de tres recibos.
2. Verificar que el campo de cada recibo `previous_receipt_hash` coincida con el hash real del recibo anterior.
3. Manipular un recibo de la mitad de la cadena y ver cómo esta se rompe justo en ese punto.

Así se genera un registro de auditoría que un auditor externo puede verificar con sus propias
claves de emisor fijadas y puntos de control de la cadena, sin confiar en tu almacén de registros mutable.

## Qué prueban los recibos (y qué no prueban)

Esta es la sección más importante de la lección. Los recibos son poderosos, pero su alcance es limitado.

**Los recibos prueban tres cosas:**

1. **Atribución**: una clave específica firmó una carga específica.
2. **Integridad**: la carga no ha cambiado desde que se firmó.
3. **Orden dentro de una secuencia presentada y verificada**: este recibo enlaza con ese predecesor.

**Los recibos NO prueban:**

1. **Corrección**: que la acción del agente haya sido la correcta. Un recibo puede firmarse con la misma facilidad para una respuesta equivocada que para una correcta.
2. **Cumplimiento de las políticas**: que la política a la que se hace referencia en `policy_id` se haya evaluado realmente, ni que hubiera permitido esta acción si se hubiera comprobado. El recibo registra lo que se afirmó, no lo que se hizo cumplir.
3. **Identidad más allá de la clave**: el recibo dice «esta clave firmó este contenido». No dice «esta persona lo autorizó». Vincular una clave con una persona u organización requiere una infraestructura de identidad aparte (un directorio, un registro de claves públicas, etc.).
4. **Veracidad de las entradas**: si el agente recibe una instrucción manipulada y actúa en consecuencia, el recibo registra fielmente la acción. Los recibos son posteriores a la validación de entradas; no la sustituyen.
5. **Ejecución o efecto en el mundo real**: un recibo posterior a la llamada registra lo que, según afirma su emisor, ocurrió. Para demostrar la admisión o conciliar un efecto externo se necesita evidencia del ejecutor real o del límite del proveedor.
6. **Integridad**: la ausencia de un recibo puede significar que se bloqueó, se omitió, se perdió o no se instrumentó. La ausencia solo se convierte en evidencia dentro de una población cerrada autenticada.
7. **Tiempo de confianza**: una marca de tiempo firmada demuestra que el firmante incluyó ese valor, no que el valor fuera correcto. Para confiar en el tiempo se necesita una autoridad temporal independiente o un punto de control presenciado.

**La clave del recibo no es la clave con la que verificas.** Esto se desprende del punto 3 y es el único aspecto en que la distinción debe cambiar tu código, no solo tu comprensión. El objeto `public_key` del ejemplo anterior está ahí para que el ejemplo sea autónomo. Un verificador nunca debe confiar en él. Cualquiera puede tomar un recibo, alterarlo, firmarlo con una clave que haya generado e incluir esa clave; el resultado se verifica perfectamente contra sí mismo. Eso es un artefacto de prueba `04_resigned_receipt.json` en `sample_receipts/`y por eso `verify_receipt` en el ejemplo anterior recibe la clave como argumento en lugar de leerla del recibo. Obtén la clave del emisor de forma independiente, del conjunto JWK de la lista de comprobación de producción que aparece más adelante o de otro ancla que hayas fijado de antemano, y verifica con ella. Una firma verificada con una clave que llegó en el mismo sobre solo demuestra que el sobre es internamente coherente.

Este límite importa por dos motivos:

- Te indica para qué sirven los recibos: hacer que el comportamiento de los agentes sea auditable y detectable en caso de manipulación, incluso entre distintas organizaciones.
- Te indica qué capas adicionales siguen siendo necesarias: validación de entradas (Lección 6), aplicación de políticas (que se aborda brevemente más adelante)e infraestructura de identidad (fuera del alcance de esta lección).

Un error común es suponer que «tenemos recibos» significa «tenemos una gobernanza». No es así. Los recibos son una base. La gobernanza es el sistema que construyes sobre ella.

## Vincular la firma de un aprobador con la acción exacta

El punto 3 anterior merece una sección propia: un recibo de acción dice «esta clave firmó este contenido», nunca «una persona lo autorizó». Para acciones de alto riesgo (reembolsos, eliminaciones, transferencias bancarias), una firma aparte del aprobador puede vincularse con la acción exacta. Vincular esa clave con una persona y comprobar que la persona está presente son responsabilidades independientes.

El cuaderno complementario `code_samples/human-authorization-receipts.ipynb` añade un segundo tipo de recibo, `human.approval.v1`, con la misma estructura de sobre que los recibos de la lección (una carga tipada firmada con Ed25519 sobre sus bytes JCS canónicos, con el objeto `signature` fuera de los bytes firmados). Una clave de aprobador firma la **acción canónica completa y su resumen criptográfico**; una clave de agente firma una declaración que contiene el **mismo resumen de la acción** y un `parent_approval_ref`, el `receipt_hash` de la aprobación, según la misma convención que `previous_receipt_hash` en la cadena que creaste antes. Un `verify_chain` recorre ambos artefactos usando **registros de claves fijados por separado** (claves de aprobadores frente a claves de agentes), de modo que se comparte la ruta del código, pero las autoridades nunca se mezclan.

La propiedad que esto aporta, expresada con precisión: *la clave de aprobador fijada firmó esta
acción exacta, y la clave del agente firmó después una declaración que contiene el mismo resumen de la acción.*
Es una evidencia útil, pero por sí sola no demuestra que la acción se haya ejecutado. Para
controlar la ejecución, la aprobación exacta también debe reservarse y consumirse una sola vez en el
límite del ejecutor real; los resultados desconocidos del proveedor deben seguir siendo desconocidos, en lugar de
reintentarse a ciegas. Los casos de rechazo del cuaderno prueban la capa de la cadena de recibos:

- manipulación, confusión del agente delegado, claves falsificadas en cualquiera de los lados y entradas mal formadas;
- **autoridad obsoleta**: una firma que todavía se verifica, pero que se rechaza de todos modos porque cambió la versión de la política, la clave del aprobador se retiró del registro fijado o la aprobación caducó antes del momento de verificación indicado;
- **sustitución del resumen criptográfico**: un recibo de acción firmado válidamente que apunta a una aprobación *real* que vincula una acción canónica *distinta* .

Cada fallo se rechaza con un motivo distinto, de modo que un auditor que lea un rechazo puede saber si la autoridad quedó obsoleta o si cambió la acción declarada. La verificación es de solo lectura y repetible: no consume la aprobación ni invoca a un proveedor. Un ejecutor independiente necesita protección duradera y atómica contra la repetición, además de resultados explícitos de éxito, fallo e indeterminación. El recibo de aprobación humana es una composición didáctica definida por esta lección, no un tipo de recibo definido por `draft-farley-acta-signed-receipts`.

## Referencias de producción

El código de Python de esta lección es intencionalmente minimalista para que puedas leer cada línea y entender exactamente lo que sucede. En producción, tienes dos opciones:

1. **Construir directamente sobre primitivas criptográficas.** Las 50 líneas que viste arriba bastan para muchos casos de uso. PyNaCl (Ed25519) y el paquete `jcs` de (JSON canónico) son bibliotecas bien mantenidas y auditadas.

2. **Usar una biblioteca de recibos para producción.** Varios proyectos de código abierto implementan el mismo patrón con funciones adicionales (rotación de claves, verificación por lotes, distribución de JWK Set e integración con motores de políticas):
   - La canalización de firma usa las convenciones JCS y de alcance de firma de un borrador independiente de Internet de la IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisión 02). El recibo educativo plano de esta lección difiere del `{payload, signature}` sobre del borrador y no se presenta como una implementación conforme. El borrador publica un conjunto compartido de pruebas de conformidad ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para las implementaciones que se ajustan a su formato de transmisión.
   - Microsoft Agent Governance Toolkit combina recibos con decisiones de políticas basadas en Cedar; consulta el Tutorial 33 de ese repositorio para ver un ejemplo integral.
   - Los paquetes de `protect-mcp` (npm) y `@veritasacta/verify` (npm) proporcionan una implementación basada en Node de la firma de recibos y la verificación sin conexión, diseñada para envolver cualquier servidor MCP con un registro de auditoría a prueba de manipulaciones, incluido un flujo de cofirma pendiente en el que una acción pausada emite un recibo de aprobación vinculado al resumen criptográfico de la acción (respaldado por WebAuthn en el flujo de escritorio), el mismo patrón de recibo de aprobación que el cuaderno de autorización humana anterior.
   - El SDK de Python **[nobulex](https://github.com/arian-gogani/nobulex)** Python (`pip install nobulex`) proporciona el mismo patrón de firma Ed25519 + JCS en Python, con integraciones para LangChain y CrewAI, incluidos vectores de prueba de validación cruzada publicados y una correspondencia de cumplimiento aportada mediante [PR de OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** proporciona una capa complementaria de aplicación de acciones exactas: recibos de aprobación verificables sin conexión, autoridad WebAuthn fijada o de quórum, consumo único en el límite del ejecutor y una ruta explícita para resultados indeterminados. Sus adaptadores de marcos de trabajo tratan el recibo como evidencia necesaria, no como prueba de que se produjo un efecto externo.

La decisión entre crear tu propia solución y usar una biblioteca refleja la decisión entre escribir tu propia biblioteca JWT y usar una probada: ambas opciones son razonables; la biblioteca ahorra tiempo y reduce la superficie de auditoría; el enfoque desde cero te obliga a entender cada primitiva. Esta lección enseña el enfoque desde cero para que tengas los fundamentos necesarios para cualquiera de las dos opciones.

## Comprobación de conocimientos

Comprueba lo que has aprendido antes de pasar al ejercicio práctico.

**1. Se firma un recibo con la clave privada Ed25519 del agente. El auditor solo tiene la clave pública. ¿Puede verificar el recibo sin conexión?**

<details>
<summary>Respuesta</summary>

Sí, la verificación criptográfica solo requiere la clave pública y los bytes firmados. Aun así, el
auditor debe obtener y fijar la clave pública aceptada de forma independiente del recibo.
No se requiere ninguna llamada de red una vez establecida esa configuración de confianza.
</details>

**2. Un atacante modifica el campo `policy_id` de un recibo para afirmar que se rigió por una política más permisiva. La firma se calculó sobre la carga útil original. ¿Qué ocurre durante la verificación?**

<details>
<summary>Respuesta</summary>

La verificación falla. La firma se calculó sobre los bytes canónicos de la carga útil original; modificar cualquier campo de la carga útil cambia esos bytes, lo que invalida la firma. El atacante necesitaría la clave privada para generar una nueva firma válida, pero no la tiene.
</details>

**3. ¿Por qué el recibo incluye un `tool_args_hash` y un `result_hash` en lugar de los argumentos y el resultado sin procesar?**

<details>
<summary>Respuesta</summary>

Por dos motivos. Primero, puede que haya que archivar o transmitir el recibo en entornos donde revelar el contenido sin procesar ((PII, datos empresariales)) sea un problema. El hash mantiene el recibo pequeño y el contenido privado; el auditor comprueba que el hash coincida con una copia del contenido real almacenada por separado. Segundo, los hashes tienen un tamaño fijo; un recibo con hashes tiene un tamaño acotado, independientemente del tamaño de las entradas y salidas.
</details>

**4. El campo `previous_receipt_hash` vincula cada recibo con su predecesor. Si un atacante elimina sigilosamente un recibo del medio de una cadena, ¿qué queda invalidado?**

<details>
<summary>Respuesta</summary>

Todos los recibos posteriores al eliminado. Sus campos `previous_receipt_hash` ya no coinciden con la cadena real (porque el recibo al que hacían referencia ya no existe o la cadena ahora apunta a otro predecesor). Para ocultar la eliminación, el atacante tendría que volver a firmar todos los recibos posteriores, lo que requiere la clave privada del emisor. Una nueva firma con cualquier otra clave no supera la verificación con la clave del emisor.
</details>

**5. Un recibo se verifica correctamente. ¿Eso demuestra que la acción del agente fue correcta, sólida o conforme con la política?**

<details>
<summary>Respuesta</summary>

No. Con una clave fijada y el contexto de la cadena, un recibo válido demuestra la atribución de la firma,
la integridad del contenido y el vínculo con el predecesor presentado. NO demuestra que la
acción fuera correcta o se ejecutara, que se evaluara la política, que la marca de tiempo sea
confiable ni que el conjunto de registros esté completo. Este es el límite más importante de la lección.
</details>

## Ejercicio práctico

Abre `code_samples/18-signed-receipts.ipynb` y completa las cuatro secciones:

1. **Sección 1**: Firma tu primer recibo y verifícalo.
2. **Sección 2**: Manipula el recibo y observa cómo falla la verificación.
3. **Sección 3**: Crea una cadena de tres recibos y verifica su integridad.
4. **Sección 4**: Aplica el patrón a un agente creado con Microsoft Agent Framework: envuelve una llamada a una herramienta en la firma de recibos y luego verifica el recibo de forma independiente.

**Reto adicional 1:** Amplía el esquema del recibo con un campo adicional de tu elección (por ejemplo, un ID de solicitud para el seguimiento), actualiza la lógica de firma canónica para incluirlo y confirma que el recibo siga pasando por la verificación sin cambios. Luego modifica el campo después de firmar y confirma que la verificación falle. Así entenderás cómo cada byte de la codificación canónica contribuye a la firma.

**Reto adicional 2:** Calcula el hash SHA-256 de dos de tus recibos juntos (concatenando sus bytes canónicos en un orden determinista) e incorpora el resumen resultante como un campo nuevo de un tercer recibo antes de firmarlo. Comprueba que los tres recibos sigan pasando por la verificación sin cambios. Acabas de crear una prueba de inclusión de un paso: cualquiera que tenga el tercer recibo puede demostrar que los dos primeros existían cuando se firmó, sin revelar su contenido. Este es el patrón que usan a gran escala los recibos con divulgación selectiva (compromisos de Merkle, RFC 6962).

## Conclusión

Los recibos criptográficos proporcionan a los agentes de IA un registro de auditoría que es:

- **Verificable de forma independiente con confianza fijada**: una parte con claves públicas aceptadas y bytes firmados puede verificarlo sin depender de un servicio.
- **A prueba de manipulaciones**: cualquier modificación invalida la firma.
- **Portátil**: un recibo es un pequeño archivo JSON; se puede archivar, transmitir y verificar en cualquier lugar.
- **Alineado con los estándares**: basado en Ed25519 (RFC 8032), JCS (RFC 8785)y SHA-256, todas primitivas de uso generalizado.

No sustituyen la validación de entradas, la aplicación de políticas, la admisión del ejecutor,
la evidencia de resultados, los controles de integridad ni la infraestructura de identidad. Son los fundamentos
de esas capas. En flujos de trabajo regulados o entre varias organizaciones, los recibos permiten comprobar de forma independiente declaraciones específicas del
emisor según la configuración de confianza propia del auditor.

La idea más importante: los recibos demuestran que una clave determinada firmó un contenido
determinado. Una marca de tiempo incluida es una afirmación del firmante, salvo que se atestigüe temporalmente por separado. Un
recibo no demuestra que su contenido sea verdadero, que se haya ejecutado una acción ni que el
conjunto de registros esté completo. Mantén claras estas distinciones.

## Lista de comprobación para producción

Cuando estés listo para pasar de esta lección a implementar agentes con recibos firmados en un entorno real:

- [ ] **Saca la clave de firma del portátil del desarrollador.** Usa Azure Key Vault, AWS KMS o un módulo de seguridad de hardware. La clave privada que firma tus recibos nunca debe estar en el control de código fuente ni en texto sin cifrar en las máquinas de la aplicación.
- [ ] **Establece la confianza en las claves del verificador.** Publica las claves mediante un JWK Set o un registro y haz que las partes que confían en ellas fijen la identidad del emisor aceptada, el conjunto de claves y la política de rotación fuera de los recibos individuales. Una clave incluida en línea por sí sola no es un ancla de confianza.
- [ ] **Ancla la cadena externamente.** Escribe periódicamente el hash de la cabeza más reciente de la cadena en un registro de transparencia (Sigstore Rekor, una autoridad de marca de tiempo RFC 3161 o un segundo sistema interno) para que una parte externa pueda confirmar «esta cadena existía en este momento».
- [ ] **Almacena los recibos de forma inmutable.** Almacenamiento de blobs de solo anexado (Azure Storage con políticas de inmutabilidad, AWS S3 Object Lock) impide que alguien con acceso interno reescriba el historial en la capa de almacenamiento.
- [ ] **Decide el periodo de retención.** Muchos regímenes de cumplimiento exigen conservar los datos durante varios años. Planifica el crecimiento de los recibos (cada recibo ocupa ~500 bytes; un agente que realiza 10 000 llamadas al día genera ~1,8 GB al año).
- [ ] **Documenta lo que los recibos no cubren.** Los recibos demuestran atribución, integridad y orden. Tu manual de procedimientos debe enumerar explícitamente qué controles adicionales (validación de entradas, aplicación de políticas, limitación de velocidad, infraestructura de identidad) acompañan a los recibos en tu postura de gobernanza.

### ¿Tienes más preguntas sobre cómo proteger agentes de IA?

Únete al [Discord de Microsoft Foundry](https://aka.ms/ai-agents/discord) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Más allá de esta lección

Esta lección abarca la firma de recibos individuales y las secuencias encadenadas por hashes. Las mismas primitivas se combinan para formar varios patrones más avanzados que podrías encontrar a medida que evoluciona tu postura de gobernanza:

- **Divulgación selectiva.** Cuando los campos de un recibo se comprometen de forma independiente (mediante un árbol de Merkle al estilo de RFC 6962), puedes revelar campos específicos a determinados auditores y demostrar que el resto no ha cambiado sin exponerlo. Es útil cuando el mismo recibo debe satisfacer tanto una auditoría exhaustiva (que requiere completitud) como las normativas de minimización de datos, como el RGPD, (que exigen que el auditor vea lo mínimo necesario).
- **Revocación de recibos.** Si una clave de firma queda comprometida, necesitas una forma de marcar como no confiables todos los recibos firmados por esa clave a partir de un momento determinado. Patrones estándar: claves de firma de corta duración más una lista de revocación publicada, o un registro de transparencia con entradas de revocación.
- **Bilaterales / recibos con firma dividida.** Algunas implementaciones dividen la carga útil firmada en partes anteriores a la ejecución (`authorization_*`) y posteriores a la ejecución (`result_*`) con firmas independientes, lo que resulta útil cuando la decisión de autorización y el resultado observado los producen actores distintos o en momentos diferentes. Este patrón se puede añadir al formato de recibo enseñado en esta lección.
- **Composición de cargas útiles.** Un recibo sella los bytes que incluyas `result_hash`. Las cargas útiles del mundo real suelen ser más complejas que el resultado de una única llamada a una herramienta: el razonamiento previo a la decisión (predicción del modelo, opciones consideradas, evidencia y su integridad, postura de riesgo, cadena de rendición de cuentas, resultado de la compuerta) pueden incluirse en la carga útil y quedar sellados por un único recibo. Así se mantiene mínimo el formato del recibo y se permite que los esquemas de carga útil evolucionen según cada ámbito.
- **Conformidad entre implementaciones.** Varias implementaciones independientes del mismo formato de recibo (Python, TypeScript, Rust, Go) se verifican entre sí con vectores de prueba compartidos. Si creas tu propia implementación, validarla con los vectores publicados confirma la compatibilidad del formato de transmisión.
- **Migración poscuántica.** Ed25519 se usa ampliamente hoy, pero no es resistente a la computación cuántica. Una `alg` etiqueta por sí sola no constituye una migración: un perfil debe definir la codificación de claves ML-DSA, los bytes canónicos firmados, la verificación, la política de las partes que confían, la resistencia a la degradación y la semántica de transición. Planifica y prueba una transición con doble firma frente a vectores compartidos antes de afirmar que existe compatibilidad.

## Recursos adicionales

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Borrador de Internet de la IETF: recibos de decisiones firmados para el control de acceso entre máquinas</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsable para Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritmo de firma digital de curva de Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: esquema de canonicalización JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: transparencia de certificados</a> (Construcción de árbol de Merkle usada por los recibos con divulgación selectiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: recibos de decisiones verificables sin conexión</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vectores de prueba de conformidad entre implementaciones</a> para el formato de recibo usado en esta lección (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentación de PyNaCl</a> (Ed25519 en Python)

## Lección anterior

[Creación de agentes de IA locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->