from utils import run_termux_command

def input_text(title = ''):
    command = ['termux-dialog', '-t', title, '-m']
    res = run_termux_command(command)
    print(f"DEBUGPRINT[25]: notifications.py:5: res={res}")
