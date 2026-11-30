#CONDITIONAL EXPRESSIONS
#if elif else ladder
if (a >= 18:)
    print("Eligible")
elif (a < 0:
    print("Negative")
elif a == 0:
    print("Invalid")
else:
    print("Not eligible")
#write a program to print yes  if age entered by a user is equal or greater than 18
age =int(input("enter your age"))
if(age>=18):
   print("yes")
  #if, elif,else ladder
a = int(input("Enter your age: "))

if (a >= 18):
    print("You are eligible")

elif (a < 0):
    print("Don't take negative age")

elif (a == 0):
    print("0 is not valid")

else:
    print("You are not eligible")
  #write a program tp find a greatest if 4 number entered by a user
a1 = int(input("Enter number 1: "))
a2 = int(input("Enter number 2: "))
a3 = int(input("Enter number 3: "))
a4 = int(input("Enter number 4: "))

if (a1 >= a2 and a1 >= a3 and a1 >= a4):
    print("Greatest number is a1:", a1)
elif (a2 >= a1 and a2 >= a3 and a2 >= a4):
    print("Greatest number is a2:", a2)
elif (a3 >= a1 and a3 >= a2 and a3 >= a4):
    print("Greatest number is a3:", a3)
else:
    print("Greatest number is a4:", a4)
  #write a program to find out whethet the student  passed or failed  it requires a total of 40% and at least 30% in each subject to pass..Assume 3 subject and take marks an input from the user.
marks1 = int(input("Enter marks 1: "))
marks2 = int(input("Enter marks 2: "))
marks3 = int(input("Enter marks 3: "))

# 3 subjects ke liye total 300 se divide hoga
total_percentage = (100 * (marks1 + marks2 + marks3)) / 300

if (total_percentage >= 40 and marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    print("You are passed:", total_percentage)
else:
    print("You are failed:", total_percentage)
          
#write a program to check if the comment is spam or nota1 = "buy now"
a2 = "purchase now"
a3 = "click this link"

message = input("Enter a comment: ")

if (a1 in message.lower() or a2 in message.lower() or a3 in message.lower()):
    print("This comment is spam")
else:
    print("This comment is not a spam")
  #write a program to find whether a username contain less than 10 character or not.username = input("Enter your username: ")

if (len(username) < 10):
    print("Your username contains less than 10 characters.")
else:
    print("Your username contains 10 or more characters.")
  #write a program to find out whether a given name is present in a list or not.
l = ["dua", "ashraf", "roubama", "advam"]
name = input("Enter a name: ")

if (name.lower() in l):
    print("Your name is in the list")
else:
    print("Your name is not in the list")


    
