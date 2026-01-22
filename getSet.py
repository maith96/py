items = [
    
]
seen = set()
unique_ordered = []

for x in items:
    if x not in seen:
        seen.add(x)
        unique_ordered.append(x)

# print result
for u in unique_ordered:
    print(u)