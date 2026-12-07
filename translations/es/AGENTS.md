# AGENTS.md

## Descripción general del proyecto

Este repositorio contiene «AI Agents for Beginners», un curso educativo integral que enseña todo lo necesario para crear agentes de IA. El curso consta de 18 lecciones (numeradas del 00 al 18) que abarcan fundamentos, patrones de diseño, frameworks, despliegue en producción, agentes locales/en el dispositivo y seguridad de agentes de IA.

**Tecnologías principales:**
- Python 3.12 o superior
- Jupyter Notebooks para el aprendizaje interactivo
- Frameworks de IA: Microsoft Agent Framework (MAF)
- Plataforma en la nube: Microsoft Foundry y Microsoft Foundry Agent Service

**Arquitectura:**
- Estructura basada en lecciones (directorios del 00 al 18)
- Cada lección contiene: documentación README, ejemplos de código (notebooks de Jupyter)e imágenes
- Compatibilidad con varios idiomas mediante un sistema de traducción automatizado
- Notebooks de Python en las lecciones, que utilizan principalmente Microsoft Agent Framework para los ejemplos en la nube, con excepciones específicas de proveedores y entornos de ejecución locales

## Comandos de configuración

### Requisitos previos
- Python 3.12 o superior
- Suscripción de Azure (para Microsoft Foundry)
- Azure CLI instalado y autenticado (`az login`)

### Configuración inicial

1. **Clonar el repositorio o crear una bifurcación:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Crear y activar un entorno virtual de Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar las variables de entorno:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variables de entorno obligatorias

Para **Microsoft Foundry** (Obligatorio):
- `AZURE_AI_PROJECT_ENDPOINT` - Punto de conexión del proyecto de Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nombre de la implementación del modelo (p. ej., gpt-5-mini)

Para la **integración de búsqueda opcional de la lección 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Punto de conexión del servicio Foundry IQ (Azure AI Search) correspondiente
- `AZURE_SEARCH_API_KEY` - Clave de consulta para un índice existente. El notebook de Python de la lección 05 utiliza datos en memoria.

Autenticación: ejecuta `az login` antes de ejecutar los notebooks (utiliza `AzureCliCredential`).

## Flujo de trabajo de desarrollo

### Ejecución de notebooks de Jupyter

Cada lección contiene varios notebooks de Jupyter para diferentes frameworks:

1. **Iniciar Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Ir al directorio de una lección** (p. ej., `01-intro-to-ai-agents/code_samples/`)

3. **Abrir y ejecutar notebooks:**
   - `*-python-agent-framework.ipynb` - Utiliza Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Utiliza Microsoft Agent Framework (.NET)

### Trabajo con Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Requiere una suscripción de Azure
- Utiliza `FoundryChatClient` para la API Responses del proyecto; `as_agent()` crea un agente en proceso, no un recurso del portal.
- Listo para producción con observabilidad integrada
- Patrón de archivos: `*-python-agent-framework.ipynb`

## Instrucciones de prueba

Este es un repositorio educativo con código de ejemplo, no código de producción con pruebas automatizadas. Para verificar la configuración y los cambios:

### Pruebas manuales

1. **Probar el entorno de Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Probar la ejecución de notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verificar las variables de entorno:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Ejecución de notebooks individuales

Abre los notebooks en Jupyter y ejecuta las celdas secuencialmente. Cada notebook es independiente e incluye:
- Instrucciones de importación
- Carga de la configuración
- Ejemplos de implementaciones de agentes
- Resultados esperados en celdas de Markdown

### Pruebas básicas de agentes desplegados

