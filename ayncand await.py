# import asyncio

# # async def task1():
# #     print("Task 1 started")
# #     await asyncio.sleep(2)#make method wait 
# #     print("task 1 completed")


# # asyncio.run(task1())

# async def s1():
#     print("s1 task started")
#     await asyncio.sleep(2)
#     print("s1 task completed")


# async def s2():
#     print("s2 task started")
#     await asyncio.sleep(3)
#     print("s2 task completed")


# async def s3():
#     print("s3 task started")
#     await asyncio.sleep(1)
#     print("s3 task completed")


# async def execute_task():
#     await asyncio.gather(s1(),s2(),s3())#


# asyncio.run(execute_task())

import asyncio
async def payment1():
    print("product selected ")
    await asyncio.sleep(1)
    



async def payment2():
    print("payment started ")
    await asyncio.sleep(2)
    print("payment done")


async def payment3():
    await asyncio.sleep(4)
    print("order placed")


async def execute_task():
    await asyncio.gather(payment1(),payment2(),payment3())

asyncio.run(execute_task())


#create task

async def student_data():
    