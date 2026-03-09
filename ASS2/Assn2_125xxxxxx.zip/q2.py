# Question 2: Emirp
# Please DO NOT modify the given function except the TODO part
# You may have your own functions if necessary  


def display_emirps(n):
    '''
    By calling this function, it will print the first n emirps
    It will display 10 numbers per line and align the numbers
    parameter n: int, n > 0
    reture: no
    '''
    # TODO part
    # ------- Your code start here -------
    i = 0
    num = 2
    result = []
    while i < n:
        if isPrime(num) and isPrime(reverse(num)) and num != reverse(num):
            result.append(num)
            i = i + 1
        num = num + 1
    for i in range(len(result)):
        print(str(result[i]).rjust(5), end="")
        if (i + 1) % 10 == 0:
            print()
    print()
def isPrime(num):
    divisor=2
    while divisor <= num / 2:
        if num % divisor==0:
            return False
        else:
            divisor+=1
            continue
    return True
def reverse(num):
    rev = int(str(num)[::-1])
    return(rev)
    # ------- End of your code -----------


# Call the function to print the first n emirps
if __name__ == '__main__':
    display_emirps(10)
    display_emirps(55)
