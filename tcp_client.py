import socket
from generated_models import TelemetryPacket, TelemetryAck


HOST = "127.0.0.1"
PORT = 5005


def main():
    packet = TelemetryPacket(sensor_id=77, device_name="sensor-A", temperature=23.5, is_alert=False, history="23.0,23.2,23.4,23.5")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print(f"Wysyłam pakiet do {HOST}:{PORT}")
        client.sendall(packet.to_bytes())
        response = client.recv(1024)
        if response:
            ack = TelemetryAck.from_bytes(response)
            print(f"Odebrano ACK: {ack.status_code}, {ack.message}")
        else:
            print("Serwer nie odpowiedział")


if __name__ == "__main__":
    main()
