import asyncio
import time
import httpx

# Three public endpoints to fetch concurrently
URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://jsonplaceholder.typicode.com/todos/1",
]


async def fetch_post(client: httpx.AsyncClient) -> dict:
    """Fetch a single blog post."""
    response = await client.get(URLS[0])
    data = response.json()
    print(f"[post]  title: {data['title'][:40]}...")
    return data


async def fetch_user(client: httpx.AsyncClient) -> dict:
    """Fetch a user profile."""
    response = await client.get(URLS[1])
    data = response.json()
    print(f"[user]  name: {data['name']}, email: {data['email']}")
    return data


async def fetch_todo(client: httpx.AsyncClient) -> dict:
    """Fetch a todo item."""
    response = await client.get(URLS[2])
    data = response.json()
    status = "done" if data["completed"] else "pending"
    print(f"[todo]  '{data['title'][:40]}...' — {status}")
    return data


async def main():
    async with httpx.AsyncClient(timeout=10) as client:

        # --- Concurrent (asyncio.gather) ---
        print("=== Concurrent fetch ===")
        start = time.perf_counter()
        post, user, todo = await asyncio.gather(
            fetch_post(client),
            fetch_user(client),
            fetch_todo(client),
        )
        concurrent_time = time.perf_counter() - start
        print(f"Concurrent time: {concurrent_time:.2f}s\n")

        # --- Sequential (for comparison) ---
        print("=== Sequential fetch ===")
        start = time.perf_counter()
        await fetch_post(client)
        await fetch_user(client)
        await fetch_todo(client)
        sequential_time = time.perf_counter() - start
        print(f"Sequential time: {sequential_time:.2f}s\n")

        print(f"Concurrent was {sequential_time / concurrent_time:.1f}x faster")


if __name__ == "__main__":
    asyncio.run(main())
