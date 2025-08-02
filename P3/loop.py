#for loop

range(5) #0,1,2,3,4
for i in range(5):
    print(i)
    
names = ["Alice", "Bob", "Charlie"]
#enumerate enum
for i, name in enumerate(names):
    print(f"Index: {i}, Name: {name}")    
    
#range(start, stop, step)
for i in range(0,10,2):
    print(i)  
    
# while loop    
count = 0
while count < 5:
    print(count)
    count += 1
    
#do while loop (python dont have :( 
count = 0
while True: 
    print(count)
    count+=1
    if(count>5):
        break  