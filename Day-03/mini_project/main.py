from profile import create_profile, display_profile
from skills import add_skill, count_skills, search_skill

name = input("Enter your name: ")
branch = input("Enter your branch: ")

profile=create_profile(name,branch)

skills = []

while True:
    skill = input("Enter a skill or type exit: ")
    if skill.lower() == "exit":
        break
    else:
        add_skill(skills, skill)
        
profile["skills"]=skills
display_profile(profile)

print(f"Your total No. of skills: {count_skills(skills)}")

search=input("Which skill you want to search?: ")

result=search_skill(skills,search)

if result:
    print("Skill Found")
else:
    print("Skill Not Found")