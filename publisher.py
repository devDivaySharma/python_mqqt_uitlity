# publisher.py
import paho.mqtt.client as mqtt
import time

client = mqtt.Client("publisher1")
client.connect("127.0.0.1", 1883)

for i in range(5):
    message = f"Hello {i}"
    client.publish("test/topic", message)
    print(f"📤 Sent: {message}")
    time.sleep(2)

client.disconnect()
