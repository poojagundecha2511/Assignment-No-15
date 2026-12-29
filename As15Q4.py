Addition=lambda A,B: A+B
def reducex(task,elements):
    result=elements[0]
    for num in elements[1:]:
       result=task(result,num)
      
    return result
def main():
     Data=[1,2,3,4,5,6,7,8,9,10]
     RData=reducex(Addition,Data)
     print("Data after reduce",RData)
if __name__ =="__main__":
     main()