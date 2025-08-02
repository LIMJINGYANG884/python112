#recap
number_list = [1,2,3,4]
#list comprehension
#suqare everything
# <expression. for <item> in <iterable> if <?condition>
square_number_list = [n**2 for n in number_list]
print(square_number_list) #[1,4,9,16]
#condition
square_odd_number_list = [n**2 for n in number_list if n % 2 != 0]
print(square_odd_number_list) # [1,9]

#tuple - immutable collection 
coordinate = (10,30)
rgb_color = (255,128,0)

#list is mutable 
coordinate_list = [10,30]
coordinate_list[0] = 20 # [20,30]
# ctrl + / to comment 
# coordinate[0] = 20 #TypeError

#tuple unpacking 
def get_name_age():
    return ("Alice", 30) # bracket is optional but recommended 

name, age = get_name_age()
print(f"name: {name}, age: {age}")

#multiple assignment
x , y = 1, 2

# elegant swap variable
x, y = y, x 

#when tuple? when list?
# tuple: fixed data set (coordinate, rgb, db record)
# list: when u need to change the data

#sets - unordered collection, unique elements 
unique_number =  {1, 2, 3, 4, 5}
number_list = [1,2,2,3,4,5,5]
unique_number_set = set(number_list) #remove duplicate

#set operation 
set_a = {1,2,3}
set_b = {3,4,5}

intersection = set_a & set_b # {3}
union = set_a | set_b # {1,2,3,4,5}
difference = set_a - set_b # {1,2}
symmetric_difference = set_a ^ set_b # {1,2,4,5}

# when set? when list? 
# 1. when u need unique element 
# 2. when u need set operation 
# 3. when u need faster lookup operation (add,find,remove) \
    
number_set = {1,2,3,4,5}
input = 3 
print(input in number_set)

# dictionary - key-value pairs
student_grade = {"Alice": 85, "Bob":65, "Charles":90}
input = "Alice" #example input
print(student_grade[input]) # 85

#dict operation 
student_grade["David"] = 60 #add
student_grade["Alice"] = 75 #modify

#dictionary comprehension

#list
string_list = ["a", "b", "c", "d"]
#output: aa ba ca da
formmated_string_list = [s+ "a" for s in string_list]
print(formmated_string_list)

#dictionary comprehension
student_grade = {"Alice": 85, "Bob":65, "Charles":90}
upper_student_grades = {name.upper(): grade for name, grade in student_grade.items()}
print(upper_student_grades)
#expression: name.upper():grade
    #key = name.upper()
    #value = grade
#looping: for name, grade in student_grades.items()
#condition: n/a


#quiz:
#expected output: name: lower case, grade: +5 mark
student_grade = {"Alice": 85, "Bob":65, "Charles":90}
modified_student_grade = {
    name.lower(): grade + 5 for name, grade in student_grade.items()
}
print(modified_student_grade)

#zip - merge multiple list into one dict
name = {"Alice", "Bob", "Charles"}
age = [25,18,30,50]
combine = dict(zip(name, age))
print(f"{combine}")
# take the shortest list, whatever remaining will be ignored
# {'Charles': 25, 'Alice': 18, 'Bob': 30}
