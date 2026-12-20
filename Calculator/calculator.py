firstNum = input("add first number:")


while True:
    try:
        realNum = float(firstNum)
        break
    except ValueError:
        print('please add an number:')
        firstNum = input('')

operation = input("add operation:")

while operation not in ['+', '-', '*', '/']:
    print('add an operator:')
    operation = input('')

secondNum = input("add second number:")

while True:
    try:
        real2Num = float(secondNum)
        break
    except ValueError:
        print('please add an number:')
        secondNum = input('')

if operation == '/' and float(secondNum) == 0:
    print('cannot divide by 0')
elif operation == '+':
    print(float(firstNum) + float(secondNum))
elif operation == '-':
    print(float(firstNum) - float(secondNum))
elif operation == '*':
    print(float(firstNum) * float(secondNum))
elif operation == '/':
    print(float(firstNum) / float(secondNum))
else:
    print('add an operator')