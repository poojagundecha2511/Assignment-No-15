from functools import reduce

product=lambda A,B:A*B

def main():
    Data=[]
    for i in range(1,6,1):
        Value=int(input("enter The Number:"))
        Data.append(Value)
        print("Your Data :",Data)

    Ans=reduce(product,Data)
    print("Your reduce Data:",Ans)

if __name__=="__main__":
    main()