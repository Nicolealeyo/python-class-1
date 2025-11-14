

# Simple program to demonstrate break with while loop

count = 1

while count <= 10:
    print("Number :", count)
    
    if count == 5:
        print("Loop stopped because count is", count)
        break   # Exit the loop when count is 5
    
    count += 1

print("Loop has ended.")
print()



#using continue statements
count = 0

while count < 5:
    count += 1
    
    if count == 3:
        print("Skipping number 3")
        continue  
    
    print("Number:", count)

print("Loop has ended.")


