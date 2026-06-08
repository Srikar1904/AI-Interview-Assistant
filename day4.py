resume = {
    "name": input("What is your name? "),
    "branch": input("What is your branch? "),
    "cgpa": float(input("What is your CGPA? ")),
    "skills": []
}

n = int(input("How many skills do you have? "))

for i in range(n):
    skill = input(f"Enter skill {i+1}: ")
    resume["skills"].append(skill)

print("\nResume Summary")
print("Name:", resume["name"])
print("Branch:", resume["branch"])
print("CGPA:", resume["cgpa"])

print("Skills:")
for skill in resume["skills"]:
    print("-", skill)
total_skills = len(resume["skills"])
print("Total skills:", total_skills)