'''def value(lst,target):
    if target in lst:
        print("The target value is present")
    else:
        print("The target value is not present")

        
value([1,2,3,4,5],4)'''


'''a=int(input("Enter a number"))
f=1
for i in range(1,a+1):
        f=f*i
print("The factorial of is:" ,f)'''

'''num=[1,2,3,4,5,6]
sum=0
for i in num:
    if i %2==0:
        sum=sum+i*i
print("Sum of squre of even numbers",sum)'''        

'''str="banana" 

count=0
for i in str:
    if i=='b':
        count+=1
print("The number of occurence of character 'n' is : ",count)'''       

def is_palindrome(s):
    if s==s[::-1]:
        print("palindrome")
    else:    
          print("not palindrome")
str1="malayalam"
is_palindrome(str1)
