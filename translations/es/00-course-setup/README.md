# Configuración del curso

## Introducción

En esta lección se explica cómo ejecutar los ejemplos de código de este curso.

## Únete a otros estudiantes y obtén ayuda

Antes de empezar a clonar tu repositorio, únete al [canal de Discord de AI Agents For Beginners](https://aka.ms/ai-agents/discord) para obtener ayuda con la configuración, resolver dudas sobre el curso o conectar con otros estudiantes.

## Clona o bifurca este repositorio

Para empezar, clona o bifurca el repositorio de GitHub. Así crearás tu propia versión del material del curso para ejecutar, probar y modificar el código!

Puedes hacerlo haciendo clic en el enlace para <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">bifurcar el repositorio</a>

Ahora deberías tener tu propia bifurcación de este curso en el siguiente enlace:

![Repositorio bifurcado](../../../translated_images/es/forked-repo.33f27ca1901baa6a.webp)

### Clonación superficial (recomendada para el taller / Codespaces)

  >El repositorio completo puede ser grande (~3 GB) si descargas todo el historial y todos los archivos. Si solo vas a asistir al taller o necesitas unas pocas carpetas de lecciones, una clonación superficial (o dispersa) descarga mucho menos.

#### Clonación superficial rápida: historial mínimo, todos los archivos

Sustituye `<your-username>` en los comandos siguientes por la URL de tu bifurcación (o por la URL del repositorio original, si lo prefieres).

Para clonar solo el historial de la confirmación más reciente (descarga pequeña):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Para clonar una rama específica:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clonación (dispersa) parcial: blobs mínimos y solo las carpetas seleccionadas

Esto utiliza clonación parcial y sparse-checkout (requiere Git 2.25 o posterior; se recomienda una versión moderna de Git con compatibilidad para clonación parcial):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Entra en la carpeta del repositorio:

```bash
cd ai-agents-for-beginners
```

Luego, especifica qué carpetas quieres (el ejemplo siguiente muestra dos carpetas):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Después de clonar y verificar los archivos, si solo necesitas los archivos y quieres liberar espacio (sin historial de git), elimina los metadatos del repositorio (💀irreversible: perderás toda la funcionalidad de Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Usar GitHub Codespaces (recomendado para evitar grandes descargas locales)

- Crea un Codespace nuevo para este repositorio mediante la [interfaz de GitHub](https://github.com/codespaces).  

- En la terminal del Codespace recién creado, ejecuta uno de los comandos de clonación superficial o/dispersa anteriores para incorporar al espacio de trabajo de Codespaces solo las carpetas de lecciones que necesites.
- Opcional: después de clonar dentro de Codespaces, elimina .git para recuperar espacio adicional (consulta los comandos de eliminación anteriores).
- Nota: si prefieres abrir el repositorio directamente en Codespaces (sin una clonación adicional), ten en cuenta que Codespaces configurará el entorno devcontainer y podría aprovisionar más recursos de los necesarios.

#### Consejos

- Sustituye siempre la URL de clonación por la de tu bifurcación si quieres editar y/confirmar cambios.
- Si más adelante necesitas más historial o archivos, puedes descargarlos o ajustar sparse-checkout para incluir carpetas adicionales.

## Ejecución del código

Este curso ofrece una serie de cuadernos de Jupyter que puedes ejecutar para adquirir experiencia práctica creando agentes de IA.

Los cuadernos de Foundry utilizan **Microsoft Agent Framework (MAF)**. `FoundryChatClient` envía solicitudes a la **Responses API de tu proyecto de Foundry**. El agente y sus herramientas de Python se ejecutan en el kernel; llamar a `as_agent()` no publica un agente hospedado.

Las instrucciones siguientes se aplican a los cuadernos `*-python-agent-framework.ipynb` . Los demás ejemplos de Python, incluidos los cuadernos independientes de Azure OpenAI y de modelos locales, tienen sus propios requisitos previos.

## Requisitos

- Python 3.12 o posterior
  - **NOTA**: Si no tienes instalado Python 3.12, asegúrate de instalarlo. Luego, crea tu entorno virtual con python3.12 para asegurarte de que se instalen las versiones correctas del archivo requirements.txt.
  
    >Ejemplo

    Crea el directorio del entorno virtual de Python:

    ```bash
    python -m venv venv
    ```

    Luego, activa el entorno virtual de:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 o posterior: para los ejemplos de código que utilizan .NET, asegúrate de instalar el [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o una versión posterior. Luego, comprueba la versión instalada del SDK de .NET:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necesario para la autenticación. Instálalo desde [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Suscripción de Azure** — Para acceder a Microsoft Foundry y Microsoft Foundry Agent Service.
- **Proyecto de Microsoft Foundry** — Un proyecto con un modelo implementado (p. ej., `gpt-5-mini`). Consulta [el paso 1](#step-1-create-a-microsoft-foundry-project) a continuación.

Hemos incluido un `requirements.txt` archivo en la raíz de este repositorio que contiene todos los paquetes de Python necesarios para ejecutar los ejemplos de código.

Puedes instalarlos ejecutando el siguiente comando en la terminal, desde la raíz del repositorio:

```bash
pip install -r requirements.txt
```

Recomendamos crear un entorno virtual de Python para evitar conflictos y problemas.

## Configuración de VSCode

Asegúrate de usar la versión correcta de Python en VSCode.

![imagen](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurar Microsoft Foundry y Microsoft Foundry Agent Service

### Paso 1: crear un proyecto de Microsoft Foundry

Necesitas un **proyecto** de Microsoft Foundry con un modelo implementado para ejecutar los cuadernos. Si ya tienes acceso a uno, ve directamente al paso 2. De lo contrario, crea el proyecto en la experiencia actual de Microsoft Foundry; no se requiere un hub.

1. Ve a [ai.azure.com](https://ai.azure.com) e inicia sesión con tu cuenta de Azure.
2. Selecciona **Crear proyecto** y sigue las indicaciones para crear el proyecto.
3. En el proyecto, ve a **Crear** → **Modelos**, selecciona un modelo compatible e impleméntalo.

### Paso 2: recuperar el punto de conexión del proyecto y el nombre de la implementación del modelo

Desde tu proyecto en el portal de Microsoft Foundry:

- **Punto de conexión del proyecto** — Ve a la página **Información general** y copia la URL del punto de conexión.

![Cadena de conexión del proyecto](../../../translated_images/es/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nombre de la implementación del modelo** — Ve a **Crear** → **Modelos**, selecciona el modelo implementado y anota su nombre de implementación.

### Paso 3: iniciar sesión en Azure con `az login`

Ejecuta `az login` en una terminal **en el equipo o en el Codespace que ejecuta tu kernel de Jupyter**. Elige la suscripción que contiene el proyecto del paso 1.

#### Cuentas personales de Microsoft

Una cuenta personal de Microsoft (como `@hotmail.com` o `@outlook.com`) con una suscripción gratuita o de pago por uso de Azure puede utilizar estos cuadernos. No **es** necesario tener una cuenta profesional o educativa ni un nuevo inquilino. Tu suscripción ya está asociada a un inquilino de Microsoft Entra, a menudo llamado **Directorio predeterminado**. Aun así, necesitas una implementación de modelo disponible y cuota; las llamadas al modelo pueden generar cargos.

En el portal de Azure, cambia al directorio que contiene tu suscripción y copia el **Id. de inquilino de Microsoft Entra ID → Información general**. Si la CLI ya tiene seleccionada la suscripción correcta, `az account show --query tenantId -o tsv` devuelve el mismo ID. Sustituye los marcadores de posición de abajo (incluidos los corchetes angulares):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **¿Por qué? `az login`?** Estos cuadernos utilizan `AzureCliCredential` por lo que usan la identidad de la CLI que elegiste, no otra cuenta almacenada en caché por tu editor. No se necesita una clave de API del modelo. Normalmente, no **es** necesario pasar `--scope`: el SDK solicita un token para el servicio. Si la CLI te pide explícitamente que vuelvas a iniciar sesión para la audiencia de Foundry, usa `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Conserva el prefijo `https://` .

#### Conceder acceso al proyecto al estudiante

Para ejecutar estos cuadernos con una implementación existente, utiliza **Foundry User** (anteriormente **Azure AI User**) en el **proyecto de Foundry**, o permisos equivalentes del plano de datos heredados de su recurso principal. Este rol permite realizar inferencias en el proyecto y crear agentes. El permiso para ver o administrar el recurso de Azure no concede por sí solo acceso al plano de datos. Crear un proyecto e implementar un modelo en el paso 1 son tareas administrativas independientes.

En la sección **Control de acceso (IAM)**, del proyecto, comprueba el acceso del estudiante antes de agregar un rol. Si es necesario, pide a alguien que tenga permiso para asignar roles en ese ámbito (por ejemplo, a un **propietario** de ese recurso) que ejecute el siguiente comando. Usa el **Id. de objeto de usuario del estudiante en el inquilino del proyecto**, no su correo electrónico, Id. de inquilino ni Id. de suscripción. El estudiante puede obtenerlo después de iniciar sesión con `az ad signed-in-user show --query id -o tsv`. Copia el **Id. del recurso** (completo de Azure del proyecto, que termina en `/accounts/<account>/projects/<project>`) en las propiedades del portal; no es **el** punto de conexión HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Este es el Id. de rol estable recomendado en [Microsoft Learn: control de acceso basado en roles para Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Espera unos minutos para que se aplique una nueva asignación.

### Paso 4: crear el archivo `.env` File

Copia el archivo de ejemplo:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Abre `.env` y rellena estos dos valores:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Dónde encontrarla |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal de Foundry → tu proyecto → **Información general** página |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal de Foundry → **Crear** → **Modelos** → nombre de implementación del modelo implementado |
| `AZURE_TENANT_ID` (opcional) | Establécelo en el Id. de inquilino del paso 3 para dirigir las solicitudes de token al directorio del proyecto. Déjalo sin establecer para usar el directorio activo de la CLI. |

Eso es todo para la mayoría de las lecciones! Los cuadernos se autenticarán automáticamente mediante tu sesión de `az login` .

### Paso 5: instalar las dependencias de Python

```bash
pip install -r requirements.txt
```

Ejecuta esto dentro del entorno virtual que creaste antes y, luego, selecciona ese entorno como kernel de Jupyter del cuaderno.

### Verificar la configuración

- [ ] Ejecuta `az account show` en el entorno del kernel. Comprueba `tenantId` y la suscripción `id` con el directorio y la suscripción que aparecen para el proyecto de Foundry en el portal de Azure.
- [ ] Ejecuta `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Una marca de tiempo significa que Entra emitió un token de Foundry; la consulta evita mostrar el token. Esto no **prueba** los permisos del proyecto.
- [ ] Abre el recurso de Foundry y el proyecto de esa suscripción. Compara su **Información general → Punto de conexión del proyecto** con `AZURE_AI_PROJECT_ENDPOINT` en tu `.env`, incluido el nombre de host de la cuenta y `/api/projects/<project-name>`. Comprueba el nombre de implementación en ese mismo proyecto. La URL por sí sola no identifica la suscripción ni el inquilino.
- [ ] Después de `az login`, `az account set` o de una `.env` edición, reinicia el kernel de Jupyter y ejecuta el cuaderno desde la primera celda. La comprobación preliminar valida la configuración y la obtención del token; la primera ejecución del agente comprueba el acceso al servicio. No compartas tokens ni datos de cuenta sin censurar cuando pidas ayuda.

## Configuración opcional: Foundry IQ (Azure AI Search; lecciones 5 y 16)

Las lecciones 5 y 16 utilizan una **base de conocimientos en memoria** de forma predeterminada. La lección 5 nunca se conecta a un servicio de Search. La lección 16 solo cambia a un índice existente cuando **ambos** `AZURE_SEARCH_SERVICE_ENDPOINT` y `AZURE_SEARCH_API_KEY` están establecidos. Solo consulta el índice, así que usa una **clave de consulta**, y no una clave de administrador. Consulta los [requisitos previos de la lección 16](../16-deploying-scalable-agents/README.md#prerequisites) para ver los campos del índice.

Los pasos de RBAC siguientes se aplican a la guía independiente de creación de índices y a tu propio código. Omítelos para los cuadernos de las lecciones; no habilitan el acceso a Search sin clave en la lección 16.

1. **Habilita el acceso basado en roles** en tu servicio de búsqueda:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Asígnate los roles necesarios para** (crear/cargar índices y realizar consultas):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Agrega el punto de conexión** a tu archivo `.env` :

| Variable | Dónde encontrarla |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal de Azure → tu recurso de **Azure AI Search** → **Información general** → URL |
| `AZURE_SEARCH_API_KEY` | Para la integración opcional de la lección 16: Portal de Azure → tu servicio de búsqueda → **Configuración** → **Claves** → **Administrar claves de consulta** |

> **¿Por qué no usar claves??** Las claves de administrador otorgan acceso completo de escritura a tu servicio de búsqueda y pueden filtrarse a través de `.env` archivos. Con RBAC, se usa tu `az login` identidad en su lugar: el mismo patrón de Microsoft Entra ID sin claves que utilizan los cuadernos del curso (mediante `AzureCliCredential` / `DefaultAzureCredential`). Consulta [Conectarse a Azure AI Search mediante roles](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulta la [guía de configuración de Azure AI Search](./AzureSearch.md) para ver ejemplos completos de creación de índices en Python y .NET.

## Configuración adicional para cuadernos que llaman directamente a Azure OpenAI

La variante de Azure OpenAI de la Lección 2 y el cuaderno de mensajes del sistema de la Lección 6 llaman **Azure OpenAI** directamente, en lugar de hacerlo a través de un proyecto de Foundry. Configura las siguientes variables solo para los ejemplos que las usan; no son necesarias para `*-python-agent-framework.ipynb`.

| Variable | Dónde encontrarla |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal de Azure → tu recurso de **Azure OpenAI** → **Claves y punto de conexión** → Punto de conexión (p. ej., `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | El nombre del modelo implementado (p. ej., `gpt-5-mini`) que admita la API Responses |
| `AZURE_OPENAI_API_KEY` | Opcional: solo si usas autenticación con clave en lugar de `az login` / Entra ID |

> La API Responses usa el punto de conexión estable `/openai/v1/` ; por lo tanto, no se requiere `api-version` . Inicia sesión con `az login` para usar la autenticación de Entra ID sin clave.

## Proveedor alternativo: MiniMax (compatible con OpenAI)

[MiniMax](https://platform.minimaxi.com/) ofrece modelos con un contexto amplio (de hasta 204 K tokens) a través de una API compatible con OpenAI. Como el `OpenAIChatClient` de Microsoft Agent Framework funciona con cualquier punto de conexión compatible con OpenAI, puedes usar MiniMax como alternativa directa para las lecciones que usan `OpenAIChatClient`.

Agrega estas variables a tu archivo `.env` :

| Variable | Dónde encontrarla |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Plataforma de MiniMax](https://platform.minimaxi.com/) → Claves de API |
| `MINIMAX_BASE_URL` | Usa el `https://api.minimax.io/v1` (valor predeterminado) |
| `MINIMAX_MODEL_ID` | Nombre del modelo que se usará (p. ej., `MiniMax-M3`) |

**Modelos de ejemplo**: `MiniMax-M3` (recomendado), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respuestas más rápidas). Los nombres y la disponibilidad de los modelos pueden cambiar con el tiempo, y el acceso a un modelo determinado puede depender de tu cuenta.

Los ejemplos de código que usan `OpenAIChatClient` (p. ej., el flujo de trabajo de reservas de hotel de la Lección 14) detectarán automáticamente y usarán tu configuración de MiniMax cuando `MINIMAX_API_KEY` esté configurado.

## Proveedor alternativo: Novita AI (compatible con OpenAI)

[Novita AI](https://novita.ai/llm-api) ofrece una API compatible con OpenAI para LLM de código abierto y de última generación (DeepSeek, Llama, Qwen y más). Como el `OpenAIChatClient` de Microsoft Agent Framework funciona con cualquier punto de conexión compatible con OpenAI, puedes usar Novita AI como alternativa directa a Azure OpenAI u OpenAI.

Agrega estas variables a tu archivo `.env` :

| Variable | Dónde encontrarla |
|----------|-----------------|
| `NOVITA_API_KEY` | [Panel de Novita AI](https://novita.ai/settings/key-management) → Claves de API |
| `NOVITA_BASE_URL` | Usa el `https://api.novita.ai/openai/v1` (valor predeterminado) |
| `NOVITA_MODEL_ID` | Nombre del modelo que se usará (p. ej., `moonshotai/kimi-k3`) |

**Modelos de ejemplo**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI también aloja muchas otras familias de modelos de código abierto (Llama, Qwen, GLM y más) ; consulta la [biblioteca de modelos de Novita AI](https://novita.ai/llm-api) para ver la lista actual de modelos disponibles y sus identificadores.

Los ejemplos actuales no usan automáticamente las `NOVITA_*` variables. Para usar Novita AI, pasa estos valores explícitamente al construir `OpenAIChatClient` en el ejemplo que estés ejecutando.

## Proveedor alternativo: Foundry Local (Ejecutar modelos en el dispositivo)

[Foundry Local](https://foundrylocal.ai) es un entorno de ejecución ligero que descarga, administra y sirve modelos de lenguaje **íntegramente en tu propio equipo** a través de una API compatible con OpenAI, sin necesidad de la nube.

Como el `OpenAIChatClient` de Microsoft Agent Framework funciona con cualquier punto de conexión compatible con OpenAI, Foundry Local es una alternativa local directa a Azure OpenAI.

**1. Instala Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Descarga y ejecuta un modelo** (esto también inicia el servicio local):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instala el SDK de Python** que se usa para cargar el modelo e iniciar el punto de conexión local:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Dirige Microsoft Agent Framework a tu modelo local:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Nota:** Foundry Local expone un punto de conexión compatible con OpenAI para **Chat Completions** . Úsalo para desarrollo local y situaciones sin conexión. Para acceder a todas las funciones de la **API Responses** completa (conversaciones con estado, etc.), usa Azure OpenAI o un proyecto de Microsoft Foundry.

## Configuración adicional para la Lección 8 (Flujo de trabajo de Bing Grounding)

El ejemplo de flujo de trabajo condicional de la Lección 8 usa **Grounding con Bing Search**. Requiere un recurso de Bing independiente y de pago, conectado a tu proyecto de Foundry, así como una implementación de modelo compatible con la herramienta. Pide a un administrador del proyecto que aprovisione y conecte el recurso; los usuarios habituales de los cuadernos solo necesitan permiso para usar la conexión existente del proyecto. Consulta [Agentes de grounding con herramientas de Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) para ver los pasos de configuración actuales.

Configura esta variable en `.env` si tienes previsto ejecutar el ejemplo:

| Variable | Dónde encontrarla |
|----------|-----------------|
| `BING_CONNECTION_ID` | En tu proyecto de Foundry, abre **Conexiones**, selecciona la conexión de Bing Search y copia el identificador completo de conexión del proyecto. Consulta la [guía de configuración de Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Solución de problemas

### «Error de autenticación con el inquilino» o errores AADSTS

Comprueba el directorio del proyecto y luego ejecuta `az login --tenant "<tenant-id>"` y vuelve a seleccionar su suscripción. Si configuras `AZURE_TENANT_ID`, debe coincidir. Completa cualquier solicitud interactiva de MFA o consentimiento. Si el error persiste, usa el código AADSTS específico para diagnosticarlo; crear un directorio nuevo no concede acceso al proyecto existente.

### Error 401 o 403 PermissionDenied

Un error **401** suele significar que el servicio no aceptó el token: comprueba el inicio de sesión, el inquilino, el punto de conexión del proyecto y el público del token en [Verifica tu configuración](#verify-your-setup). Un error **403** después de obtener correctamente el token suele significar que la entidad que inició sesión no tiene el rol **Foundry User** en ese proyecto. Comprueba la asignación efectiva, el ámbito y el tiempo de propagación antes de volver a intentarlo. Que una llamada directa al modelo de Azure OpenAI se realice correctamente no demuestra que tengas acceso a Foundry Agent Service.

### La terminal funciona, pero el cuaderno no

En VS Code, usa **Seleccionar kernel** para elegir el entorno de Python donde instalaste `requirements.txt`. Si tienes dudas, comprueba `import sys; print(sys.executable)` en el cuaderno. La terminal local, el kernel remoto y Codespace pueden tener sesiones de CLI distintas. Inicia sesión donde se ejecuta el kernel, comprueba si hay variables de shell obsoletas que estén sobrescribiendo `.env`, reinicia el kernel y vuelve a ejecutar desde la primera celda. La cuenta de Azure de VS Code puede ser distinta de `az account show`; estos cuadernos usan deliberadamente esta última.

Si otro ejemplo usa `DefaultAzureCredential`, [su cadena de credenciales](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) puede seleccionar una entidad de servicio configurada en el entorno, una identidad administrada o una identidad de VS Code almacenada en caché antes que la CLI. Comprueba qué identidad tiene el rol del proyecto. Para un ejercicio local basado en la CLI, usa `AzureCliCredential` en lugar de asignar permisos a una identidad no deseada.

### La ventana de inicio de sesión falla en Windows o no se puede abrir de forma remota

Si se produce un error de Windows Web Account Manager (WAM) , prueba a iniciar sesión con el navegador: ejecuta `az config set core.enable_broker_on_windows=false`y luego `az login --tenant "<tenant-id>"`. Vuelve a establecer la opción en `true` para restaurar WAM. En Codespaces, SSH u otro entorno sin navegador, ejecuta `az login --tenant "<tenant-id>" --use-device-code` **en la terminal remota** y sigue sus instrucciones. Consulta [Inicio de sesión interactivo de Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Errores de verificación de certificados SSL en macOS

Si usas macOS y encuentras un error como este:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Se trata de un problema conocido de Python en macOS, donde los certificados SSL del sistema no se consideran de confianza automáticamente. Prueba las siguientes soluciones en este orden:

**Opción 1: Ejecuta el script Install Certificates de Python (recomendado)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opción 2: Instala y usa `truststore`**

```bash
pip install truststore
```

Luego, agrega lo siguiente al principio del cuaderno o script antes de realizar llamadas de red:

```python
import truststore
truststore.inject_into_ssl()
```

## ¿Te has quedado atascado?

Si tienes algún problema al ejecutar esta configuración, pásate por nuestro <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord de la comunidad de Azure AI</a> o <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">crea una incidencia</a>.

## Siguiente lección

Ya puedes ejecutar el código de este curso. ¡Que disfrutes aprendiendo más sobre el mundo de los agentes de IA! 

[Introducción a los agentes de IA y casos de uso de agentes](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->