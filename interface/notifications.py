from utils import run_termux_command

def notification(title : str, content : str = ''):
    command = ['termux-notification', '-t', title, '-c', content]
    res = run_termux_command(command)
    print(f"DEBUGPRINT[25]: notifications.py:5: res={res}")
