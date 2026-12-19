---
name: testing-course-samples
---
# Probando los ejemplos del curso

Valida que los cuadernos de las lecciones y los ejemplos de código se ejecuten contra una instancia activa de
Microsoft Foundry / Azure OpenAI. El repositorio incluye un ejecutor en
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) que
ejecuta cada cuaderno de Python sin interfaz gráfica e imprime una matriz de PASS/FAIL.

## Cuándo usarlo
- «Validar todos los cuadernos y / ejemplos con mi suscripción de Azure».
- «Probar el curso rápidamente después de actualizar paquetes o cambiar modelos».
- «¿Qué lecciones siguen pasando / fallando en vivo?»

No **usar** esto para la acción de GitHub AI Smoke Test (que valida *implementados*
alojados; consulta [`tests/README.md`](../../../tests/README.md)). Esta habilidad
ejecuta los cuadernos localmente.

## Requisitos previos (compruébalos primero)
Antes de iniciar Python o instalar dependencias, revisa el ejecutor y el
contenido de cada cuaderno que planees ejecutar. Usa `-List` para previsualizar la selección
sin iniciar Python. No ejecutes ramas de PR no revisadas ni clones manipulados
en un entorno con credenciales.

1. **Python 3.12+** con las dependencias del curso: `python -m pip install -r requirements.txt`
   además del ejecutor: `python -m pip install nbconvert ipykernel`.
2. **`.env` en la raíz del repositorio** (copia de [`.env.example`](../../../../../.env.example)) con al menos:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint del proyecto de Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — una implementación no obsoleta (p. ej., `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) y `AZURE_OPENAI_DEPLOYMENT`
     para las lecciones que llaman directamente a Azure OpenAI (Lección 06, 02-azure-openai, entrega 14/humano en el bucle).
3. **`az login`** completado: los ejemplos se autentican con `AzureCliCredential` (Entra ID, sin clave).
4. Comprueba que exista la implementación del modelo:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Ejecución de la validación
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
La ejecución falla de forma cerrada sin `-TrustSelectedNotebooks` y una selección
(`-Filter`, `-Only`, o `-All`). `-All` no se pueden combinar con filtros de selección.
Los filtros son selectores prácticos, no límites de seguridad; los comodines amplios pueden
incluir cuadernos recién agregados. Revisa el contenido seleccionado, no solo los nombres de archivo.

El reconocimiento de confianza no es **un entorno aislado**, una verificación de firma ni una garantía de que
un cuaderno sea seguro. El código del cuaderno se ejecuta con los privilegios de tu usuario y puede acceder a
archivos accesibles (incluidos `.env`), variables de entorno heredadas, recursos de red
y credenciales de Azure disponibles. Un cuaderno registrado o un árbol Git limpio
no establecen confianza. Un ejecutor modificado maliciosamente puede eliminar su propio control.
Usa un ejecutor de confianza y un aislamiento aplicado por separado, sin credenciales ni
montajes sensibles, si necesitas inspeccionar o ejecutar código realmente no confiable.

El script escribe copias ejecutadas, registros por cuaderno y `results.json` en
`$env:TEMP\aiab-nbval` y termina con el número de fallos.

Los fallos transitorios (límites de velocidad HTTP 429 de una suscripción compartida, algún
`AzureCliCredential` problema ocasional con el token o un tiempo de espera agotado) se reintentan automáticamente
(`-Retries`, 2 de forma predeterminada, con `-RetryDelaySeconds` retroceso exponencial, 20 de forma predeterminada). Si una
implementación del modelo recibe errores 429 con regularidad, comprueba la cuota GlobalStandard de
TPM (`az cognitiveservices usage list -l <region>`) — aumentar la capacidad de una sola
implementación no ayuda cuando la cuota de la *suscripción* está agotada.

## Interpretación de resultados
- `PASS` — el cuaderno se ejecutó de principio a fin sin errores en las celdas.
- `FAIL` — se muestra la primera `*Error` / `*Exception` línea; abre el
  `log_*.txt` correspondiente en el directorio de salida para ver el traceback completo.
- El fallo de un solo cuaderno está limitado por `-Timeout` (celda), así que una celda bloqueada de
  intervención humana se muestra como `StdinNotImplementedError` en lugar de quedarse bloqueada.

## Lecciones que necesitan recursos adicionales (que se espera que fallen sin ellos)
| Lección | Requisito adicional |
|--------|-------------------|
| 05 RAG agéntico | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, clave) — tiene una ruta alternativa en memoria |
| 11 MCP / GitHub | servidor MCP de GitHub + PAT |
| 13 memoria (cognee) | `cognee` configurado con un proveedor de modelos |
| 15 uso del navegador | Navegadores Playwright instalados (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 agente local | runtime de Foundry Local + un modelo Qwen descargado (en el dispositivo, sin nube) |
| `*-dotnet-*` cuadernos | kernel de .NET Interactive (excluidos de forma predeterminada; usa `-IncludeDotnet`) |

## Cómo informar de los resultados
Resume los resultados en una tabla de PASS/y FAIL agrupada por lección. Separa las regresiones reales
(de código/de los errores de configuración que hay que corregir) de las carencias del entorno (falta de Search/Foundry Local/PAT),
y cita el `log_*.txt` que falla en cada fallo real.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->