# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 4
# Question Number: 4.1

from pathlib import Path
from collections import Counter
from datetime import datetime,timedelta
import re
p=Path(__file__).resolve().parent
levels=['INFO','WARNING','ERROR'];messages=['Request completed','Disk space low','Connection failed']
with (p/'server.log').open('w') as f:
    for i in range(24):f.write(f'{datetime(2026,1,1)+timedelta(minutes=i)} {levels[i%3]} {messages[i%3]}\n')
with (p/'server.log').open() as f:text=f.read()
lines=text.splitlines();words=re.findall(r'\b\w+\b',text.lower());counts=Counter(line.split()[2] for line in lines)
report=f'Lines: {len(lines)}\nWords: {len(text.split())}\nCharacters: {len(text)}\nSeverity: {dict(counts)}\nTop words: {Counter(words).most_common(5)}\n'
with (p/'report.txt').open('w') as f:f.write(report)
with (p/'audit.txt').open('a') as f:f.write(f'{datetime.now().isoformat()} Analysis completed\n')
print(report)
