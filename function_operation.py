
def average(values):
        # if len(values)>0:
        try:
            total = 0
            for value in values:
                total += value
            return total/len(values)
        except ValueError:
            print("Your list is empty")
            
#print(average([2,4,6]))

def discount(price,percent):
        
        try:
            if price<0:
                raise ValueError("Price can not nagetive")
            if percent>100 or percent>price:
                raise ValueError("Discount can not greater than 100 also parcent can not greater than price")
            return  price -  (price*percent)/100 
        except ValueError:
            print("parcent can not greater than 100")
            print("also parcent can not greater than price")
        finally:
            print("Finish Successfullysssss")


            
print("Discount price is: ", discount(160,150))
print("Discount price is: ", discount(100,20))
print("Discount price is: ", discount(102,120))

# Function operation
def sum(a, b):
    result = a+b
    print("The summation of two number is = ", result)
    
def multification(a, b):
    if(a<=0 or b<=0):
        raise ValueError("Number can not be nagetive or zero")
    result = a*b
    print("The multification of two number is = ", result)

def division(a,b):
    try:
        result=  a/b
        print("The division of two number is = ", result)
    except ValueError:
        print("Please enter a valid number")
    except ZeroDivisionError:
        print("The divisor must be inteager")
    finally:
        print("Finished Attemt")
    
def subtract(a,b):
    result =  a-b
    print("The subtract of two number is = ", result)
    
def remainder(a,b):
    try:
        result =  a%b
        print("The remainder of two divisor is = ", result)
    except ValueError:
        print("Please enter a valid number")
    except ZeroDivisionError:
        print("The divisor must be inteager")
        
while True:
    print("Choose an option")
    print("1. Summation")
    print("2. Multification")
    print("3. Division")
    print("4. Subtraction")
    print("5. Remainder")
    print("*" * 45)
    print("\n----------Simple Calculator-----------\n")
    print("*" * 45)
    choice = input("Enter your choice please: ").strip()
    number1 = int(input("Enter one number: "))
    number2 = int(input("Enter second number: "))

    
    if (choice == "1"):
        sum(number1,number2)
    elif (choice == "2"):
        multification(number1,number2)
    elif (choice == "3"):
        division(number1,number2)
    elif (choice == "4"):
        subtract(number1,number2)
    elif (choice == "5"):
        remainder(number1,number2)
    else:
        print("Please choice valid option")
    

    


    