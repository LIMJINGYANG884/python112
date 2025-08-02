print(int(True)) # 1 
print(int(False)) # 0

print(bool(0)) # False
print(bool(1)) # True
print(bool(-1)) # True
#anything other than 0 is True
print(bool(3.14)) # True

print(1>2) #printing an expression

# One way if statement
if 1>2 :
    print("One is more than Two")
    
#two way: if-else
if 1>2:
    print("One is more than two")
else:
    print("One is not greater than two")
    
def is_weak_password(password):
    if len(password) < 8:
        return True
    else:
        return False
    
def better_is_weak_password(password):
    return len(password) < 8

# alt shift down 
print(is_weak_password("123456"))  # True
print(is_weak_password("12345678"))  # False

#tenary operator
# $isWeakPassword = (str_len($password) < 8) ? true : false;

password = "123456"
#conditional expression 
is_weak_password = True if len(password) < 8 else False
is_weak_password = "t" if len(password) < 8 else "f"

def is_strong_password(password):
    if len(password) <8: 
        return False
    elif any(p.isdigit() for p in password) and any(p.isalpha() for p in password):
        return True
    else:
        return False

print(is_strong_password("aA1234567"))  # True

#switch case
day = "Wednesday"
match day: 
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday": 
        print("Weakday")
    case "Saturday" | "Sunday": 
        print("Weekend")
    case _: #wildcard
        print("Invalid")
        
age = 17
match age:
    case _ if age < 13:
        print("G or PG only")
    case _ if age < 17:
        print("PG-13 allowed")
    case _ if age < 18:
        print("R allowed with parent")
    case _: 
        print("All movies allowed") 
        
# little test with any? 
numbers = [0,1, 2, 3, 4, 5]
print(any(n%2 !=0 for n in numbers))  # False

# git config --global user.name "Win Khean"
# git config --global user.email "yong@gmail.com"
# test test