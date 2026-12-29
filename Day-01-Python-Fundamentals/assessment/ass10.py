numbers = []

for i in range(5):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)

largest = max(numbers)
smallest = min(numbers)
average = sum(numbers) / len(numbers)

print("\nResults:")
print(f"Numbers entered: {numbers}")
print(f"Largest number: {largest}")
print(f"Smallest number: {smallest}")
print(f"Average: {average}")