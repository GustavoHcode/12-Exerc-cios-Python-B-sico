
def fizz(number):
    return number % 3 == 0
   
    
def buzz(number):
     return number % 5 == 0
    

def result(number):
  if fizz(number) and buzz(number):
      print(f"{number}: FizzBuzz")
  elif buzz(number):
      print(f"{number}: buzz")
  elif fizz(number):
      print(f"{number}: fizz")
  else:
      print(f"{number}")                      

    
for i in range(1, 100):
    result(i)
