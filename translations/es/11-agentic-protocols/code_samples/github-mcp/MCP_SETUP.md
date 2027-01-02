# Guía de integración del servidor MCP

## Requisitos previos
- Node.js instalado (versión 14 o superior)
- gestor de paquetes npm
- entorno de Python con las dependencias necesarias

## Pasos de configuración

1. **Instalar el paquete del servidor MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Iniciar el servidor MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   El servidor debería iniciarse y mostrar una URL de conexión.

3. **Verificar la conexión**
   - Busca el icono del enchufe (🔌) en tu interfaz de Chainlit
   - Un número (1) debería aparecer junto al icono del enchufe para indicar que la conexión se realizó correctamente
   - La consola debería mostrar: "GitHub plugin setup completed successfully" (junto con líneas de estado adicionales)

## Solución de problemas

### Problemas comunes

1. **Conflicto de puertos**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solución: cambia el puerto usando:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemas de autenticación**
   - Asegúrate de que las credenciales de GitHub estén configuradas correctamente
   - Comprueba que el archivo .env contenga los tokens necesarios
   - Verifica el acceso a la API de GitHub

3. **Error de conexión**
   - Confirma que el servidor se esté ejecutando en el puerto esperado
   - Comprueba la configuración del firewall
   - Verifica que el entorno de Python tenga los paquetes necesarios

## Verificación de la conexión

Tu servidor MCP está conectado correctamente cuando:
1. La consola muestra "GitHub plugin setup completed successfully"
2. Los registros de conexión muestran "✓ MCP Connection Status: Active"
3. Los comandos de GitHub funcionan en la interfaz de chat

## Variables de entorno

Necesarias en tu archivo .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Probar la conexión

Envía este mensaje de prueba en el chat:
```
Show me the repositories for username: [GitHub Username]
```
Una respuesta correcta mostrará información del repositorio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->