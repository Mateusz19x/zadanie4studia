import unittest

from generated_models import TelemetryPacket, TelemetryAck


class GeneratedModelsTest(unittest.TestCase):
    def test_telemetry_packet_round_trip(self):
        packet = TelemetryPacket(
            sensor_id=42,
            device_name="sensor-1",
            temperature=21.75,
            is_alert=True,
            history="21.5,21.7,21.9,22.1",
        )
        encoded = packet.to_bytes()
        decoded = TelemetryPacket.from_bytes(encoded)

        self.assertEqual(decoded.sensor_id, packet.sensor_id)
        self.assertEqual(decoded.device_name, packet.device_name)
        self.assertEqual(decoded.temperature, packet.temperature)
        self.assertEqual(decoded.is_alert, packet.is_alert)
        self.assertEqual(decoded.history, packet.history)

    def test_ack_round_trip(self):
        ack = TelemetryAck(status_code=200, message="ok")
        encoded = ack.to_bytes()
        decoded = TelemetryAck.from_bytes(encoded)

        self.assertEqual(decoded.status_code, ack.status_code)
        self.assertEqual(decoded.message, ack.message)


if __name__ == "__main__":
    unittest.main()
