import random
"""
TODO: generate three addition problems and indicate the 
number of correct results at the end.
"""
def main():
#set correct value to 0
    correct = 0
    print("Khansole Academy")
    for i in range (3):
        #start the addition problem
        #generate random numbers for the addition problem
        num1 = str(random.randint(10,99))
        num2 = str(random.randint(10,99))
        result = str(int(num1) + int (num2))
        print()
        #ask for the answer
        print('What is '+num1+'+'+ num2+'? ')
        answer = input('Your answer: ')
        #evaluate the answer
        if answer == result:
            print('Correct!')
            correct = correct + 1
        else:
            print('Incorrect. The expected answer is '+result)
    print()
    #end of addition problems
    #evaluate the results
    if correct != 3:
        print("Congratulations! You've gotten "+str(correct)+" in a row." )
    else:
        print("Congratulations! You mastered addition.")
    
if __name__ == '__main__':
    main()