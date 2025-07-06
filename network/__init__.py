from utils import run_termux_command

HOME_WIFIS = set([
'V-Wifi-5GHz', 'V-Wifi-2.4GHz',
])

def get_wifi_set():
    networks = run_termux_command(['termux-wifi-scaninfo'])['stdout']
    wifis = [net['ssid'] for net in networks]
    return set(wifis)

def get_current_wifi():
    wifi = run_termux_command(['termux-wifi-connectioninfo'])['stdout']
    return wifi['ssid']

def is_at_home_wifi():
    wifis = get_wifi_set()
    return len(HOME_WIFIS.intersection(wifis)) > 0
