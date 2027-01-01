#write a program which contains one function named as chknum()which accept one parameter as number.
#if number is even then it should be display "even number" otherwise display "odd number" on console.


def ChkNum(No):
    if No % 2 == 0:
        print("even number")

    else:
        print("odd number")

def main():
    value = int(input("enter number : "))
    ChkNum(value)

if __name__ == "__main__":
    main()        

#output
# enter number:11
# odd number

#OR

#enter number:8
#even number


