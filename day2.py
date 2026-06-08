skills = []
name=input("What is your name? ")
branch=input("What is your branch? ")
n = int(input("How many skills? "))

for i in range(n):
    skill = input(f"Enter {i+1} skill: ")
    skills.append(skill)

print(f"Name: {name}")
print(f"Branch: {branch}")
print("Skills:")
for i, skill in enumerate(skills, start=1):
    print(f" {i}. {skill}")
print(f"Total skills: {len(skills)}")