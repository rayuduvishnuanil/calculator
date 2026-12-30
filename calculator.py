# terminal based calculator

print("\n 2 number input based calculator")
print("\n   1-addition \n   2-subtraction \n   3-multiplication \n   4-division \n   5-modulo \n ")

while True:
    choice = int(input("choose a number based on operation : "))
    a = int(input("enter value1:"))
    b = int(input("enter value2:"))

    if choice == 1 :
        print(a+b)
    elif choice == 2 :
        print(a-b)
    elif choice == 3 :
        print(a*b)
    elif choice == 4:
        if b == 0:
            print("invalid number try again !")
        else:
            print(a/b)
    elif choice == 5 :
        print(a%b)
    else:
        print("invalid operation ")