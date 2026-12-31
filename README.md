# Servidor ToDus (Número B)

Servidor de señalización para túnel ToDus. Escucha mensajes `CALL:` del Número A y responde con `ACCEPT:` + credenciales TURN.

## Variables de entorno
- `SERVIDOR`: Número toDus del servidor (Número B)
- `PERMITIR`: Números autorizados separados por coma (solo Número A)
- `LOG_LEVEL`: Nivel de log (opcional)

## Despliegue en BotKeep
1. Sube este repositorio a GitHub.
2. En BotKeep, crea una nueva aplicación Python y conecta el repositorio.
3. Establece el comando de inicio: `python servidor_b.py`.
4. Configura las variables de entorno en el panel de BotKeep.
5. Inicia el servidor.
