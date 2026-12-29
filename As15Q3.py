odd=lambda No : No % 2!=0

def filterx(task, element):
    result=[]

    for num in element:
        ans=odd(num)
        if(ans== True):
                    result.append(num)
    return result

    return result
def main():
     Data=[1,2,3,4,5,6,7,8,9,10]
     FData=list(filterx(odd,Data))    
     print("Data after filter",FData)
   
if __name__ == "__main__":
  main() 

    