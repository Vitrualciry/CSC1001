# Question 4: credit card number validation
# Please DO NOT modify the given function except the TODO part
# You may have your own functions if necessary


def isValid(number):
    ''' 
    Return True if the card number is valid
    parameter number: card number (int), number >= 0
    return: bools (True/False), the validity
    '''
    # TODO part
    # ------- Your code start here -------
    return(sumOfDoubleEvenPlace(number) + sumOfOddPlace(number)) % 10 == 0
    # ------- End of your code -----------


def sumOfDoubleEvenPlace(number):
    '''
    Get the result from step 2.
    '''
    # TODO part
    # ------- Your code start here -------
    step2 = 0
    s = str(number)
    for ch in s[-2::-2]:
        d = int(ch) * 2
        step2 += getDigit(d)
    return step2
    # ------- End of your code -----------


def getDigit(number):
    '''
    Return this number if it is a single digit, otherwise, return the sum of the two digits
    '''
    # TODO part
    # ------- Your code start here -------
    if number <10:
        return number
    else:
        return number - 9

    # ------- End of your code -----------


def sumOfOddPlace(number):
    '''
    Return the sum of odd place digits in number
    '''
    # TODO part
    # ------- Your code start here -------
    step3 = 0
    number = str(number)
    for char in number[::-2]:
        step3 = step3 + int(char)
    return step3

    # ------- End of your code -----------


if __name__ == '__main__':
    # Sample test cases
    # isValid(4388576018410707) # valid test case
    # isValid(4388576018402626) # invalid test case

    # Prompts the user to enter a credit card number as an integer
    # Display whether the number is valid or invalid
    try:
        number = int(input("Please input your credit card number: "))
    except:
        print("Invalid")
        exit()
    if isValid(number):
        print("Valid")
    else:
        print("Invalid")
