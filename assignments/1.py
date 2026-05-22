numbers = input("Enter numbers separated by space: ")
numbers = list(map(int, numbers.split()))
unique_numbers = list(set(numbers))
unique_numbers.sort()
frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

result = {
    "max": max(unique_numbers),
    "min": min(unique_numbers),
    "average": sum(unique_numbers) / len(unique_numbers),
    "frequency": frequency
}

print(result)
