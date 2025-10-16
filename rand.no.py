import random
#store amount of times a dice is rolled for each sum
rolled = []
sums = []
i = 0

#loop and roll a dice(100 times)
while i < 100:
    dice1 = random.randint(1, 7)
    dice2 = random.randint(1, 7)
    total = dice1 + dice2

    sums.append(total)

    i += 1
    rolled.append(i)

#how many times each possible result (2-12) was rolled 
print("Results after 100 rools: \n")
for value in range (2, 13):
    count = sums.count(value)
    print(f"{count} times the sum was {value}")
