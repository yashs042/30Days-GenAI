numbers = [12, 45, 67, 22, 89, 34, 90, 11, 56]

great = [n for n in numbers if n>50]
print(great)

even = [n for n in numbers if n%2==0]
print(even)

sqr = [n*n for n in numbers]
print(sqr)

string = [str(num) for num in numbers]
print(string)

odd = [n*2 for n in numbers if n%2!=0]
print(odd)
