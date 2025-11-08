# Exception handling # In python we use try and except to stop the runtime error
"""a = float(input("enter divisor"))
b = float(input("enter divident"))
try:
    c=a/b
    print(c)
except Exception as e:
    print("pls enter valid integer",e)
"""

count = 0
max_attempt=5

while(count<max_attempt):
       
  
        try:
            x = int(input("enter value of x"))
            y=int(input("enter value of y"))
            c=x/y
            print("congralation.")
            print("Result is",c) # correct
            # exit loo
            break
        except Exception as e:
            print(e)
            count+=1  
else:
     print("you are blocked for 1 hrs..")






 

 
        
                
       


       


   
