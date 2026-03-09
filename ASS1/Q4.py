a = input("please input an integer:")
try:
    a = int(a)
    if a <= 1:
        print("please input a integer larger than 1")
        exit()
except:
    print("Invalid input")
    exit()
# validate whether the input is an integer which larger than 1.
Max = 1
n = 3
# dispose all even factor(maximum 2)
while a % 2 == 0:
    a = a // 2
    Max = 2
# dispose all odd factor, begin with 3, use while loop to plus 2 in each loop.
while True:
    while a % n == 0:
        a = a // n
        Max = n
    n = n + 2
    if a == 1: # find when to end the loop and print the maximum value.
        break
print(Max)