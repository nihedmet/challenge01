num1 = 5
num2 = 4
while True:
    print("choose an operation")
    print("to calculate the sum, enter: 1")
    print("to calculate the subtraction, enter: 2")
    print("to calculate the multiplication, enter: 3")
    print("to calculate the division, enter: 4")
    print("to exit this program, enter: 5")
    choice = int(input("your choice is: "))
    if 1 <= choice <= 5:
        match choice:
            case 1:
                print("sum option selected.")
                result=num1+num2
                print("the result is", result)
                break
            case 2:
                print("subtraction option selected.")
                result=num1-num2
                print("the result is",result)
                break
            case 3:
                print("multiplication option selected.")
                result=num1*num2
                print("the result is", result)
                break
            case 4:
                print("division option selected.")
                result=num1/num2
                print("the result is", result)
                break
            case 5:
                print("quiting the program option selected.")
                print("shuting down...")
                break
    else:
        print("error...please reconsider the chosen number")

   