#This is a bank app

def main():
  user = input("please Greet")
  answer = greetings(user)
  print(answer)
  
  
def greetings(greet):
  x = True
  y = greet.startswith("hello")
  z = greet.startswith("h")
  if x == y:
    return ("$0")
  elif (x == z) & (x != y) :
    return ("$20")
  else:
    return ("$100")
    
main()
    