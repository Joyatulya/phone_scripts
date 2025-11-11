from important_files import TASKS_FILE
import frontmatter
import re
from datetime import datetime

try:
    with open(TASKS_FILE) as f:
        data = frontmatter.load(f).content
    latest_data = re.split(r'^#\s', data, flags= re.MULTILINE | re.DOTALL)[-1]
    # current_month = datetime.now()
    latest_month = latest_data.splitlines()[0] 
    latest_week = latest_data.split('##')[-1]
    print(latest_month, latest_week)
except Exception as e:
    raise e
