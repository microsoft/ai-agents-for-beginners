# AGENTS.md

## Descripción general del proyecto

Este repositorio contiene «AI Agents for Beginners», un curso educativo integral que enseña todo lo necesario para crear agentes de IA. El curso consta de 18 lecciones (numeradas del 00 al 18) que abarcan los fundamentos, los patrones de diseño, los marcos de trabajo, la implementación en producción, los agentes locales/en el dispositivo y la seguridad de los agentes de IA.

**Tecnologías clave:**
- Python 3.12+
- Cuadernos de Jupyter para el aprendizaje interactivo
- Marcos de trabajo de IA: Microsoft Agent Framework (MAF)
- Plataforma en la nube: Microsoft Foundry y Microsoft Foundry Agent Service

**Arquitectura:**
- Estructura basada en lecciones (Directorios del 00 al 18)
- Cada lección contiene: documentación README y ejemplos de código (cuadernos de Jupyter)e imágenes
- Compatibilidad con varios idiomas mediante un sistema de traducción automatizado
- Cuadernos de Python a lo largo de las lecciones, que usan principalmente Microsoft Agent Framework para los ejemplos en la nube, con excepciones específicas de proveedores y entornos de ejecución locales

## Comandos de configuración

### Requisitos previos
- Python 3.12 o superior
- Suscripción de Azure (para Microsoft Foundry)
- Azure CLI instalada y autenticada (`az login`)

### Configuración inicial

1. **Clona o bifurca el repositorio:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Crea y activa un entorno virtual de Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura las variables de entorno:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variables de entorno obligatorias

Para **Microsoft Foundry** (Obligatorias):
- `AZURE_AI_PROJECT_ENDPOINT` - Punto de conexión del proyecto de Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nombre de la implementación del modelo (por ejemplo, gpt-5-mini)

Para la integración **opcional de búsqueda de la lección 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) - Punto de conexión del servicio
- `AZURE_SEARCH_API_KEY` - Clave de consulta para un índice existente. El cuaderno de Python de la lección 05 usa datos en memoria.

Autenticación: ejecuta `az login` antes de ejecutar los cuadernos (usa `AzureCliCredential`).

## Flujo de trabajo de desarrollo

### Ejecución de cuadernos de Jupyter

Cada lección contiene varios cuadernos de Jupyter para distintos marcos de trabajo:

1. **Inicia Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Ve al directorio de una lección** (por ejemplo, `01-intro-to-ai-agents/code_samples/`)

3. **Abre y ejecuta los cuadernos:**
   - `*-python-agent-framework.ipynb` - Con Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Con Microsoft Agent Framework (.NET)

### Uso de Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Requiere una suscripción de Azure
- Usa `FoundryChatClient` para la API Responses del proyecto; `as_agent()` crea un agente en proceso, no un recurso del portal.
- Listo para producción, con observabilidad integrada
- Patrón de archivos: `*-python-agent-framework.ipynb`

## Instrucciones de prueba

Este es un repositorio educativo con código de ejemplo, no código de producción con pruebas automatizadas. Para verificar tu configuración y tus cambios:

### Pruebas manuales

1. **Prueba el entorno de Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Prueba la ejecución de los cuadernos:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifica las variables de entorno:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Ejecución de cuadernos individuales

Abre los cuadernos en Jupyter y ejecuta las celdas secuencialmente. Cada cuaderno es independiente e incluye:
- Instrucciones de importación
- Carga de configuración
- Implementaciones de ejemplo de agentes
- Resultados esperados en celdas Markdown

### Pruebas rápidas de agentes implementados

