# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 1
# Question Number: 1.2

import re
text=input('Paragraph: ')
words=re.findall(r"\b\w+\b",text)
print('Words:',len(words),'Sentences:',len([s for s in re.split(r'[.!?]+',text) if s.strip()]))
for label,test in [('Uppercase',str.isupper),('Lowercase',str.islower),('Digits',str.isdigit),('Spaces',str.isspace),('Symbols',lambda c:not c.isalnum() and not c.isspace())]:
    print(label,sum(test(c) for c in text))
print('Palindromes:',[w for w in words if w.lower()==w.lower()[::-1]])
print('Reversed words:',[w[::-1] for w in words])
print('Masked preview:',re.sub(r'[\w.+-]+@[\w.-]+|\d{10}',lambda m:m.group()[:2]+'*'*(len(m.group())-2),text))
p=input('Password: ')
rules=[len(p)>=10,any(c.isupper() for c in p) and any(c.islower() for c in p),any(c.isdigit() for c in p),any(not c.isalnum() and not c.isspace() for c in p),not any(c.isspace() for c in p)]
for label,ok in zip(['Length','Mixed case','Digit','Symbol','No spaces'],rules): print(label,ok)
print('Strength:',sum(rules),'/5')
