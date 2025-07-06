from utils import run_termux_command

def speak(txt : str, pitch = 1.0, rate = 1.0):
    command = ['termux-tts-speak', '-p', str(pitch), '-r', str(rate), txt]
    run_termux_command(command)

