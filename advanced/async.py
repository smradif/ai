import asyncio

async def takse_1():
    print("Task 1: Start")
    await asyncio.sleep(2)
    print("Task 1: End")

async def takse_2():
    print("Task 2: Start")
    await asyncio.sleep(1)
    print("Task 2: End")

async def run_all():
    await asyncio.gather(takse_1(), takse_2())

asyncio.run(run_all())


async def producer(queue: asyncio.Queue[str]):
    for i in range(5):
        await asyncio.sleep(1)
        await queue.put(f"Item {i}")
        print(f"Produced Item {i}")

async def consumer(queue: asyncio.Queue[str]):
    while True:
        item = await queue.get()
        print(f"Consumed {item}")
        queue.task_done()


async def main():
    queue: asyncio.Queue[str] = asyncio.Queue()
    await asyncio.gather(producer(queue=queue), consumer(queue=queue))

asyncio.run(main())