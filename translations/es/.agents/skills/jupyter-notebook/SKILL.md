---
name: jupyter-notebook
---
# Habilidad para cuadernos de Jupyter

Cree cuadernos de Jupyter limpios y reproducibles para dos modos principales:

- Experimentos y análisis exploratorio
- Tutoriales y guías didácticas

Prefiera las plantillas incluidas y el script auxiliar para mantener una estructura coherente y evitar errores de JSON.

## Cuándo usarla
- Cree un `.ipynb` cuaderno desde cero.
- Convierta notas o scripts preliminares en un cuaderno estructurado.
- Refactorice un cuaderno existente para que sea más reproducible y fácil de explorar.
- Cree experimentos o tutoriales que otras personas leerán o volverán a ejecutar.

## Árbol de decisión
- Si la solicitud es exploratoria, analítica o basada en hipótesis, elija `experiment`.
- Si la solicitud es instructiva, paso a paso o específica para una audiencia, elija `tutorial`.
- Si edita un cuaderno existente, trátelo como una refactorización: conserve la intención y mejore la estructura.

## Ruta de la habilidad (configurar una vez)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Las habilidades con ámbito de usuario se instalan en `$CODEX_HOME/skills` (predeterminado: `~/.codex/skills`).

## Flujo de trabajo
1. Defina la intención.
Identifique el tipo de cuaderno: `experiment` o `tutorial`.
Defina el objetivo, la audiencia y cómo se ve «terminado».

2. Cree el esqueleto a partir de la plantilla.
Use el script auxiliar para evitar crear manualmente JSON sin procesar.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Complete el cuaderno con pasos pequeños y ejecutables.
Mantenga cada celda de código centrada en un solo paso.
Añada celdas Markdown breves que expliquen el propósito y el resultado esperado.
Evite resultados grandes y ruidosos cuando basta con un breve resumen.

4. Aplique el patrón adecuado.
Para los experimentos, siga `references/experiment-patterns.md`.
Para los tutoriales, siga `references/tutorial-patterns.md`.

5. Edite de forma segura al trabajar con cuadernos existentes.
Conserve la estructura del cuaderno; evite reordenar celdas, salvo que mejore la secuencia de principio a fin.
Prefiera las ediciones específicas en lugar de las reescrituras completas.
Si debe editar el JSON sin procesar, revise `references/notebook-structure.md` primero.

6. Valide el resultado.
Ejecute el cuaderno de principio a fin cuando el entorno lo permita.
Si no es posible ejecutarlo, indíquelo explícitamente y señale cómo validarlo localmente.
Use la lista de verificación final en `references/quality-checklist.md`.

## Plantillas y script auxiliar
- Las plantillas se encuentran en `assets/experiment-template.ipynb` y `assets/tutorial-template.ipynb`.
- El script auxiliar carga una plantilla, actualiza la celda del título y escribe un cuaderno.

Ruta del script:
- `$JUPYTER_NOTEBOOK_CLI` (predeterminado instalado: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Convenciones para archivos temporales y de salida
- Use `tmp/jupyter-notebook/` para archivos intermedios; elimínelos al terminar.
- Escriba los artefactos finales en `output/jupyter-notebook/` al trabajar en este repositorio.
- Use nombres de archivo estables y descriptivos (por ejemplo, `ablation-temperature.ipynb`).

## Dependencias (instálelos solo cuando sea necesario)
Prefiera `uv` para la gestión de dependencias.

Paquetes opcionales de Python para ejecutar cuadernos localmente:

```bash
uv pip install jupyterlab ipykernel
```

El script de creación de estructura incluido solo usa la biblioteca estándar de Python y no requiere dependencias adicionales.

## Entorno
No se requieren variables de entorno.

## Mapa de referencias
- `references/experiment-patterns.md`: estructura y heurísticas de experimentos.
- `references/tutorial-patterns.md`: estructura de tutoriales y flujo didáctico.
- `references/notebook-structure.md`: formato JSON de cuadernos y reglas de edición segura.
- `references/quality-checklist.md`: lista de verificación de validación final.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->