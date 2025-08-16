numbers = str(input(
    "Please type in your list of numbers, separating each value with a comma: "))

split_numbers = numbers.split(",")

array = []

for number in split_numbers:
    array.append(int(number))

max = array[0]
min = array[0]

for number in array[1:]:
    if max < number:
        max = number
    elif min > number:
        min = number

print(f"[{min}, {max}]")
