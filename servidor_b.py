import json
import os
import time
from todus import ToDusClient2

# --- Configuración desde variables de entorno ---
NUMERO_B = os.getenv("SERVIDOR", "59349232")
PERMITIDOS = os.getenv("PERMITIR", "51602199").split(",")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

def log(msg):
    print(f"[B] {msg}", flush=True)

def main():
    log("Iniciando servidor ToDus...")
    client_b = ToDusClient2(NUMERO_B)
    token_b = client_b.login_with_phone_only()
    log(f"Login OK. Token: {token_b[:30]}...")

    def on_call(msg):
        body = msg.get("body", "")
        if not body.startswith("CALL:"):
            return
        apk_phone = body.split(":", 1)[1].strip()
        if apk_phone not in PERMITIDOS:
            log(f"CALL de {apk_phone} rechazado (no autorizado)")
            return
        log(f"CALL recibido de {apk_phone}")
        try:
            turn = client_b.get_turn_credentials()
            accept_payload = {
                "server_phone": NUMERO_B,
                "server_jid": f"{NUMERO_B}@im.todus.cu",
                "turn": turn,
            }
            client_b.send_message(apk_phone, "ACCEPT:" + json.dumps(accept_payload))
            log(f"ACCEPT enviado a {apk_phone}")
        except Exception as e:
            log(f"Error al obtener TURN o enviar ACCEPT: {e}")

    log("Listener de B activo. Esperando CALLs...")
    client_b.listen_messages(token_b, on_call)

if __name__ == "__main__":
    main()
