square=lambda No : No*No


def mapX(task,element):
    result=[]
    for num in element:
        Ans=task(num) 
        result.append(Ans)
    return result

def main():
        Data=[1,2,3,4,5,6,7,8,9,10]
        MData=list(mapX(square,Data))  # task=sqaure element=data
        print("Data after map:",MData)



if __name__ == "__main__":
  main()