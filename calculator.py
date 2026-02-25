import math
print('welcome to my calcolator')
while True:
    #ادخال الرقم الاول
    while True:
        try:
            first_num=float(input('enter first number: '))
            break
        except ValueError:
            print('please enter a number')
    
    #اختيار العملية     

    while True:
        operation = input('choose operation:( +,-,*,/,^ ): ')
        if operation in ['+','-','*','/','^']:
            break
        else:
            print('please choose one of(+,-,*,/,^)')
    
    #ادخال الرقم الثاني    

    while True:
        try:
            secound_num = float(input('enter secound number '))
            break 
        except ValueError:
            print('enter numbers only:')
        
    #العملية   
    if operation == '+':
        print(first_num+secound_num)
    elif operation =='-':
        print(first_num-secound_num)
    elif operation =='*':
        print(first_num*secound_num)
    elif operation =='/':
        if secound_num == 0:
            print('cannot divide by Zero')
            continue 
        print(first_num/secound_num) 

    elif operation =='^':
        print(math.pow(first_num,secound_num))
    
    #اعادة الاستخدام 
    again =input('do you want to use it again(y/n): ')
    if again != "y":
        print('thank you for using my clcuolator')  
        break     
