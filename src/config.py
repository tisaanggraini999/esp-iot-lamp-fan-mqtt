# WiFi Configuration
WIFI_SSID = "NAMA_WIFI"
WIFI_PASSWORD = "PASSWORD_WIFI"

# MQTT Configuration
MQTT_BROKER = "192.168.1.10"   # IP Windows
MQTT_CLIENT_ID = "esp32-iot"

# MQTT Topics
TOPIC_TEMP = b"iot/sensor/suhu"
TOPIC_LAMP_CONTROL = b"iot/control/lampu"
TOPIC_LAMP_STATUS = b"iot/status/lampu"
TOPIC_FAN_STATUS = b"iot/status/kipas"

# Temperature Threshold
TEMP_FAN_ON = 28
TEMP_FAN_OFF = 22
