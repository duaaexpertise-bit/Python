#write a program to print a multiplication table  of a given number using for loop.
n=int(input("enter a number: "))

for i in range(1,11):
    print(f"{n} * {i}")

#Also write a program to print multiplication tablr for a given n7mber using while loop
n=int(input("enter a number:"))

i=1
while (i<11):
    print(f"{n}*{i}")
    i+=1

#write a program to greet all tge persons names store in list "l"  and which starts with "s"
l=["amna","shaista","sara","sheela]"]
for name in l:
    if (name.startswith("s")):
        print(f"hello {name}")

#write a ptogram to find the sum of natural number using while loop.
a=int(input("enter a number:"))
i=0
sum=0
while (i<a):
    sum+= i
    i+=1
           print(sum)
    
    #write a program to find whether a given number is prime or not.
if n <= 1:
    print("Number is not prime")
else:
    for a in range(2, n):
        if n % a == 0:
            print("Number is not prime")
            break
    else:
        print("Number is prime")
#seperate
while i <= n:
    sum += i
    i += 1
    print(sum)  # <-- Yahan aage 4 spaces hain, isliye yeh loop ke andar hai
n = int(input("enter a number: "))
i = 1
sum = 0
while i <= n:
    sum += i
    i += 1
print(sum)
#fact
a= int(input("enter a number: "))
i = 1
sum = 0
while i <= a:
    sum += i
    i +=1
    print(sum)
    # If you see, the upper print's output is direct because the print statement is outside the while loop.
# Meanwhile,
     # the lower print's output shows every step of the sum: (0+1=1), (1+2=3), (3+3=6), (6+4=10), (10+5=15), (15+6=21), (21+7=28)

