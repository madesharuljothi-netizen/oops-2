class employee:

    def __init__(self):
        print('Employee created')



    def __del__(self):
        print("destructer called, Employee deleted")

obj = employee()
del obj