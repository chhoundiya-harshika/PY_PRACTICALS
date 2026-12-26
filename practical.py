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

#square

import asyncio

async def square(n):
    await asyncio.sleep(2)
    return n*n

async def main():
    result = await asyncio.gather(
        square(2),
        square(3),
        square(33)
    )
    print(result)
asyncio.run(main())