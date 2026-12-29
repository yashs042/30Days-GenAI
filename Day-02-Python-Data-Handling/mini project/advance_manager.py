import json

a= input("Enter your name: ")
b= input("Enter your branch: ")
c= int(input("Enter your year: "))
d = input("Enter your skills: ").split()
e= input("Enter your goal: ")

dictionary={
    "name":a,
    "branch":b,
    "year":c,
    "skills":d,
    "goal":e
    }

with open("dev_profile.json","w") as file:
	json.dump(dictionary,file,indent=4)
print("DATA SAVED..\n")

with open("dev_profile.json","r") as file:
	student=json.load(file)
	
print(student)

while True:
    add = input("Enter another skill or type exit: ")

    if add.lower() == "exit":
        break

    student["skills"].append(add)
with open("dev_profile.json","w") as file:
	json.dump(student,file,indent=4)
print("DATA SAVED AGAIN..\n")

	
