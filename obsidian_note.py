import sys
from interface.dialog import input_text_dialog
from interface.toast import toast
import logging

logging.basicConfig(
    level=logging.INFO,
    filename='logs/applets/obsidian_note.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s', # The format of the log message
    datefmt='%Y-%m-%d %H:%M:%S'
)

def main():
    res = input_text_dialog(title='What is going on your mind?')
    if not res['success']:
        logging.error('Error happened')
        sys.exit(1)
    toast(res['text'])
    logging.info('Program Ran Successfully')
    sys.exit(0)

if __name__ == '__main__':
    main()
