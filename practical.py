# #asynio
# import asyncio
# async def greet(name):
#     print("Hello",name)
#     await asyncio.sleep(2)
#     print("Welcome")

# async def main():
#     await asyncio.gather(
#         greet("A"),
#         greet("B"),
#         greet("C")
#     )   
# asyncio.run(main())

# #square

# import asyncio

# # async def square(n):
# #     await asyncio.sleep(2)
# #     return n*n

# # async def main():
# #     result = await asyncio.gather(
# #         square(2),
# #         square(3),
# #         square(33)
# #     )
# #     print(result)
# # asyncio.run(main())

# import asyncio

# async def task1():
#     print("Task 1 Started")
#     await asyncio.sleep(2)
#     print("Task 1 Completed")

# async def task2():
#     print("Task 2 Started")
#     await asyncio.sleep(1)
#     print("Task 2 Completed")

# async def main():
#     await asyncio.gather(task1(), task2())

# asyncio.run(main())

# import asyncio 
# async def numbers():
#     for i in range(1,6):
#         print(i)
#         await asyncio.sleep(2)
# asyncio.run(numbers())

# import asyncio
# async def countdown():
#     for i in range(5,0, -1):
#         print(i)
#         await asyncio.sleep(1)
#     print("Time Up!!")
# asyncio.run(countdown())

import asyncio
async def new(i):
    await asyncio.sleep(1)
    if i %2==0:
        print("even",i)
    else:
        print("odd",i)
async def main():
    result = await new(3)
    print(result)

asyncio.run(main())
     
        
