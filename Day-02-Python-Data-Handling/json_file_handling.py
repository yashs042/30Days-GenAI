import json

dictionary={
    "name":"yash",
    "branch":"AI & DS",
    "year":2027,
    "skills":["Java","C++","Python"],
    "career":"IT",
    "goal":"GenAI"
    }
    
with open("profile.json","w") as file:
        json.dump(dictionary,file,indent=4)

print("Data Saved!!!")
          
with open("profile.json","r") as file:
        student = json.load(file)
        
print(student["name"])
print(student["career"])      
        
student["skills"].append("SQL")

with open("profile.json","w") as file:
        json.dump(student,file,indent=4)
print("Data Saved!!!")
        