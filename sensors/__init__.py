# List of all sensors available
 #    "lsm6dso LSM6DSO Accelerometer Non-wakeup",
 #    "ak0991x AK09918 Magnetometer Non-wakeup",
 #    "lsm6dso LSM6DSO Gyroscope Non-wakeup",
 #    "STK33915 Light Ambient Light Sensor Non-wakeup",
 #    "lps22hh Pressure Sensor Non-wakeup",
 #    "gravity  Non-wakeup",
 #    "gravity linear_acceleration Non-wakeup",
 #    "Rotation Vector  Non-wakeup",
 #    "ak0991x AK09918 Magnetometer-Uncalibrated Non-wakeup",
 #    "Game Rotation Vector  Non-wakeup",
 #    "lsm6dso LSM6DSO Gyroscope-Uncalibrated Non-wakeup",
 #    "smd  Wakeup",
 #    "step_detector  Non-wakeup",
 #    "step_counter  Non-wakeup",
 #    "Tilt Detector  Wakeup",
 #    "Pick Up Gesture  Wakeup",
 #    "auto_rotation Screen Orientation Sensor Non-wakeup",
 #    "Persistent Motion Detector motion_detect Non-wakeup",
 #    "lsm6dso LSM6DSO Accelerometer-Uncalibrated Non-wakeup",
 #    "STK33915 Light CCT WideIR ALS Non-wakeup",
 #    "interrupt_gyro  Non-wakeup",
 #    "STK33915 Proximity Strm Proximity strm Non-wakeup",
 #    "SensorHub type",
 #    "STK33915 Light CCT  Non-wakeup",
 #    "Wake Up Motion  Wakeup",
 #    "STK33915 Proximity Proximity Sensor Wakeup",
 #    "call_gesture  Wakeup",
 #    "STK33915 Auto Brightness Auto Brightness Non-wakeup",
 #    "Pocket mode  Wakeup",
 #    "Led Cover Event  Wakeup",
 #    "Shake to Share  Wakeup",
 #    "Light seamless  Wakeup",
 #    "Flip Cover Detector  Wakeup",
 #    "Sar BackOff Motion  Wakeup",
 #    "Seq Step  Wakeup",
 #    "Pocket Position Mode  Wakeup",
 #    "ISG6320 Grip sensor",
 #    "Touch Proximity Sensor",
 #    "Hall IC",
 #    "Grip Notifier Sensor",
 #    "TSL2510 Rear ALS",
 #    "Palm Proximity Sensor version 2",
 #    "Motion Sensor",
 #    "Orientation Sensor"

import subprocess
import json

# Only reading the sensor data once and reading all the different sensors
command = ['termux-sensor', '-n',  '1',  '-s']

def get_sensor_info(sensor : str):
    command.append(sensor)
    result = subprocess.run(command, capture_output=True, text=True) 
    info = json.loads(result.stdout)
    return info

def get_light_data():
    data = get_sensor_info('STK33915')
    values = list(data[next(iter(data))].values())[0]
    mapping = {'screen_on' : -4}
    parsed = { k : values[v] for k, v in mapping.items()}
    parsed['screen_on'] = parsed['screen_on'] > 0
    print(f"DEBUGPRINT[7]: __init__.py:63: parsed={parsed}")
    return parsed

def is_screen_on() -> bool:
    return get_light_data()['screen_on']
