my_skills=["Python","Java","Sql","Html","CSS","C++","C"]

print(my_skills)
print(my_skills[0])
print(my_skills[6])

for i in range(7):
    print(my_skills[i])
print(len(my_skills))

my_skills.append("Machine Learning")
print(my_skills)
print("GenAI" in my_skills)

if "GenAI" in my_skills:
    print("GenAI is in my skills list")
else:
    print("GenAI is not in my skills list")
