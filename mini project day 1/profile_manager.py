class Developer:
	def __init__(self,name,lang,exp):
		self.name=name
		self.lang=lang
		self.exp=exp
try:        
    a=input("Enter your name: ")
    b=input("Enter your lang: ")
    c=int(input("Enter your exp: "))
    s1=Developer(a,b,c)

    with open("developers.txt","w") as file:
            file.write("Name: "+a+"\n")
            file.write("Language: "+b+"\n")
            file.write("Experience: "+str(c)+"\n")
    
    i = int(input("Do you want to add more data ??\n 1.Yes \n 2.No\n"))
    end=2

    while i!=end:
        d=input("Enter your name: ")
        e=input("Enter your lang: ")
        f=int(input("Enter your exp: "))
        s2=Developer(d,e,f)
        with open("developers.txt","a") as file:
                file.write("Name: "+d+"\n")
                file.write("Language: "+e+"\n")
                file.write("Experience: "+str(f)+"\n")
        i = int(input("Add more data? 1.Yes 2.No: "))        
    print("Come back again!!!!")
	
except ValueError:
    print("Please enter a proper valid number")

except ZeroDivisionError:
    print("You cannot divide by zero")

with open("developers.txt","r") as file:
    data=file.read()
    print(data)