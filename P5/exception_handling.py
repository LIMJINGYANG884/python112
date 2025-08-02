def divide_number(x,y):
    try:
        result = x/y
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None 
    except TypeError:
        print("Invalid Input")
        return None 
    #else will execute when there is no error
    else: 
        print(f"The result of {x} / {y} is {result}")
        return result
    #finally will be always executed
    finally:
        print("Operation Completed")
        
divide_number(3,0)
divide_number("a","b")
divide_number(3,2)

def validate_age(age):
    try:
        if age < 0:
            raise ValueError("Invalid Age")
        elif age < 18:
            print("User is lesser than 18")
        else:
            print("User is lesser an adult")
    except ValueError as e:
        print(f"Error occured: {e}")
        
validate_age(-5)
validate_age(25)
            