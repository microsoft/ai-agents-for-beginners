# Foundry IQ (Azure AI Search) Guía de configuración

Esta guía configura un servicio y un índice de Azure AI Search para los ejemplos de búsqueda directa del curso. El nombre actual del producto es **Foundry IQ (Azure AI Search)**. Conectar un índice como herramienta administrada de agente de Foundry es una integración independiente; consulta la [guía de herramientas de Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Requisitos previos

Antes de empezar, asegúrate de contar con lo siguiente:

- Una suscripción de Azure. Si no tienes una suscripción de Azure, puedes crear una cuenta gratuita en [Cuenta gratuita de Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Paso 1: Crear una cuenta de Azure Storage

1. Sigue estas instrucciones: [Crear una cuenta de almacenamiento de Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)para crear una nueva cuenta de Azure Storage.
   **NOTA**: Asegúrate de que el tipo de cuenta de Storage sea «Standard General Purpose V2».

## Paso 2: Crear un servicio de Foundry IQ (Azure AI Search) servicio

1. Inicia sesión en el [portal de Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. En el panel de navegación de la izquierda, haz clic en **Crear un recurso**.
3. En el cuadro de búsqueda, escribe «Azure AI Search» y selecciona **Azure AI Search** en la lista de resultados.
4. Haz clic en el botón **Crear** .
5. En la pestaña **Conceptos básicos** , proporciona la siguiente información:
   - **Suscripción**: Selecciona tu suscripción de Azure.
   - **Grupo de recursos**: Crea un grupo de recursos nuevo o selecciona uno existente.
   - **Nombre del recurso**: Escribe un nombre único para el servicio de búsqueda.
   - **Región**: Selecciona la región más cercana a tus usuarios.
   - **Plan de tarifa**: Elige un plan de tarifa que se ajuste a tus requisitos. Puedes empezar con el plan Gratis para realizar pruebas.
6. Haz clic en **Revisar y crear**.
7. Revisa la configuración y haz clic en **Crear** para crear el servicio de búsqueda.

## Paso 3: Empezar a usar Foundry IQ (Azure AI Search)

1. Cuando se complete la implementación, ve al servicio de búsqueda en el portal de Azure.
2. En el panel de información general del servicio de búsqueda, copia la URL. Debe tener un aspecto similar a `https://<service-name>.search.windows.net`.
3. **(Recomendado)** Habilita el acceso sin claves con Microsoft Entra ID (RBAC) como se muestra en el paso 4 a continuación; no se necesita ninguna clave. Los ejemplos de esta guía crean/y actualizan índices, y cargan documentos, lo que requiere los roles **Search Service Contributor** y **Search Index Data Contributor** o, para la autenticación basada en claves, el rol (o, para la autenticación basada en claves, la **clave de administrador principal** —no la clave de consulta). Si no puedes usar RBAC, abre el panel **Configuración > Claves** y copia la **clave de administrador principal**.
4. Sigue los pasos de la página [Guía de inicio rápido](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) para crear un índice, cargar datos y realizar una búsqueda.

## Paso 4: Usar herramientas de Azure AI Search

Azure AI Search se integra con diversas herramientas para mejorar tus capacidades de búsqueda. Puedes usar Azure CLI, el SDK de Python, el SDK de .NET y otras herramientas para realizar configuraciones y operaciones avanzadas.

### Usar Azure CLI

1. Instala Azure CLI siguiendo las instrucciones de [Instalar Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Inicia sesión en Azure CLI con el comando:

   ```bash
   az login
   ```
3. **(Recomendado) Habilita el acceso sin claves con Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Con RBAC habilitado, los ejemplos de los SDK de Python y .NET que aparecen a continuación se autentican con `DefaultAzureCredential`, que utiliza tu `az login` sesión durante el desarrollo local, sin necesidad de una clave de administrador. Consulta [Conectarse a Azure AI Search mediante roles](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativa) Autenticación basada en claves** —solo si no puedes usar RBAC, almacena también la clave de administrador:

#### Almacena el punto de conexión y la clave de API de la instancia de Azure AI Search en variables de entorno.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Usar el SDK de Python

1. Instala la biblioteca cliente de Azure Cognitive Search y Azure Identity para Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Usa el siguiente código de Python para crear un índice y cargar documentos:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### Usar el SDK de .NET

1. Con el SDK de .NET 10, ejecuta el siguiente comando para crear un índice y cargar documentos:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    El ejemplo de .NET usa `DefaultAzureCredential`, que puede usar tu inicio de sesión de Azure CLI desde `az login` durante el desarrollo local.

2. Consulta [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) para ver los paquetes fijados, el esquema del índice, la carga de documentos y la autenticación opcional basada en claves.

Para obtener información más detallada, consulta la siguiente documentación:

- [Crear un servicio de Foundry IQ (Azure AI Search) servicio](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Empezar a usar Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) herramienta para agentes](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusión

Has configurado correctamente Azure AI Search mediante el portal de Azure y has integrado herramientas. Ahora puedes explorar otras características y funcionalidades avanzadas de Azure AI Search para mejorar tus soluciones de búsqueda.

Para obtener más ayuda, visita la [documentación de Foundry IQ (Azure AI Search) documentación](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->