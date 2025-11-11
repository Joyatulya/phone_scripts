import random
from important_files import QUOTES_FILE
from interface.notifications import notification

with open(QUOTES_FILE) as f:
    text = f.readlines()

content = text[6:]
quote = random.choice(content)[1:]

notification('Quote', quote)
