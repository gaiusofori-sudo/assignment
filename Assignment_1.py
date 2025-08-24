#UEB0600523    JEFFERSON SARSAH

uenr = 5
atomic = 5.0 
habits = "reading"
boolean = True

print(type(uenr))
print(type(atomic))
print(type(habits))
print(type(boolean))


#Task 2
x = 19.99
x = int(x)
print(x)
print(type(x))

y = 50
y = str(y)
print(y)
print(type(y))

z = "50"
z= float(z)
print(z)
print(type(z))


#Task 3
first_name = input("Enter your first name:\n")
surname = input("Enter your last name:\n")
print(f"Hello {first_name} {surname}!")



#Task 4
age = 20
age = str(age)
print("You are "+ age + " years old")
# because you can't concatenate a string and an integer 

#Task 5
favourite_word = input("Enter your favourite word:\n")
repeat = int(input("How many times do you want to repeat it?\n"))
result = " ".join([favourite_word]* repeat)
print(result)


#Task 6
print("Hello
#its a SyntaxError
int("abc") 
#its a ValueError
"age" + 10 
#its a TypeError     
