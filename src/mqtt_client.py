from umqtt.simple import MQTTClient

def connect_mqtt(client_id, broker, callback):
    client = MQTTClient(client_id, broker)
    client.set_callback(callback)
    client.connect()
    print("MQTT Connected")
    return client
