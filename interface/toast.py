from utils import run_termux_command


def toast(text):
    run_termux_command([
        'termux-toast',
        text
    ])
