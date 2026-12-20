# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id=emp_id;self.name=name;self.department=department;self.base_salary=base_salary
    def calculate_salary(self):return self.base_salary
    def display_info(self):print(self.emp_id,self.name,self.department,type(self).__name__,f'{self.calculate_salary():.2f}')
class FullTimeEmployee(Employee):
    def __init__(self,*args,hra,da,bonus):
        super().__init__(*args);self.hra=hra;self.da=da;self.bonus=bonus
    def calculate_salary(self):return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,*args,hours):super().__init__(*args);self.hours=hours
    def calculate_salary(self):return self.base_salary*self.hours
class Intern(Employee):
    def __init__(self,*args,attendance):super().__init__(*args);self.attendance=attendance
    def calculate_salary(self):return self.base_salary*self.attendance
employees=[FullTimeEmployee(1,'Asha','CSE',30000,hra=5000,da=3000,bonus=2000),PartTimeEmployee(2,'Ravi','IT',500,hours=40),Intern(3,'Neha','CSE',10000,attendance=.9)]
for e in employees:e.display_info()
print('Total expenditure:',sum(e.calculate_salary() for e in employees))
