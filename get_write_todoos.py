def get_todos():
    with open("todos.txt", "r") as file:
        my_todo = file.readlines()
    return my_todo
def write_todos(todos_arg):
    with open('todos.txt', 'w') as file:
        file.write(str(get_todos()))
    return file, todos_arg

if __name__ == "__main__":
    print("hello world")
    print(get_todos())