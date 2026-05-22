with open("C:\\Users\\ANISH\\Desktop\\assignments\\source\\t2\\log.txt", "r") as file:
    lines = file.readlines()

log_counts = {}

for line in lines:
    log_type = line.split()[0]
    log_counts[log_type] = log_counts.get(log_type, 0) + 1

print(log_counts)

most_frequent = max(log_counts, key=log_counts.get)

print("Most Frequent Log Type:", most_frequent)

import json

with open("C:\\Users\\ANISH\\Desktop\\assignments\\source\\t2\\output.json", "w") as file:
    json.dump(log_counts, file, indent=4)
