number = 12345
count = 0

while number > 0:
    count = count + 1
    number = number // 10

print("Total digits:", count)