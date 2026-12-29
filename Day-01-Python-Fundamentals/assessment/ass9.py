class Car:
    def __init__(self,brand,model,ps):
        self.brand=brand
        self.model=model
        self.ps=ps

s1=Car("audi","Q8",450000)
s2=Car("Kia","Sonnet",250000)

print(s1.brand,s1.model,s1.ps)
print(s2.brand,s2.model,s2.ps)
