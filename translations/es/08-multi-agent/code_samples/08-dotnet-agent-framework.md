# 🤝 Sistemas empresariales de flujos de trabajo multiagente (.NET)

## 📋 Objetivos de aprendizaje

Este cuaderno muestra cómo crear sofisticados sistemas multiagente de nivel empresarial con Microsoft Agent Framework en .NET y Microsoft Foundry (Responses API). Aprenderás a orquestar varios agentes especializados que colaboran mediante flujos de trabajo estructurados y a aprovechar las funciones empresariales de .NET para crear soluciones listas para producción.

**Funciones empresariales multiagente que crearás:**
- 👥 **Colaboración entre agentes**: Coordinación de agentes con seguridad de tipos y validación en tiempo de compilación
- 🔄 **Orquestación de flujos de trabajo**: Definición declarativa de flujos de trabajo con los patrones asíncronos de .NET
- 🎭 **Especialización de roles**: Personalidades y áreas de especialización de agentes con tipos estrictos
- 🏢 **Integración empresarial**: Patrones listos para producción con supervisión y gestión de errores

## ⚙️ Requisitos previos y configuración

Los agentes de este ejemplo se ejecutan en el proceso. Llaman a la API Responses del proyecto para inferir con el modelo; no son versiones de agentes registradas en Foundry. Algunos tipos de Responses y de herramientas están marcados como experimentales en los paquetes del SDK fijados; los ejemplos optan explícitamente por habilitar esos diagnósticos.

**Entorno de desarrollo:**
- SDK de .NET 10 o superior
- Visual Studio con compatibilidad con .NET 10 o VS Code con C# extensión
- Proyecto de Microsoft Foundry con una implementación de modelo compatible con Responses; inicia sesión con `az login`

**Paquetes NuGet necesarios:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuración del entorno** (variables de shell o un archivo sin seguimiento `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ejemplo de código

El código completo y funcional de esta lección está disponible en el archivo C# archivo: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para ejecutar el ejemplo:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

O con la CLI de .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Qué demuestra este ejemplo

Este sistema de flujo de trabajo multiagente crea un servicio de recomendaciones de viaje y hoteles con dos agentes especializados:

1. **Agente de recepción**: Un agente de viajes que ofrece recomendaciones de actividades y lugares
2. **Agente de conserjería**: Revisa las recomendaciones para garantizar que ofrezcan experiencias auténticas y alejadas del turismo masivo

Los agentes colaboran en un flujo de trabajo en el que:
- El agente de recepción recibe la solicitud inicial de viaje
- El agente de conserjería revisa y mejora la recomendación
- El flujo de trabajo transmite las respuestas en tiempo real

## Conceptos clave

### Coordinación de agentes
El ejemplo muestra cómo coordinar agentes con seguridad de tipos mediante Microsoft Agent Framework y validación en tiempo de compilación.

### Orquestación de flujos de trabajo
Usa una definición declarativa de flujos de trabajo con los patrones asíncronos de .NET para conectar varios agentes en una canalización.

### Respuestas en streaming
Implementa la transmisión en tiempo real de las respuestas de los agentes mediante enumerables asíncronos y una arquitectura basada en eventos.

### Integración empresarial
Muestra patrones listos para producción, entre ellos:
- Configuración mediante variables de entorno
- Gestión segura de credenciales
- Gestión de errores
- Procesamiento asíncrono de eventos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->