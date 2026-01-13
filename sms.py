import serial
import time

from flask import Flask, request, jsonify

# Configuración del módem
MODEM_PORT = 'COM5'  # Cambia a tu puerto COM
BAUD_RATE = 9600

# Inicializar conexión serial

try:
    #modem = serial.Serial("COM4",  460800, timeout=5)
    #time.sleep(0.5)
    #print(modem)
    print("nada")
except Exception as e:
    print(f"Error al conectar con el módem: {e}")
    exit(1)


# Inicializar Flask
app = Flask(__name__)

# Enviar un comando AT al módem
def enviar_comando(modem, comando, esperar_respuesta=True):
    print(f"Enviando: {comando}")
    modem.write((comando + '\r').encode())
    if esperar_respuesta:
        respuesta = modem.readall().decode(errors="ignore")
        print(f"Respuesta: {respuesta}")
        return respuesta
    return None

def send(phone, recipient, message):
    try:
        time.sleep(0.5)
        phone.write(b'ATZ\r')
        time.sleep(0.5)
        phone.write(b'AT+CMGF=1\r')
        time.sleep(0.5)
        phone.write(b'AT+CMGS="' + recipient.encode() + b'"\r')
        time.sleep(0.5)
        phone.write(message.encode() + b"\r")
        time.sleep(0.5)
        phone.write(bytes([26]))
        time.sleep(0.5)
    except Exception as e:
        print(f"Error al enviar: {e}")
        exit(1)

# Ruta para enviar SMS
@app.route('/send-sms', methods=['POST'])
def send_sms():
    datos = request.json
    numero = datos.get('to')
    mensaje = datos.get('body')

    if not numero or not mensaje:
        return jsonify({"error": "Faltan parámetros: phoneNumber o message"}), 400

    try:
        # local modem
        modem = serial.Serial(MODEM_PORT,  460800, timeout=5)
        send(modem, numero, mensaje)
        # Configurar el modo texto para el envío de SMS
        ##enviar_comando(modem, 'AT+CMGF=1')

        # Configurar el número del destinatario
        ##enviar_comando(modem, f'AT+CMGS="{numero}"', esperar_respuesta=False)

        # Enviar el mensaje y finalizar con Ctrl+Z (\x1A)
        ##modem.write((mensaje + '\x1A').encode())

    except Exception as e:
        modem.close()
        return jsonify({"error": f"Error al enviar SMS: {str(e)}"}), 500
    finally:
        modem.close()
        return jsonify({"status": "Mensaje enviado en proceso"}), 200

# Iniciar el servidor Flask
if __name__ == '__main__':
    try:
        #phone = serial.Serial("COM4", 460800, timeout=5)
        #print(phone)
        app.run(host='0.0.0.0', port=5000, debug=True)
    finally:
        # Cerrar la conexión serial al finalizar
        print("close")

