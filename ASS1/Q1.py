a = input("Please input an binary number")
for char in a:
    if char != "1" and char != "0": #check whether all character is 1 or 0
        print("Invalid input")
        break
decimal = 0
for char in a: #compute the binary to decimal number manually
    char = int(char)
    decimal = decimal * 2 + char
hex_number = "0123456789ABCDEF" #construct the string list for hex
hexs = ''
if decimal == 0: #verify whether the decimal number is 0
    print("0")
    exit()
while True:
    remainder = decimal % 16 #continuously use division to convert decimal to hex
    hexs = hex_number[remainder] + hexs
    decimal = decimal // 16
    if decimal == 0: #tell programme when to break the loop
        break
print("The hexadecimal number is ", hexs)




