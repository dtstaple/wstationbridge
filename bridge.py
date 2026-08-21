import serial, json
import paho.mqtt.client as mqtt

ser = serial.Serial('/dev/ttyUSB0', 115200)
client = mqtt.Client()
client.connect('localhost', 1883)

print('bridge running — reading serial, publishing to MQTT')
while True:
    line = ser.readline().decode(errors='ignore').strip()
    try:
        data = json.loads(line)
        client.publish('wstation/data', json.dumps(data), qos=1, retain=True)
        print('published:', data)
    except json.JSONDecodeError:
        pass   