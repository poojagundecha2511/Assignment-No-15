divide=lambda A:A%3==0 and A%5==0
def main():
    Data=[]
    for i in range(1,6+1):
        value=int(input("enter your value"))
        Data.append(value)
        print("your given data",Data)
    Filter=list(filter(divide,Data))
    if Filter:
            print("your filter data is",Filter)
    else:
            print("there is nonumber that is divisiable by 3&5")    
        
    
if __name__ =="__main__":
    main()
