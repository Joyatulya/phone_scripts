from utils import run_termux_command

def authenticate_fingerprint():
    res = run_termux_command(['termux-fingerprint'])
    print(f"DEBUGPRINT[24]: __init__.py:4: res={res}")

