a = input("Enter your name :")
b = input("Enter your fav language: ")

with open("profile.txt","w") as file:
	file.write("Name: "+a+"\n")
	file.write("language: "+b)
with open("profile.txt","r") as file:
	data=file.read()
	print(data)