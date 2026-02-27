a=int(input("enter a number between 1 to 10:"))

match a:
    case 1:
        print("you won a charger")
    case 2:
        print("you won a UNO card")
    case 3:
        print("you won $3")    
    case 6:
        print("you won a camera")
    case 8:
        print("you won a amazon gift")
    case _:
        print("Better luck next time")            