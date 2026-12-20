# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 1
# Question Number: 1.3

def grade(p):
    return 'A' if p>=90 else 'B' if p>=75 else 'C' if p>=60 else 'D' if p>=40 else 'F'
n=int(input('Number of students: '))
if n<=0: raise ValueError('Enter positive count')
students=()
for _ in range(n):
    roll=input('Roll: '); name=input('Name: ')
    marks=tuple(float(input(f'Subject {i+1}: ')) for i in range(4))
    if any(not 0<=m<=100 for m in marks): raise ValueError('Marks must be 0-100')
    students+=((roll,name,marks),)
for roll,name,marks in students:
    print(f'{roll} {name}: total={sum(marks):.2f}, percentage={sum(marks)/4:.2f}, grade={grade(sum(marks)/4)}')
ranked=sorted(students,key=lambda s:sum(s[2]),reverse=True)
print('Topper:',ranked[0][1],'Lowest:',ranked[-1][1])
print('Subject averages:',tuple(sum(s[2][i] for s in students)/n for i in range(4)))
print('Passing all:',sum(all(m>=40 for m in s[2]) for s in students))
print('Ranked names:',tuple(s[1] for s in ranked))
