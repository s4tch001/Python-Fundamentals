# for loops = execute a block of code a fixed number of times. You can iterate over a range, string, sequence, etc.

# sample #1: count 1 to 10
for i in range(1, 11):
    print(i)

# sample #2: countdown 10 to 1
for i in reversed(range(1, 11)):
    print(i)

# sample #3: count 2 to 10 by twos
for i in range(2, 11, 2):
    print(i)

# sample #4: print all the characters 1 by 1
credit_card = '1234-5678-9012-3456'

for i in credit_card:
    print(i)

# sample #5: skip 13 using continue syntax
for i in range(1, 21):
    if i == 13:
        continue
    else:
        print(i)