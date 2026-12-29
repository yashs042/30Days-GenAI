import json

dictionary={
    "name":"yash",
    "branch":"AI & DS",
    "year":2027,
    "skills":["Java","C++","Python"],
    "career":"IT",
    "goal":"GenAI"
    }

data = json.dumps(dictionary,indent=4)

print(data)

student=json.loads(data)
print(student)
print(student["career"])
print(student["goal"])
print(student["skills"][0]) 
 
student["skills"].append("SQL")
print(student)
 