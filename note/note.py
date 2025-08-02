#expression 
3+5

#print statement
print(3+5)

#priny multiple values
print("Hello","Everyone",123,3.14)

#print formatted string
name = "Alice"
age = 30

#f string is much faster, and it is more readable
print(f"My name is {name}, and I am {age} year old")

#format is a bit slower, but it is backward compatible 
print("My name is {}, and I am {} year old".format(name,age))

#print a list
my_list = [0,1,2,3,4]
print("My list:",my_list)

#escape characters
print(" \"Hello World\" ") # "Hello world"

#alt shift down to copy to next line
print(' \'Hello World\' ') # "Hello world"

print("Hello\nWorld") #Hello
                      #World 
                      
print("Hello\tWorld") #Hello    World

#identifier rules
#1. must start with a letter (a-z), or underscore_
#2. it can contain letter, number, and underscore
#3. cannot be reserved keyword etc: for, list, if
#4. case-sensitive: my_VAR adn my_var is different


#1st_category #invalid 
second_category = "Food"

#naming conventions 
#variable name should follow snake case
student_name = "Bob" #snake case for python
#camel case
studentName = " " #camel case #! not following convention!!
 
 #class should follow camel case
class StudentProfile: 
    def __init__(salf, name, age): #function should follow snake case
        self.name = name
        self.age = age
        
#constant
API_KEY = "sadsahuio121322"

#type function
print(type(3)) #class int
print(type(3.14)) #class float
print(type("hello")) #class str

#single line comment 
'''
Multiple line comment 
second line
this thing will not execute
'''

#indentation is very important 
#        student_name = "Ong" #error!

name = input("Enter your name:")
try:
    age = int(input("Enter your age:"))
except ValueError:
    print("Please enter a valid nuber")
except Exception as ex:
    print(f"Error: {ex}")
    
num_str = "123"
num_int = int(num_str) #123
num_float = float((num_str)) #123.0

#power
num = pow(2,3) #2^3 = 8

    