a = input("Enter your name :")

with open("user.txt","w") as file:
	file.write("Name: "+a+"\n")

with open("user.txt","r") as file:
	data=file.read()
	print(data)