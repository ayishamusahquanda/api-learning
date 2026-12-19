import asyncio
import time

async def fetch_item(item_id):
    await asyncio.sleep(1)
    return f"item {item_id}"

async def main():
    todos = [fetch_item(item_id) for item_id in range(1, 6)]
    results = await asyncio.gather(*todos)
    print(results)

start = time.perf_counter()
asyncio.run(main())
end = time.perf_counter()

print(f"Async version took {end - start:.2f} seconds")
