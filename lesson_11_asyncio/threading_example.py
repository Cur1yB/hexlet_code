'''import asyncio
import random
import time


async def fetch_data(session, url):
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.text()

async def get_response_async(url):
    async with(aiohttp.ClientSession()) as session:
        tasks = [fetch_data(session, url) for _ in range(5)]
        results = await asyncio.gather(*tasks)

async def worker(name, queue: asyncio.Queue):
    while True:
        # Вытаскиваем 'рабочий элемент' из очереди.
        task = queue.get()
        if task is not None:
        # Сообщаем очереди, что 'рабочий элемент' обработан.
            task()
            queue.task_done()

async def main():
    queue = asyncio.Queue()
    queue.put(get_response_async('https://google.com'))
    tasks = []
    while True:
        for i in range(3):
            task = asyncio.create_task(worker(f'worker-{i}', queue))
            tasks.append(task)

        print(f'{tasks=}')
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)

    print('====')
    print(f'3 workers slept in parallel for {total_slept_for:.2f} seconds')
    print(f'total expected sleep time: {total_sleep_time:.2f} seconds')

asyncio.run(main())


# FIFO - first in first out 
# LIFO - last in first out

'''
import aiohttp
from random import random
import asyncio


async def fetch_data(session, url):
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.text()

async def get_response_async(url):
    async with(aiohttp.ClientSession()) as session:
        task = fetch_data(session, url)
        results = await asyncio.gather(task)


async def producer(queue):
    print('Producer: Running')
    for i in range(10):
        value = get_response_async('https://google.com')
        await queue.put(value)
        print('new task add in queue')
    print('Producer: Done')
 
async def consumer(queue: asyncio.Queue):
    print('Consumer: Running')
    while True:
        task = await queue.get()
        await task
        queue.task_done()
        print('task executed')
    print('Consumer: Done')
 
async def main():
    queue = asyncio.Queue(20)
    _ = asyncio.create_task(consumer(queue))
    producers = [producer(queue) for _ in range(5)]
    await asyncio.gather(*producers)
    await queue.join()
 
asyncio.run(main())