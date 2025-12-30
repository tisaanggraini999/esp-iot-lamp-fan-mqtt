from machine import Pin
import dht
import time

from wifi import connect_wifi
from mqtt_client import connect_mqtt
import config

# Hardware Setup
dht_sensor = dht.DHT11(Pin(4))
relay_lamp = Pin(26, Pin.OUT)
relay_fan = Pin(27, Pin.OUT)

relay_lamp.off()
relay_fan.off()

# MQTT Callback
def mqtt_callback(topic, msg):
    topic = topic.decode()
    msg = msg.decode()

    if topic == "iot/control/lampu":
        if msg == "ON":
            relay_lamp.on()
        elif msg == "OFF":
            relay_lamp.off()

# Connect WiFi
connect_wifi(config.WIFI_SSID, config.WIFI_PASSWORD)

# Connect MQTT
mqtt = connect_mqtt(
    config.MQTT_CLIENT_ID,
    config.MQTT_BROKER,
    mqtt_callback
)

mqtt.subscribe(config.TOPIC_LAMP_CONTROL)

while True:
    try:
        mqtt.check_msg()

        dht_sensor.measure()
        temperature = dht_sensor.temperature()

        mqtt.publish(config.TOPIC_TEMP, str(temperature))
        print("Temperature:", temperature)

        if temperature > config.TEMP_FAN_ON:
            relay_fan.on()
            mqtt.publish(config.TOPIC_FAN_STATUS, b"ON")

        elif temperature < config.TEMP_FAN_OFF:
            relay_fan.off()
            mqtt.publish(config.TOPIC_FAN_STATUS, b"OFF")

        time.sleep(5)

    except Exception as e:
        print("Error:", e)
        time.sleep(5)
