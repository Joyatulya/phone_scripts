# This applet will tell me about the different personal reminders that I need to
# act upon.
from datetime import datetime
import frontmatter
from obsidian_note import THOUGHTS_FILE
from interface import notification

with open(THOUGHTS_FILE) as f:
    raw_data = frontmatter.load(f)

content = raw_data.content.split('---')

unreviewed_thoughts_num = len(content)
loads_unreviewed_thoughts = unreviewed_thoughts_num > 10
oldest_thought_date = datetime.strptime(content[0][3:12], "%d %b %y")
time_since = datetime.now() - oldest_thought_date

if loads_unreviewed_thoughts:
    notification(
        f'{unreviewed_thoughts_num} Thoughts awaiting review',
        f'Oldest thought was {time_since.days} days ago'
    )
