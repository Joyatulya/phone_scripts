import subprocess
import json
from utils import run_termux_command

HOME_COORDINATES = (53.344942374279476, -1.2263513078264938)
command = ['termux-location']

def get_current_location():
    result = run_termux_command(command)
    print(f"DEBUGPRINT[8]: __init__.py:9: result={result}")
    location = result['stdout']
    return (location['latitude'], location['longitude'])

