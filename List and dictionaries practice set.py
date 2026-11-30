#PRACTIE DET DICTIONARIES AND SETS
#Write  a program to create a dictionary of urdu words as tgeir english translation. orovide iser with an option to look ot up.
words={
"madad":"help",
"kursi":"chair",
"shalwar":"skirt"}
word=input("Enter a word you want meaning of: ")
print(words[word])
#write a ptogram to input eight number from the user and display all the unique number(once)
s=set()
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
n=input("enter a number: ")
s.add(int(n))
print(s)
#Can we have a set with 18(int) and '18'(str)as value in it.
s=set()
s.add(18)
s.add("18")
print(s)
#what will be the length of this set
s=set()
s.add(20)
s.add(20.0)
s.add("20")
print(len(s))
#write an empty dictionary.Allow 4 fruends to enter their faviurite language as value and use key as their names.Assume that the nanes are unique.
d={ }
name=input("enter friends name: ")
lang=input("enter language name: ")
d.update({name:lang})
name=input("enter friends name: ")
lang=input("enter language name: ")
d.update({name:lang})
name=input("enter friends name: ")
lang=input("enter language name: ")
d.update({name:lang})
name=input("enter friends name: ")
lang=input("enter language name: ")
d.update({name:lang})
name=input("enter friends name: ")
lang=input("enter language name: ")
d.update({name:lang})
print(d)
#Can u change the values inside a list which is contained in set s?
s={6,7,8,"duaa",[1,2]}
