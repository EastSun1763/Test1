import serial

ser = serial.Serial("/dev/pts/0",115200,timeout=1)
print("串口已打开:",ser.port,ser.baudrate)
ser.write(b"\xA5\x5A")
print("收到:",ser.read(64).hex())
