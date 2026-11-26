n = int(input("Number of deposits: "))
cash = {}

for i in range(n):
    parts = input().split()
    name = parts[0]
    amount = int(parts[1])
    if name in cash:
        cash[name] = cash[name] + amount
    else:
        cash[name] = amount

total_cash = 0
top_name = ""
top_total = 0
for name, total in cash.items():
    print(f"{name}: {total}")
    total_cash = total_cash + total
    if total > top_total:
        top_name = name
        top_total = total

print(f"Total cash: {total_cash}")
print(f"Top contributor: {top_name} ({top_total})")