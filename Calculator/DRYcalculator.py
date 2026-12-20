def get_number():
    while True:
        try:
            number = float(input('number:'))
            return number
        except ValueError:
            print('invalid number')

firstNum = get_number()

def operations():
    opp = input('operation:')
    while opp not in ['+','-','*','/']:
        print('Invalid, operation:')
        opp = input('')
    return opp

operation = operations()
secondNum = get_number()

def calculating():
    if operation == '/' and secondNum == 0:
        print('you cannot divide by zero' )
    elif operation == '+':
        print( firstNum + secondNum )
    elif operation == '-':
        print( firstNum - secondNum )
    elif operation == '*':
        print( firstNum * secondNum )
    elif operation == '/':
        print( firstNum / secondNum )

calculating()

while True:
    answer = input('calculate again? yes/no: ')
    if answer.lower() == 'no':
        print('goodbye')
        break
    elif answer.lower() == 'yes':
        firstNum = get_number()
        operation = operations()
        secondNum = get_number()
        calculating()
    else:
        print('what do you mean!?!!')











