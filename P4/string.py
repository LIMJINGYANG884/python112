# f string
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")

# random
import random

print(random.randint(1, 10))

# alt + shift + f to foamat code

#concat string
greeting = "Hello"
name = "Alice"
print( greeting+" "+ name )

# multi line string 
multi = """
multi 
line
string
"""

print(multi)

#string is an object
print(type(multi)) # <class 'str'>

# repeat a string 
str= "Hello!" * 3
print(str)  

# length of string
str = "hello"
print(len(str))  # output:5

#index of string
str = "hello"
print(str[0])  # h
print(str[-1])  # o
print(str[len(str)-1]) # o

# slicing
str = "python is fun"
#start: stop: step
print(str[1:5])  # ytho
print(str[1:8:2])  # yhni
print(str[::2])  # pto sfn

#traversing 
str = "python is fun"
for c in str:
    print(c)
    
for i, char in enumerate(str):
    print(i,char)
    
# check if is character exists
print("h" in str)   # True
print("x" in str)   # False

#string methods 
def getName():
    return "Ong"

class Student:
    #method
    def getName():
        return "Ong"
    
sleepy = "I m sleepy"
print(sleepy.find("m")) #3
print(sleepy.find("x")) # -1 (not found)

#upper and lowercase
print(sleepy.upper()) # I M SLEEPY
print(sleepy.lower()) # i m sleepy

energetic = "i m Energetic"
#capitalize
print(energetic.capitalize())  # I m energetic
#title 
print(energetic.title())  # I m energetic

#strip
str = " hello everyone "
print(str.strip())  # "hello everyone"
print(str.lstrip())  # "hello everyone "
print(str.rstrip())  # " hello everyone"


#replacing
str = "hello everyone"
print(str.replace("hello", "hi"))  # hi everyone

#split
str = "apple,banana,cherry"
print(str.split(","))  # ["apple", "banana", "cherry"]

str = ["apple", "banana", "cherry"]
print("".join(str)) 
#join only work with string
number = [0, 1, 2, 3]
#print("".join(number)) error
#str =  "".join(str(n) for n in number ) #todo

#isdigit 0-9
print("123".isdigit())  # True
# is alpha a-z A-Z
print("abc".isalpha())  # True
# isalnum 0-9 a-z A-Z 
print("abc123".isalnum())  # True 
print("abc123.".isalnum())  # True 

#print format 
# < left align 
# > right align
# ^ center align
# 15s : string, 15 char length
# .2f: 2 deciamal place
# 15,2f: 15 char length, 2dp
print(f"{'Temperature':<15s} : {25:.2f} Celsius")

