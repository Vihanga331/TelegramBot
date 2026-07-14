# user db User data is handled by this script

# test


import asyncio

async def fetch_data(delay, id):
    print("Fetching data... id:", id)
    await asyncio.sleep(delay)
    print("Data fetched, id", id)
    return {"data": "some data", "id": id}


async def main():
    # task1 = fetch_data(2,1)
    # task2 = fetch_data(2,2)

    # result1 = await task1
    # print(f"Recieved result 1 : {result1}")

    # result2 = await task2
    # print(f"Recieved result 1 : {result2}")

    task1 = asyncio.create_task(fetch_data(1,2))
    task2 = asyncio.create_task(fetch_data(2,2))
    task3 = asyncio.create_task(fetch_data(3,2))

    result1 = await task1
    result2 = await task2
    result3 = await task3
    
    print(result1, result2, result3)


asyncio.run(main())