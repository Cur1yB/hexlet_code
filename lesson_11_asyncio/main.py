import asyncio
import requests
import time
import aiohttp

async def fetch_data(session, url):
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.text()

async def get_response_async(url):
    async with(aiohttp.ClientSession()) as session:
        stack = [fetch_data(session, url) for _ in range(5)]
        if stack:
            results = await asyncio.run(stack[0])
        stack.insert(0, fetch_data(session, url))


def time_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'Function {func.__name__} took {round(end - start, 30)} seconds to execute.')
        return result
    return wrapper

@time_decorator
def get_response(url):
    response = requests.get(url)
    print(response.text[:20])

@time_decorator
def get_response_5_times(url):
    for _ in range(5):
        get_response(url)

async def fetch_data(session, url):
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.text()

async def get_response_async(url):
    async with(aiohttp.ClientSession()) as session:
        tasks = [fetch_data(session, url) for _ in range(5)]
        results = await asyncio.gather(*tasks)

async def example():
    return 5

@time_decorator
async def no_threads():
    values = [1, 2, 3, 4, 5]
        # Применение функции square к каждому элементу в списке параллельно
    results = [i**2 for i in values]
    print(results)


@time_decorator
def main():
    # print(asyncio.run(get_response_async('https://google.com')))
    print(asyncio.run(no_threads()))

if __name__ == '__main__':
    # get_response_5_times('https://google.com')
    # asyncio.run(get_response_async('https://google.com'))
    print(main())
