from collections import Counter

numbers = []

with open("input.txt", "r") as file:
    for line in file:
        numbers.append(int(line.strip()))

freq_map = dict(Counter(numbers))
temp = dict(sorted(freq_map.items(), key=lambda item: item[1]))
ans = list(temp.keys())[:3]

print(ans[0] * ans[1] * ans[2])