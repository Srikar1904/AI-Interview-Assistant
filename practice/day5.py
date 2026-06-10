#file = open("notes.txt", "w")
#file.write("Hello Buddy!")
#file.close()
#file = open("notes.txt", "r")
#content = file.read()
#print(content)
#file.close()

name = input("What is your name? ")
branch = input("What is your branch? ")
cgpa = input("What is your CGPA? ")

with open("resume.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Branch: {branch}\n")
    file.write(f"CGPA: {cgpa}\n")