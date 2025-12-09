import sys
task = []

def main():
  while True:
    print(" \n1. Add a task \n 2. View a task \n 3. Delete a task \n 4. exit \n ")
    choice = input(" enter a task between 1 and 4: ")
    if choice == '1':
      add_task()
    elif choice == '2':
      view_task()
    elif choice == '3':
     delete_task()
    elif choice == '4':
      print("you are exiting:goodbye")
      break

def add_task():
  user_input = input("enter a task to todo: ")
  task.append(user_input)
  print(task)
  
def view_task():
  if not task:
    print("task cannot be empty")
  else:
   print(f"\u2713 task added: {task\\n}\n")

def delete_task():
  task_removal = input("enter the task you want to remove: ")
  task.remove(task_removal)
  print(f"task removed :{task}")
 
   
main()