temperature=38
while True:
    print("choose an operation")
    print("to convert from celsius to fahrenheit, enter: 1")
    print("to convert from celsius to kelvin, enter: 2")
    print("to exit this program, enter: 3")
    choice = int(input("your choice is: "))
    if 1<=choice<=3:
        match choice:
            case 1:
                print("conversion to fahrenheit option selected")
                F=(temperature*9/5)+32
                print("38°c in fahrenheit is: ",F)
                break
            case 2:
                print("conversion to kelvin option selected")
                K=temperature+273.15
                print("38°c in kelvin is: ",K)
                break
            case 3:
                print("exiting the program option selected")
                print("shutting down...")
                break
    else:
        print("error...please reconsider the chosen number")



