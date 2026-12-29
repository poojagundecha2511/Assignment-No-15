even=lambda No : No % 2==0


def filterX(task,element):
    result=[]
    for num in element:
        Ans=task(num) 
       
        if(Ans== True):
                 result.append(num)
    return result

def main():
        Data=[1,2,3,4,5,6,7,8,9,10]

        FData=list(filterX(even,Data))  # task=sqaure element=data
        print("Data after filter:",FData)



if __name__ == "__main__":
  main()