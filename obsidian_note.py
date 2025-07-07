import sys
from interface.dialog import input_text_dialog
from interface.toast import toast
import logging
from datetime import datetime
from pathlib import Path

from states import Code

# --- Setup Logging ---
# Establishes a log file to record script execution, errors, and info.
log_file_path = '/data/data/com.termux/files/home/logs/applets/obsidian_note.log'
logging.basicConfig(
    level=logging.INFO,
    filename=log_file_path,
    filemode='a',  # 'a' for append
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# HACK: Python & Termux sees the directories differently. I was previously going
# by /data/data route but that just didn't work at all.
BASE_PATH = Path('/storage/emulated/0/Second Brain /1. Rough')
THOUGHTS_FILE = BASE_PATH /  "Thoughts.md"

def main():
    """
    Main function to capture a thought and append it to the thoughts file.
    """
    # 1. Get input from the user via a dialog box.
    res = input_text_dialog(title='What is on your mind?')

    if not res.get('success') and res['code'] == Code.CANCELLED:
        error_message = 'Input was cancelled.'
        logging.warning(error_message)
        toast(error_message)
        sys.exit(1)

    # 2. Handle unsuccessful input (e.g., user cancelled).
    if not res.get('success'):
        error_message = 'Input faced an error.'
        logging.error(error_message)
        toast(error_message)
        sys.exit(1)

    my_note = res['text']
    
    today = datetime.today().strftime('%d %b %y - %H:%M') # Using %b for abbreviated month name (e.g., Jul)
    separator = '\n---\n'
    header = f"{separator}## {today}"
    content_to_append = f"\n{header}\n{my_note}\n"

    # 4. Append the formatted note to the file.
    try:
        # The 'with' statement ensures the file is automatically closed.
        # 'a' mode creates the file if it doesn't exist and appends if it does.
        with open(THOUGHTS_FILE, 'a', encoding='utf-8') as f:
            f.write(content_to_append)
        
        success_message = 'Note added successfully.'
        logging.info(success_message)
        toast(success_message)

    except IOError as e:
        # Handle potential file system errors (e.g., permissions).
        error_message = f"File system error: {e}"
        logging.error(error_message)
        toast(error_message)
        sys.exit(1)

    sys.exit(0)

if __name__ == '__main__':
    main()
