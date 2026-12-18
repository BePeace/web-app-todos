
FILEPATH = "todos.txt"


# default arg, which may be overridden when a value is passed
def get_todos(filepath=FILEPATH):
    """ Read a text file and return a list of Todos """
    # print(help(get_todos)) will print the above doc string
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """ Write a list of Todos """
    with open(filepath, "w") as file:
        file.writelines(todos_arg)
    # No need for a return

print("I am outside conditional block and will print when this file is imported")

print (__name__)

# if this file is run
if __name__ == "__main__":
    print("I am inside the conditional block and will NOT print when this file is imported")
    print("I will print when this file is executed though")
    print("hello from functions")
