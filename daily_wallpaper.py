from datetime import date
from utils import run_termux_command
import sys

if __name__ != '__main__':
    sys.exit(0)

NASA_API_KEY = 'BsaiZLSlW1YXfhOj3VOT1rO60wpv9ltf9TedraAH'
NASA_URL = 'https://api.nasa.gov/planetary/apod?api_key=' + NASA_API_KEY

command = [
    'curl',
    NASA_URL
]

res = run_termux_command(command)

if not res['success']:
    sys.exit(1)

data = res['stdout']
title = data['title']
content = data['explanation']
url = data['hdurl']

run_termux_command([
    'termux-wallpaper',
    '-u',
    url
])

run_termux_command([
    'termux-notification',
    '-t',
    title,
    '-c',
    content,
])
