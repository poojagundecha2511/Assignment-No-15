from functools import reduce
minimum=lambda A,B: A if A<B else B
def main():
    Data=[]
    for num in range(1,6,1):
        value=int(input("enter the number"))
        Data.append(value)
    print("Data",Data)
    Reduce=reduce(minimum,Data)
    print("Data after reduce",Reduce)

if __name__ =="__main__":
    main()
