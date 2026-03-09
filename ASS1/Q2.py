a = input("please input an integer number")
try:
    a = int(a)
except:
    print("Check your input")
s = 0
while True:
    s = s + a % 10 # find the remainder that is the number for each digit
    a = a // 10 # set a as a new number
    if a // 10 == 0: # find the time to break the loop
        s+=a
        break
print(s)