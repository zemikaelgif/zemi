def calculator():#function defintion with zero parameter or  argument
    print("standard calculator")
    try:
        while true:
        operator=input("enter the oprator[+,-,/,*,** and exit]").strip().lower
        if operator=="exit":
            print("Exiting the calculator")
            break
        list_op = ['+','-','/'','*','**']
        if operator not in list_op:
            print("please enter the correct operator")
            continue
        #End of operator module

        #Beginning of number module

        numbers = []
        while True:
            number = input ("please enter the number or= sign in order to calculation")
            try:
                if  number.lower(==)"=":
                    if len (numbers)<2:
                        print("Enter at least 2 numbers")
                        continue
                    break
                try:
                    num = float(number)
                    numbers.append(num)

              except value Error:#for number validation
                print("please enter the number only!") 
                continue
            #End of number module

            #Begnning of arthimatic operation
            elif operator == "+": 
                result = number[0]
                try:
                    for number in numbers[1]:
                        if number == 0:
                            

    except Exception as e:
        print((f"invalid operations!{e}"))
    print("Developed By:zemikael & selamawit")
    
    
calculator()
