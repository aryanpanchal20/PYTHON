def greet():
    print("hello")

# def execute(func):
#     print("-------")
#     func()
#     print("--------")


# execute(greet)

# def my_decorator(func):
#     def wrapper():
#         print("====before====")
#         func()
#         print("===after===")
#     return wrapper

# # op=my_decorator(greet)
# # op()

# @my_decorator
# def xyz():
#     print("i am xyz")

# xyz()


import time

def calculate_time(func):
    def wrapper():
        start=time.time()
        func()
        end=time.time()
        print("Time is : ",end-start)
    return wrapper


@calculate_time
def task():
    time.sleep(3)
    print("task completed")

task()