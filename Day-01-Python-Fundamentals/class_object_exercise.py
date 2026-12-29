class Developer:
	def __init__(self,name,lang,exp):
		self.name=name
		self.lang=lang
		self.exp=exp

s1=Developer("yash","Java",2)
s2=Developer("rahul","python",3)

print(s1.name, s1.lang, s1.exp)
print(s2.name, s2.lang, s2.exp)