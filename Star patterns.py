#write  a  program to print the star pattern
n=int(input("enter a number:"))
for i in range (1,n+1):
       print("*" * (2*i-1), end=" ")
       print(" ")
#write a program to calculate a factorial of a given number using for loop
#Factorial
#5!=1×2×3×4×5
n = int(input("Enter a number: "))
product = 1

for i in range(1, n + 1):
    product = product * i

print(f"The factorial of {n} is {product}")

n = 5
width = 2 * n - 1  # Aakhri line ke stars ki total chaudai (5 ke liye 9)

for i in range(1, n + 1):
    stars = "*" * (2 * i - 1)
    print(stars.center(width))
n = 3  # Aap isko 5 ya koi bhi number rakh sakte hain

for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "*" * (2 * i - 1)
    print(spaces + stars)

for i in range(1,4):
       print("*" * i)
 
for i in range(2,0,-1):
       print("*" * i)

n=int(input("enter a number:"))

for i in range (1,n+1):
    spaces=(" ") * (n-i)
    stars="*" *(2*i-1)
    print(spaces+stars)

for i in range(3, 0, -1):
    print(" " * (3 - i) + "*" * i)

for i in range(1,2,3):
    print(" " * (3 - i) + "*" * i)
  n=int(input("Enter a number:" ))
  
for i in range (1,n+1):
          print(" "*(n-i), end=" " )
          print("*" *( i ),end=" " )
          print(" ")a
  #program for n numbers like we multiply stars (i) times
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * ( i ), end="")
    print("")

#program for odd numbers like we mulyiplh stars (2*i-1) times:
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2*i-1), end="")
    print("")

n=int(input ("Enter a number:"))
for i in range (1,n+1):
    if (i==1 or i==n):
        print("*" *n)
    else:
        print("*" , end="")
        print(" " *(n-2), end="")
        print("*" , end="")
    print("")
    
#write a program to pri t a table usong for loop im reverse order
n=int(input("Enter a number:"))
for i in range (1,11):
    print(f"{n} × {11-i} = {n*(11-i)}")
    
  
  
