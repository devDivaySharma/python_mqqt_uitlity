# subscriber.py
import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, rc):
    print("✅ Connected with result code", rc)
    client.subscribe("test/topic")

def on_message(client, userdata, msg):
    print(f"📥 Received: {msg.payload.decode()} on {msg.topic}")

client = mqtt.Client("subscriber1")
client.on_connect = on_connect
client.on_message = on_message
client.connect("127.0.0.1", 1883)

print("🔔 Listening on topic: test/topic")
client.loop_forever()
