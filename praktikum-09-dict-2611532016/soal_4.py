class_list = input("Class list: ").split()
submitted_list = input("Submitted: ").split()

class_set = set(class_list)
submitted_set = set(submitted_list)

not_submitted_set = class_set - submitted_set

print(f"Submitted: {len(submitted_set)} students")
print(f"Not submitted: {len(not_submitted_set)} students")
for number in class_list:
    if number not in submitted_set:
        print(number)