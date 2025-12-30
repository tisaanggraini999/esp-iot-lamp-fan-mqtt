# ESP IoT Lamp & Fan Control using MQTT

## Overview
This project implements an end-to-end IoT system for temperature monitoring and remote device control using ESP and MQTT.

## Features
- Real-time temperature monitoring (DHT11)
- Automatic fan control based on temperature
- Remote lamp ON/OFF via MQTT
- MQTT Broker using Mosquitto (Windows)

## System Architecture
ESP → MQTT Broker → MQTTX

## Temperature Rules
- Temperature > 28°C → Fan ON
- Temperature < 22°C → Fan OFF

## MQTT Topics
- iot/sensor/suhu
- iot/control/lampu
- iot/status/lampu
- iot/status/kipas

## How to Run
1. Flash MicroPython to ESP
2. Upload `src/` files to ESP
3. Run Mosquitto broker
4. Control devices via MQTTX

## Author
Your Name
