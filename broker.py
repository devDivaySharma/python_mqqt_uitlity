import asyncio
from amqtt.broker import Broker

config = {
    "listeners": {
        "default": {
            "type": "tcp",
            "bind": "127.0.0.1:1883"
        }
    },
    "sys_interval": 10,
    "topic-check": {
        "enabled": True,
        "plugins": ["topic_taboo"]
    },
    "auth": {
        "allow-anonymous": True
    }
}

async def start_broker():
    broker = Broker(config)   # <-- moved inside coroutine
    print("🚀 Starting MQTT Broker at 127.0.0.1:1883 ...")
    await broker.start()
    await asyncio.Future()  # keep running forever

if __name__ == "__main__":
    asyncio.run(start_broker())