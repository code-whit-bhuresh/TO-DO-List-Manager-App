def task():
    task = []
    print("\n---Welcome To Python TO-DO List Manager App---\n")

    while True:

        print("1. Add\n2. Delete\n3. Update\n4. View\n5. Exit")

        user_ans = input("Enter Your Choice : ")

        if "1" == user_ans:
            add = input("Enter The Task : ")
            task.append(add)
            print(f"{add} task is Added ")
            print(task)
        elif "2" == user_ans:
            if task == "":
                print("No Task adding")
            else:
                delete_task = input("Enter delet task name : ")
                for idx in range(0,len(task)):
                    if task[idx] == delete_task:
                        task.remove(delete_task)
                        print(f"{delete_task} is deleted")
                        print(task)
                        break
                    elif idx+1 == len(task):
                        print(f"{delete_task} is Not Found")
                    else:
                        continue
        elif "3" == user_ans:
            update_task = input("Enter The Update Task Name : ")
            for idx in range(0,len(task)):
                if task[idx] == update_task:
                    new_task = input("Enter The New Task Name : ")
                    task[idx] = new_task
                    print(task)
                    print(f"{new_task} is Added successfully!")
                    break
                elif idx+1 == len(task):
                    print(f"{update_task} is Not Found")
                else:
                    continue
        elif "4" == user_ans:
            for idx in range(1,len(task)):
                print(f"{idx}. {task[idx]}")
            print("All Task Viewed")
        
        elif "5" == user_ans:
            print("GoodBey")
            break
                        
task()