Para las lecciones en las que un agente se implementa como agente hospedado de Microsoft Foundry (01, 04, 05, 16), el repositorio incluye catálogos de pruebas rápidas en `tests/` que ejecuta el `.github/workflows/smoke-test.yml` flujo de trabajo mediante la acción [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Estas son una verificación ligera posterior a la implementación (¿se puede acceder al agente y cumple las expectativas básicas de las instrucciones?), que complementa el flujo de evaluación de las lecciones 10 y 16. Consulta [la/README.md](./tests/README.md) para ver la correspondencia entre los catálogos, las lecciones y los agentes. La lección 17 se ejecuta localmente con Foundry Local y no tiene un punto de conexión hospedado, por lo que se valida ejecutando directamente su cuaderno.

## Estilo de código

### Convenciones de Python

- **Versión de Python**: 3.12+
- **Estilo de código**: Sigue las convenciones estándar de Python PEP 8
- **Cuadernos**: Usa celdas Markdown claras para explicar los conceptos
- **Importaciones**: Agrupa las importaciones de la biblioteca estándar, de terceros y locales

### Convenciones para cuadernos de Jupyter

- Incluye celdas Markdown descriptivas antes de las celdas de código
- Añade ejemplos de resultados en los cuadernos como referencia
- Usa nombres de variables claros que correspondan con los conceptos de las lecciones
- Mantén un orden lineal de ejecución del cuaderno (celda 1 → 2 → 3...)

### Organización de archivos

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Compilación e implementación

### Compilación de la documentación

Este repositorio usa Markdown para la documentación:
- Archivos README.md en cada carpeta de lección
- README.md principal en la raíz del repositorio
- Sistema de traducción automatizado mediante GitHub Actions

### CI/Canalización de CD

Ubicado en `.github/workflows/`:

1. **co-op-translator.yml** - Traducción automática a más de 50 idiomas
2. **welcome-issue.yml** - Da la bienvenida a quienes crean nuevas incidencias
3. **welcome-pr.yml** - Da la bienvenida a quienes contribuyen con nuevas solicitudes de incorporación de cambios

### Implementación

Este es un repositorio educativo: no hay ningún proceso de implementación. Los usuarios pueden:
1. Bifurcar o clonar el repositorio
2. Ejecutar los cuadernos localmente o en GitHub Codespaces
3. Aprender modificando y experimentando con los ejemplos

## Directrices para solicitudes de incorporación de cambios

### Antes de enviar

1. **Prueba tus cambios:**
   - Ejecuta por completo los cuadernos afectados
   - Verifica que todas las celdas se ejecuten sin errores
   - Comprueba que los resultados sean adecuados

2. **Actualizaciones de documentación:**
   - Actualiza README.md si añades conceptos nuevos
   - Añade comentarios en los cuadernos para el código complejo
   - Asegúrate de que las celdas Markdown expliquen su propósito

3. **Cambios en los archivos:**
   - Evita confirmar archivos `.env` archivos (usa `.env.example`)
   - No confirmes `venv/` ni `__pycache__/` directorios
   - Conserva los resultados de los cuadernos cuando demuestren conceptos
   - Elimina los archivos temporales y los cuadernos de respaldo (`*-backup.ipynb`)

### Formato del título de la solicitud de incorporación de cambios

Usa títulos descriptivos:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Comprobaciones obligatorias

- Los cuadernos deben ejecutarse sin errores
- Los archivos README deben ser claros y precisos
- Sigue los patrones de código existentes en el repositorio
- Mantén la coherencia con las demás lecciones

## Notas adicionales

### Problemas comunes

1. **Incompatibilidad de versión de Python:**
   - Asegúrate de usar Python 3.12+
   - Es posible que algunos paquetes no funcionen con versiones anteriores
   - Usa `python3 -m venv` para especificar explícitamente la versión de Python

2. **Variables de entorno:**
   - Crea siempre `.env` a partir de `.env.example`
   - No confirmes `.env` archivo (está en `.gitignore`)
   - Inicia sesión con `az login` para la autenticación de Entra ID sin clave

3. **Conflictos entre paquetes:**
   - Usa un entorno virtual limpio
   - Instala desde `requirements.txt` en lugar de instalar paquetes individuales
   - Es posible que algunos cuadernos requieran paquetes adicionales mencionados en sus celdas Markdown

4. **Servicios de Azure:**
   - Los servicios de Azure AI requieren una suscripción activa
   - Algunas características son específicas de una región
   - Asegúrate de que la implementación del modelo de Azure OpenAI admita la API Responses

### Itinerario de aprendizaje

Progresión recomendada por las lecciones:
1. **00-course-setup** - Empieza aquí para configurar el entorno
2. **01-intro-to-ai-agents** - Comprende los fundamentos de los agentes de IA
3. **02-explore-agentic-frameworks** - Aprende sobre distintos marcos de trabajo
4. **03-agentic-design-patterns** - Patrones de diseño básicos
5. Continúa secuencialmente con las lecciones numeradas

### Selección de marcos de trabajo

Elige el marco de trabajo y el entorno de ejecución según tus objetivos:
- **La mayoría de los ejemplos en la nube con Python**: Microsoft Agent Framework (MAF) con `FoundryChatClient`; `as_agent()` crea un agente en proceso.
- **Excepciones**: Algunos ejemplos llaman directamente a Azure OpenAI y la lección 17 usa Foundry Local. Consulta el archivo README de la lección para conocer sus requisitos previos.
- **Los agentes de instrucciones del lado del servidor** requieren una llamada explícita para crear una versión del agente. Hospedar código del marco de trabajo es un paso de implementación independiente; consulta las lecciones 02 y 16.

### Obtener ayuda

- Únete a [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Consulta los archivos README de las lecciones para obtener instrucciones específicas
- Consulta el archivo [README.md](./README.md) principal para ver una descripción general del curso
- Consulta [Configuración del curso](./00-course-setup/README.md) para obtener instrucciones detalladas de configuración

### Contribuciones

Este es un proyecto educativo abierto. Agradecemos las contribuciones:
- Mejorar los ejemplos de código
- Corregir errores tipográficos o equivocaciones
- Añadir comentarios aclaratorios
- Sugerir temas para nuevas lecciones
- Traducir a otros idiomas

Consulta [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) para ver las necesidades actuales.

## Contexto específico del proyecto

### Compatibilidad con varios idiomas

Este repositorio usa un sistema de traducción automatizado:
- Compatibilidad con más de 50 idiomas
- Traducciones en directorios `/translations/<lang-code>/` directorios
- Un flujo de trabajo de GitHub Actions gestiona las actualizaciones de traducción
- Los archivos de origen están en inglés en la raíz del repositorio

### Estructura de las lecciones

Cada lección sigue un patrón uniforme:
1. Miniatura de vídeo con enlace
2. Contenido escrito de la lección (README.md)
3. Ejemplos de código en varios marcos de trabajo
4. Objetivos de aprendizaje y requisitos previos
5. Enlaces a recursos de aprendizaje adicionales

### Nomenclatura de los ejemplos de código

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lección 1, MAF con Python
- `14-sequential.ipynb` - Lección 14, patrones avanzados de MAF
- `16-python-agent-framework.ipynb` - Lección 16, agente de atención al cliente para producción
- `17-local-agent-foundry-local.ipynb` - Lección 17, agente local con Foundry Local + Qwen

### Directorios especiales

- `translated_images/` - Imágenes localizadas para las traducciones
- `images/` - Imágenes originales para el contenido en inglés
- `.devcontainer/` - Configuración del contenedor de desarrollo de VS Code
- `.github/` - Flujos de trabajo y plantillas de GitHub Actions

### Dependencias

Paquetes clave de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integraciones del curso
- `azure-ai-projects` - Proyectos de Microsoft Foundry y versiones de agentes
- `azure-identity` - Autenticación de Azure (AzureCliCredential)
- `azure-search-documents` - Integración con Azure AI Search
- `mcp[cli]` - Compatibilidad con Model Context Protocol

Los clientes A2A remotos opcionales usan `agent-framework-a2a` y `a2a-sdk`, fijados por separado en `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->