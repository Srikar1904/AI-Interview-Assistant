import json

resume = {
    "name": "Srikar",
    "branch": "CSE",
    "cgpa": 8.5
}

with open("resume.json", "w") as file:
    json.dump(resume, file, indent=4)
import json

with open("resume.json", "r") as file:
    data = json.load(file)

print(data)
print(data["name"])


resume = {
    "name": 'Sri',
    "branch": 'CSE',
    "cgpa": 8.5,
    "skills": ["Python", "SQL", "AI"]
}

with open("resume.json", "w") as file:
    json.dump(resume, file, indent=4)
with open("resume.json", "r") as file:
    data = json.load(file)
print(data)