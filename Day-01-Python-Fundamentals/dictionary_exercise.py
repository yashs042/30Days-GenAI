my_profile={
	 "name":"yash",
	 "age":"22",
	 "branch":"Ai&DS",
	 "Current_Skill":"GenAI",
	 "Dream_Job":"Generative AI Role"
		}
print(my_profile["name"])
print(my_profile["Dream_Job"])

for key, value in my_profile.items():
    print(key, ":", value)