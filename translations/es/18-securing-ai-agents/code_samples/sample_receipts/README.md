# Archivos de recibos de ejemplo

Cuatro archivos de recibos pre生成ados para inspeccionarlos sin ejecutar el cuaderno.

| Archivo | Qué es |
|---|---|
| `01_valid_receipt.json` | Un recibo firmado válido para una llamada a `lookup_flights` la herramienta. La verificación devuelve True. |
| `02_tampered_receipt.json` | El mismo recibo con un campo modificado después de firmarlo. La verificación devuelve False. |
| `03_chain_three_receipts.json` | Una cadena de tres recibos válidos (búsqueda, retención, reserva) con `previous_receipt_hash` cada uno vinculado al anterior. |
| `04_resigned_receipt.json` | El mismo recibo manipulado y luego vuelto a firmar por un atacante, con la clave pública del atacante incrustada. Se verifica con la clave incluida. Falla con la clave del emisor. |

Los archivos de ejemplo firman directamente los bytes canónicos JCS de la carga útil con Ed25519.
SHA-256 se sigue usando para los resúmenes de contenido y los vínculos de la cadena de recibos, pero no como un
prehash adicional antes de firmar.

## Verificación de los ejemplos

En `18-signed-receipts.ipynb`, ejecuta primero Setup y las secciones 1 a 3.
La sección 3 define `verify_chain`; las secciones 1 y 2 por sí solas no bastan.
Luego ejecuta el siguiente bloque en una celda nueva, con el directorio de trabajo del cuaderno
configurado en `18-securing-ai-agents/code_samples`. Las rutas a los archivos de ejemplo que aparecen abajo son relativas
a ese directorio.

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

### Comprobar el ejemplo sin Jupyter

Desde la raíz del repositorio, instala las dependencias de la lección y ejecuta:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Estas pruebas ejecutan los ejemplos de Python del cuaderno y el bloque exacto del README
anterior. También comprueban que los verificadores rechacen la manipulación y las claves no fijadas. Las pruebas omiten la celda de
configuración del `%pip` cuaderno porque las dependencias
se instalan por separado. No modifican el cuaderno ni los archivos de ejemplo.

## Cómo se generaron

Los archivos de ejemplo usan la misma ruta de código que el cuaderno, con una única clave de firma fija
y marcas de tiempo fijas para que los bytes sean reproducibles. Para regenerarlos:

```bash
python3 generate_fixtures.py
```

(El script está en `generate_fixtures.py` en este directorio.)

`../test_signed_receipts.py` comprueba todo esto automáticamente: ejecuta el código del
cuaderno, verifica estos cuatro archivos de ejemplo con
`verify_receipt` y `verify_chain`, y confirma que al regenerar los
archivos de ejemplo se obtienen bytes idénticos. Desde `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Qué aprenden los estudiantes al inspeccionar JSON sin procesar

Leer el formato sin procesar del recibo ayuda a entender aspectos que las celdas del cuaderno
no siempre muestran. Al echar un vistazo al JSON, los estudiantes suelen notar:

1. La firma es una cadena opaca en base64url, pero todos los demás campos son JSON
   legible. La firma no cifra el contenido; da fe de él.
2. La `public_key` está incrustada en el recibo, lo que hace que el archivo sea
   autocontenido, pero no es con lo que lo verifica un auditor. Compara
   `02_tampered_receipt.json` con `04_resigned_receipt.json`: ambos fueron
   alterados después de firmarlos, pero el segundo se volvió a firmar con la
   clave propia del atacante, así que se verifica con la clave que lleva. La clave incrustada
   indica que el archivo es coherente internamente. Solo una clave obtenida
   por otro medio te indica quién lo emitió.
3. Modificar un solo carácter de cualquier campo fuera de `signature`, y luego
   comparar de nuevo este archivo con `02_tampered_receipt.json`hace que el
   mecanismo a nivel de bytes resulte tangible.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->