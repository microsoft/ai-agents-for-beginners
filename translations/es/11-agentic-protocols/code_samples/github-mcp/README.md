# Ejemplo de servidor MCP de GitHub

## Descripción

Esta es una demostración creada para el hackatón de agentes de IA organizado por Microsoft Reactor.

La herramienta se utiliza para recomendar proyectos de hackatón según los repositorios de GitHub de un usuario.
Esto se hace de la siguiente manera:

1. **Agente de GitHub** - Usa el servidor MCP de GitHub para recuperar repositorios e información sobre ellos.
2. **Agente de hackatón** - Toma los datos del agente de GitHub y propone ideas creativas para proyectos de hackatón, basándose en los proyectos, los lenguajes utilizados por el usuario y las categorías del hackatón de agentes de IA.
3. **Agente de eventos** - A partir de las sugerencias del agente de hackatón, el agente de eventos recomienda eventos relevantes de la serie de hackatones de agentes de IA.
## Ejecución del código 

### Instalar dependencias

Esta interfaz de usuario opcional de Chainlit utiliza la integración MCP integrada de Chainlit. Chainlit
2.12.0 requiere actualmente `mcp<2`, mientras que los otros ejemplos de MCP del curso usan
MCP SDK 2.3.0. Mantén esta demostración en su propio entorno virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variables de entorno

Esta demostración utiliza Microsoft Agent Framework, Azure OpenAI Service, el servidor MCP de GitHub y Azure AI Search.

Asegúrate de tener configuradas las variables de entorno adecuadas para usar estas herramientas:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Ejecución del servidor Chainlit

Para conectarse al servidor MCP, esta demostración utiliza Chainlit como interfaz de chat. 

Para ejecutar el servidor, usa el siguiente comando en tu terminal:

```bash
chainlit run app.py -w
```

Esto debería iniciar el servidor Chainlit en `localhost:8000` y también completar el índice de Azure AI Search con el `event-descriptions.md` contenido. 

## Conexión al servidor MCP

Para conectarte al servidor MCP de GitHub, selecciona el icono de «enchufe» debajo del cuadro de chat «Escribe tu mensaje aquí..»:

![Conectar MCP](../../../../../translated_images/es/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Desde allí, puedes hacer clic en «Conectar un MCP» para añadir el comando que permite conectarse al servidor MCP de GitHub:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Sustituye «[YOUR PERSONAL ACCESS TOKEN]» por tu token de acceso personal real. 

Después de conectarte, deberías ver un (1) junto al icono de enchufe para confirmar que está conectado. Si no es así, prueba a reiniciar el servidor de Chainlit con `chainlit run app.py -w`.

## Uso de la demostración 

Para iniciar el flujo de trabajo del agente que recomienda proyectos de hackatón, puedes escribir un mensaje como: 

«Recomienda proyectos de hackatón para el usuario de GitHub koreyspace»

El agente enrutador analizará tu solicitud y determinará qué combinación de agentes (GitHub, Hackathon y Events) es la más adecuada para atender tu consulta. Los agentes colaboran para ofrecer recomendaciones completas basadas en el análisis de repositorios de GitHub, la ideación de proyectos y eventos tecnológicos relevantes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->