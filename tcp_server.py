import socket
from generated_models import TelemetryPacket, TelemetryAck


HOST = "127.0.0.1"
PORT = 5005


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Serwer nasłuchuje na {HOST}:{PORT}")
        conn, addr = server.accept()
        with conn:
            print(f"Połączenie przychodzące od {addr}")
            data = conn.recv(1024)
            if not data:
                print("Brak danych od klienta")
                return
            packet = TelemetryPacket.from_bytes(data)
            print(f"Odebrano pakiet: {packet.sensor_id}, {packet.device_name}, {packet.temperature}, {packet.is_alert},{packet.history}")
            ack = TelemetryAck(status_code=200, message="ACK")
            conn.sendall(ack.to_bytes())
            print("Wysłano odpowiedź ACK")


if __name__ == "__main__":
    main()
