print ("hello")
files = open("fee.txt", "r")
print (files.readable())
print (files.read())
files.close()




reapet = 0

while True:
    while True:
        try:
            num1 = float (input("Enter number1: "))
            break
        except ValueError:
            print ("Invaild Value.Please Enter number Stupid.")
    while True:
        try:        
            OP = input("Enter the opretor: ")
            if OP in ("+","-","*","/"):
                break
            else:
                raise ValueError
        except ValueError:
            print ("Invaild Opreator stupid.Please Enter[+ ,- ,*,/]")
    while True:
        try:
             num2 = float (input("Enter number2: "))
             if num2 == 0 and OP == "/":
                raise ZeroDivisionError
             break
        except ValueError:
            print ("Invaild Value.Please Enter Number Stupid.")
        except ZeroDivisionError:
            print ("can not divition number and zero.Please Enter any number except zero.")
    if OP == "+":
        result = num1 + num2
    elif OP == "-":
        result = num1 - num2
    elif OP == "*":
        result = num1 * num2
    elif OP == "/":
        result = num1 / num2
      
    
    print ("result is:",result)
    while True:
        try:
            reapet = input("do u want to berform another Op? (yes/no): ")
            if reapet != "no" or "yes":
               raise ValueError
            break

        except ValueError:
            print ("Inviald value.Please Enter [yes/no].")
    
    if reapet == "no":
       break

print ("program exest.")

