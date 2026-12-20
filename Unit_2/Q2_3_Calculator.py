# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 2
# Question Number: 2.3

import math
class NegativeSqrtError(Exception):pass
def calculate(op,x,y=0):
    if op=='+':return x+y
    if op=='-':return x-y
    if op=='*':return x*y
    if op=='/':return x/y
    if op=='pow':return math.pow(x,y)
    if op=='sqrt':
        if x<0:raise NegativeSqrtError('Negative square root')
        return math.sqrt(x)
    if op=='log':return math.log(x)
    if op in ('sin','cos','tan'):return getattr(math,op)(x)
    raise ValueError('Unknown operation')
history=[]
while True:
    op=input('+ - * / pow sqrt log sin cos tan (radians), exit: ')
    if op=='exit':break
    try:
        x=float(input('x: '));y=float(input('y: ')) if op in ('+','-','*','/','pow') else 0
        result=calculate(op,x,y)
    except (ValueError,ZeroDivisionError,OverflowError,NegativeSqrtError) as e:print('Error:',e)
    else:
        history.append(dict(operation=op,x=x,y=y,result=result));print(result)
    finally:print('Audit: attempt finished')
print('History:',history)
