languages = ["Java", "C", "C++", "JavaScript"]

print(languages)

languages.append("Python")
print(languages)

languages.remove("C")
print(languages)

print("Total Languages:", len(languages))

student = {
    "Name": "Yash",
    "Branch": "AI & Data Science",
    "Year": 4,
    "Skills": ["Java", "Python", "SQL"]
}

print("Name:", student["Name"])
print("Skills:", student["Skills"])

student["Goal"] = "GenAI Developer"

print(student)