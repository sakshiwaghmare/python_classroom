#write a program which contains one function named as Add() which accepts two numbers from user and return addition of that two numbers.


def Add(No1,No2):
    Ans = No1 + No2
    return Ans

def main():
    value1 = int(input("enter first number:"))
    value2 = int(input("enter second number:"))

    result = Add(value1,value2)

    print("Addition is :",result)

if __name__ == "__main__":
    main()    

#output
#enter first number:11
#enter second number:5
#Addition is: 16


