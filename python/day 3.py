'''for i in range(2):
    for j in range(2):
        print(i,j)'''
'''for i in range(3):
    for j in range(2):
        print(i,j)'''
'''for i in range(2):
    for j in range(3):
        print(i,j)'''
'''for i in range(5):
    for j in range(5):
        print("*")'''
'''for i in range(1,6    ):
    for j in range(i):
        print("*",end="")
    print()'''
'''for i in range(5,0,-1):
    for j in range(i):
        print("*",end="")
    print()'''
'''def add(num1,num2):
    total=num1+num2
    print(total)

add(2,4)
add(5,6)
add(12,10)'''
'''
def add(num1,num2):
    total=num1+num2
    return total

add(2,4)
add(5,6)
add(12,10)
'''
'''
def calc_total(lst):
    sum=0
    for n in lst:
        sum+=n
    return sum
print(calc_total([1,2,3,4,5]))
'''
'''
def search_lst(lst,target):
    if target in lst:
        print("Value present in the given list")
    else:
        print("Value not present in the given list")
search_lst([3,4,5,6],1)
'''
'''
def div_num(lst):
    if i%3==0 in lst:
        print("Fizz")
    elif if i%5==0 in lst:
        print("Buzz")
'''
'''
def get_data(*data):
    print(data)
    
get_data(2,3,1,4,5)
'''
'''
def profile(name,age=17):
    print("My Name is",name,". Age is",age)

profile ("Harini")
'''
'''
def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)

print(fact(5))
'''
'''
exp=lambda x,y,z:x+y+z
print(exp(5,5,5))
'''
'''
lst=[1,2,3,4,5]
mul_by_5=list(map(lambda x:x*5,lst))
print(mul_by_5)
odds=list(filter(lambda x:x%2==1,lst))
print(odds)
even=list(map(lambda x:x*2,lst))
print(even)'''
'''
lst=[1,2,3,4,5]
even=list(map(lambda x:x*2,lst))
print(even)
'''

def hello():
    x=5

hello()
print(x)
