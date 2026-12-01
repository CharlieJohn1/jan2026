import random
import time
def numValidator(num, highNum, lowNum):
    try:
       int(num)
    except ValueError:
        return False
    else:
        if int(num) > highNum or int(num) < lowNum:
            return False
        else:
            return True
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
firstName = input('First name: ')
lastName = input('Last name: ')
desiredLength = input('How long do you want the string to be: ')
desiredLengthV = numValidator(desiredLength, 15, 5)
while desiredLengthV == False:
    desiredLength = input('Please enter a number.\nHow long do you want the string to be: ')
    desiredLengthV = numValidator(desiredLength, 15, 5)
desiredLengthV = int(desiredLength)
desiredLength = desiredLengthV
stringToTypeList = []
stringToType = ''
for i in range(desiredLength):
    stringToTypeList.append(random.choice(letters))
    stringToType = stringToType + stringToTypeList[i]
print(stringToType)
startTime = time.time()
typedString = input('Please input these characters in this order as fast as you can: ')
endTime = time.time()
correctLetters = 0
for i in range(min(len(typedString), desiredLength)):
    if typedString[i] == stringToType[i]:
        correctLetters += 1
elapsedTime = int(endTime - startTime)
print('You took ' + str(elapsedTime) + ' seconds to type the word. You got ' + str(correctLetters) + '/' + str(desiredLength) + '.')
