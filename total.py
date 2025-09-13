marks = [78, 55, 89, 92, 66]

maximum = marks[0]
minimum = marks[0]

for mark in marks:
    if mark > maximum:
        maximum = mark
        if mark < minimum:
            minimum = mark

print(f"Maximum mark is {maximum}")
print(f"Minimum mark is {minimum}")