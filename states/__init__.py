import network
import geo
from enum import Enum
class PhoneState(Enum):
    """
    A comprehensive enumeration of possible phone states for use in
    Termux-based automation scripts. These states cover various hardware
    and software conditions of the device.
    """

    # --- System & Screen States ---
    SCREEN_ON = 'screen-on'                # Screen is illuminated, device may be locked.
    SCREEN_OFF = 'screen-off'              # Screen is off.
    DEVICE_UNLOCKED = 'device-unlocked'    # Device is unlocked and interactive.
    DEVICE_LOCKED = 'device-locked'        # Device is locked (screen may be on or off).
    DEVICE_IDLE = 'device-idle'            # Device is in Doze mode to save power.
    DEVICE_ACTIVE = 'device-active'        # Device is out of idle mode.

    # --- Power & Battery States ---
    BATTERY_CHARGING = 'battery-charging'      # Device is connected to a power source and charging.
    BATTERY_DISCHARGING = 'battery-discharging'# Device is running on battery power.
    BATTERY_FULL = 'battery-full'              # Battery is fully charged.
    BATTERY_LOW = 'battery-low'                # Battery level has fallen below the system's low threshold.
    POWER_SAVER_ON = 'power-saver-on'          # Power saving mode is enabled.
    POWER_SAVER_OFF = 'power-saver-off'        # Power saving mode is disabled.

    # --- Network & Connectivity States ---
    NETWORK_AVAILABLE = 'network-available'        # Any form of internet connection is available.
    NETWORK_UNAVAILABLE = 'network-unavailable'    # No internet connection is available.
    AIRPLANE_MODE_ON = 'airplane-mode-on'          # Airplane mode is active.
    AIRPLANE_MODE_OFF = 'airplane-mode-off'        # Airplane mode is inactive.

    # --- Wi-Fi States ---
    WIFI_ENABLED = 'wifi-enabled'              # Wi-Fi radio is on.
    WIFI_DISABLED = 'wifi-disabled'            # Wi-Fi radio is off.
    WIFI_CONNECTED = 'wifi-connected'          # Connected to a Wi-Fi network.
    WIFI_DISCONNECTED = 'wifi-disconnected'    # Not connected to a Wi-Fi network.
    WIFI_CONNECTED_TO_SSID = 'wifi-connected-to-ssid' # Placeholder for automations checking a specific network.

    # --- Mobile Data States ---
    MOBILE_DATA_ENABLED = 'mobile-data-enabled'    # Mobile data is enabled.
    MOBILE_DATA_DISABLED = 'mobile-data-disabled'  # Mobile data is disabled.
    MOBILE_DATA_CONNECTED = 'mobile-data-connected'# Connected to a mobile data network.

    # --- Bluetooth States ---
    BLUETOOTH_ENABLED = 'bluetooth-enabled'        # Bluetooth radio is on.
    BLUETOOTH_DISABLED = 'bluetooth-disabled'      # Bluetooth radio is off.
    BLUETOOTH_DEVICE_CONNECTED = 'bluetooth-device-connected' # Connected to any Bluetooth device.
    BLUETOOTH_DEVICE_DISCONNECTED = 'bluetooth-device-disconnected' # Not connected to a Bluetooth device.

    # --- Other Connectivity States ---
    HOTSPOT_ON = 'hotspot-on'                  # The Wi-Fi hotspot is active.
    HOTSPOT_OFF = 'hotspot-off'                # The Wi-Fi hotspot is inactive.
    GPS_ENABLED = 'gps-enabled'                # Location services are on.
    GPS_DISABLED = 'gps-disabled'              # Location services are off.
    NFC_ENABLED = 'nfc-enabled'                # NFC is enabled.
    NFC_DISABLED = 'nfc-disabled'              # NFC is disabled.

    # --- Audio & Call States ---
    RINGER_NORMAL = 'ringer-normal'            # Ringer mode is set to normal (sound on).
    RINGER_VIBRATE = 'ringer-vibrate'          # Ringer mode is set to vibrate only.
    RINGER_SILENT = 'ringer-silent'            # Ringer mode is set to silent (no sound, no vibration).
    MEDIA_PLAYING = 'media-playing'            # Audio or video is currently playing.
    MEDIA_STOPPED = 'media-stopped'            # No media is playing.
    HEADSET_PLUGGED = 'headset-plugged'        # Wired headphones are plugged in.
    HEADSET_UNPLUGGED = 'headset-unplugged'    # Wired headphones are unplugged.
    IN_CALL = 'in-call'                        # A phone call (cellular or VoIP) is active.
    IDLE_CALL_STATE = 'idle-call-state'        # No call is active.

    # --- Sensor & Hardware States ---
    CAMERA_IN_USE = 'camera-in-use'            # The camera hardware is active.
    CAMERA_NOT_IN_USE = 'camera-not-in-use'    # The camera hardware is not active.
    DEVICE_STATIONARY = 'device-stationary'    # Device is not moving (based on accelerometer).
    DEVICE_IN_MOTION = 'device-in-motion'      # Device is moving.
    DEVICE_IN_POCKET = 'device-in-pocket'      # Proximity sensor suggests device is in a pocket.
    
    # --- Application & Task States (for your app's logic) ---
    AUTOMATION_RUNNING = 'automation-running'  # A specific automation script is executing.
    AUTOMATION_IDLE = 'automation-idle'        # No automation scripts are running.

class Code(Enum):
    CANCELLED = 'cancelled',
    TIMEOUT = 'timeout',
    SUCCESS = 'success',
    FAILURE = 'failure'
    INAPPROPRIATE_STATE = 'inappropriate-state'

def is_at_home():
    # Firstly checking through wifi, quick and easy way
    at_home = False
    at_home = network.is_at_home_wifi()
    if at_home:
        return True
