import struct


def _encode_string(value, size):
    value_bytes = value.encode("utf-8")
    if len(value_bytes) > size:
        value_bytes = value_bytes[:size]
    return value_bytes.ljust(size, b"\x00")


def _decode_string(value):
    return value.decode("utf-8").rstrip("\x00")


class BinarySerializable:
    def to_bytes(self):
        raise NotImplementedError

    @classmethod
    def from_bytes(cls, data):
        raise NotImplementedError



class TelemetryPacket(BinarySerializable):
    def __init__(self, sensor_id, device_name, temperature, is_alert, history):
        
        self.sensor_id = sensor_id
        
        self.device_name = device_name
        
        self.temperature = temperature
        
        self.is_alert = is_alert
        
        self.history = history
        

    def to_bytes(self):
        fmt = "<i16sf?64s"
        values = [
            
            
            self.sensor_id
            
            ,
            
            
            _encode_string(self.device_name, 16)
            
            ,
            
            
            self.temperature
            
            ,
            
            
            self.is_alert
            
            ,
            
            
            _encode_string(self.history, 64)
            
            
            
        ]
        return struct.pack(fmt, *values)

    @classmethod
    def from_bytes(cls, data):
        fmt = "<i16sf?64s"
        values = struct.unpack(fmt, data)
        
        
        sensor_id = values[0]
        
        
        
        device_name = _decode_string(values[1])
        
        
        
        temperature = values[2]
        
        
        
        is_alert = values[3]
        
        
        
        history = _decode_string(values[4])
        
        
        return cls(sensor_id, device_name, temperature, is_alert, history)


class TelemetryAck(BinarySerializable):
    def __init__(self, status_code, message):
        
        self.status_code = status_code
        
        self.message = message
        

    def to_bytes(self):
        fmt = "<h16s"
        values = [
            
            
            self.status_code
            
            ,
            
            
            _encode_string(self.message, 16)
            
            
            
        ]
        return struct.pack(fmt, *values)

    @classmethod
    def from_bytes(cls, data):
        fmt = "<h16s"
        values = struct.unpack(fmt, data)
        
        
        status_code = values[0]
        
        
        
        message = _decode_string(values[1])
        
        
        return cls(status_code, message)
