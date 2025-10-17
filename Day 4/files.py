'''f=open('data.txt','w')
f.write("The text is written")

f=open('data.txt','a')
f.write(" and it is verified")

f=open('data.txt','a')
f.write(" It is good")

f_new=open("data_new.txt",'x')'''
'''
image=open('sun.png','rb')
img_bin_data=image.read()

copy_image=open('sun.png','wb')
copy_image.write(img_bin_data)
image.close()'''
'''
import os
os.remove("sun_copy.png")'''
'''
try:
    x=5
    print(x)
except:
    print("Something went wrong")'''
'''
try:
    lst=[3,4,7,8]
    lst[6]
except IndexError:
    print("index error")
print(lst)'''
'''
lst=[5,4,3,6,7]
lst[10]
print(lst)
'''
'''
class Employee:
    def __init__(self,name,age,salary):
        self.name=name 
        self.age=age
        self.salary=salary
    def get_details(self):
        print("The Employee name is",self.name,"Salary",self.salary)

e1=Employee("Saravana",23,25000)
e2=Employee("Ganesh",24,27000)
e1.get_details()
e2.get_details()    
   '''

class Student:
    def __init__(self,name):
        self.name=na me 
    def get_marks(self):
        print("The Name is",self.name)

s1=Student("Saravana",23,25000)
s2=Student("Ganesh",24,27000)
s1.get_marks()
s2.get_marks()   