Para las lecciones en las que se despliega un agente como agente alojado de Microsoft Foundry (01, 04, 05, 16), el repositorio incluye catálogos de pruebas básicas en `tests/` que ejecuta el flujo de trabajo `.github/workflows/smoke-test.yml` mediante la acción [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Estas pruebas son una comprobación ligera posterior al despliegue (¿se puede acceder al agente y cumple las expectativas básicas de las instrucciones?), que complementa el proceso de evaluación de las lecciones 10 y 16. Consulta [tests/README.md](./tests/README.md) para ver la correspondencia entre catálogos, lecciones y agentes. La lección 17 se ejecuta localmente con Foundry Local y no tiene un punto de conexión alojado, por lo que se valida ejecutando directamente su notebook.

## Estilo de código

### Convenciones de Python

- **Versión de Python**: 3.12+
- **Estilo de código**: Seguir las convenciones estándar de Python PEP 8
- **Notebooks**: Usar celdas de Markdown claras para explicar los conceptos
- **Importaciones**: Agrupar las importaciones por biblioteca estándar, terceros y locales

### Convenciones para notebooks de Jupyter

- Incluir celdas descriptivas de Markdown antes de las celdas de código
- Añadir ejemplos de resultados en los notebooks como referencia
- Usar nombres de variables claros que se correspondan con los conceptos de la lección
- Mantener un orden de ejecución lineal en los notebooks (celda 1 → 2 → 3...)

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

## Compilación y despliegue

### Generación de la documentación

Este repositorio utiliza Markdown para la documentación:
- Archivos README.md en la carpeta de cada lección
- README.md principal en la raíz del repositorio
- Sistema de traducción automatizado mediante GitHub Actions

### CI/Proceso de CD

Ubicado en `.github/workflows/`:

1. **co-op-translator.yml** - Traducción automática a más de 50 idiomas
2. **welcome-issue.yml** - Da la bienvenida a quienes crean sus primeras incidencias
3. **welcome-pr.yml** - Da la bienvenida a quienes contribuyen con sus primeras solicitudes de extracción

### Despliegue

Este es un repositorio educativo, sin proceso de despliegue. Los usuarios:
1. Crean una bifurcación o clonan el repositorio
2. Ejecutan los notebooks localmente o en GitHub Codespaces
3. Aprenden modificando y experimentando con los ejemplos

## Directrices para solicitudes de extracción

### Antes de enviar

1. **Probar los cambios:**
   - Ejecutar por completo los notebooks afectados
   - Verificar que todas las celdas se ejecuten sin errores
   - Comprobar que los resultados sean adecuados

2. **Actualizaciones de documentación:**
   - Actualizar README.md si se añaden conceptos nuevos
   - Añadir comentarios en los notebooks para el código complejo
   - Asegurarse de que las celdas de Markdown expliquen el propósito

3. **Cambios en archivos:**
   - Evitar incluir en los commits archivos `.env` de este tipo (usar `.env.example`)
   - No incluir en los commits directorios `venv/` ni `__pycache__/` de este tipo
   - Conservar los resultados de los notebooks cuando demuestren conceptos
   - Eliminar los archivos temporales y las copias de seguridad de los notebooks (`*-backup.ipynb`)

### Formato del título de la solicitud de extracción

Usa títulos descriptivos:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Comprobaciones obligatorias

- Los notebooks deben ejecutarse sin errores
- Los archivos README deben ser claros y precisos
- Seguir los patrones de código existentes en el repositorio
- Mantener la coherencia con las demás lecciones

## Notas adicionales

### Problemas frecuentes

1. **Versión de Python incompatible:**
   - Asegurarse de usar Python 3.12 o superior
   - Es posible que algunos paquetes no funcionen con versiones anteriores
   - Usar `python3 -m venv` para especificar explícitamente la versión de Python

2. **Variables de entorno:**
   - Crear siempre `.env` a partir de `.env.example`
   - No incluir el archivo `.env` en los commits (está en `.gitignore`)
   - Iniciar sesión con `az login` para la autenticación de Entra ID sin claves

3. **Conflictos entre paquetes:**
   - Usar un entorno virtual nuevo
   - Instalar desde `requirements.txt` en lugar de instalar paquetes individuales
   - Algunos notebooks pueden requerir paquetes adicionales mencionados en sus celdas de Markdown

4. **Servicios de Azure:**
   - Los servicios de Azure AI requieren una suscripción activa
   - Algunas funciones son específicas de determinadas regiones
   - Asegurarse de que la implementación del modelo de Azure OpenAI admita la API Responses

### Ruta de aprendizaje

Progresión recomendada por las lecciones:
1. **00-course-setup** - Empieza aquí para configurar el entorno
2. **01-intro-to-ai-agents** - Comprende los fundamentos de los agentes de IA
3. **02-explore-agentic-frameworks** - Aprende sobre diferentes frameworks
4. **03-agentic-design-patterns** - Patrones de diseño fundamentales
5. Continúa con las lecciones numeradas en orden secuencial

### Selección del framework

Elige el framework y el entorno de ejecución según tus objetivos:
- **La mayoría de los ejemplos de Python en la nube**: Microsoft Agent Framework (MAF) con `FoundryChatClient`; `as_agent()` crea un agente en proceso.
- **Excepciones**: Algunos ejemplos llaman directamente a Azure OpenAI y la lección 17 utiliza Foundry Local. Consulta el README de la lección para conocer sus requisitos previos.
- **Agentes de instrucciones del lado del servidor** requieren una llamada explícita para crear una versión del agente. Alojar el código del framework es un paso de despliegue independiente; consulta las lecciones 02 y 16.

### Obtener ayuda

- Únete a [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Consulta los archivos README de las lecciones para obtener orientación específica
- Consulta el [README.md](./README.md) principal para obtener una descripción general del curso
- Consulta [Configuración del curso](./00-course-setup/README.md) para obtener instrucciones detalladas de configuración

### Contribuciones

Este es un proyecto educativo abierto. Se aceptan contribuciones para:
- Mejorar los ejemplos de código
- Corregir erratas o errores
- Añadir comentarios aclaratorios
- Sugerir temas para nuevas lecciones
- Traducir a otros idiomas

Consulta [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) para conocer las necesidades actuales.

## Contexto específico del proyecto

### Compatibilidad con varios idiomas

Este repositorio utiliza un sistema de traducción automatizado:
- Admite más de 50 idiomas
- Traducciones en los directorios `/translations/<lang-code>/` correspondientes
- Un flujo de trabajo de GitHub Actions gestiona las actualizaciones de las traducciones
- Los archivos fuente están en inglés en la raíz del repositorio

### Estructura de las lecciones

Cada lección sigue un patrón uniforme:
1. Miniatura de vídeo con enlace
2. Contenido escrito de la lección (README.md)
3. Ejemplos de código en varios frameworks
4. Objetivos de aprendizaje y requisitos previos
5. Enlaces a recursos de aprendizaje adicionales

### Nomenclatura de los ejemplos de código

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lección 1, MAF Python
- `14-sequential.ipynb` - Lección 14, patrones avanzados de MAF
- `16-python-agent-framework.ipynb` - Lección 16, agente de atención al cliente para producción
- `17-local-agent-foundry-local.ipynb` - Lección 17, agente local con Foundry Local + Qwen

### Directorios especiales

- `translated_images/` - Imágenes localizadas para las traducciones
- `images/` - Imágenes originales para el contenido en inglés
- `.devcontainer/` - Configuración del contenedor de desarrollo de VS Code
- `.github/` - Flujos de trabajo y plantillas de GitHub Actions

### Dependencias

Paquetes principales de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integraciones del curso
- `azure-ai-projects` - Proyectos y versiones de agentes de Microsoft Foundry
- `azure-identity` - Autenticación de Azure (AzureCliCredential)
- `azure-search-documents` - Integración de Azure AI Search
- `mcp[cli]` - Compatibilidad con Model Context Protocol

Los clientes A2A remotos opcionales utilizan `agent-framework-a2a` y `a2a-sdk`, con versiones fijadas por separado en `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->