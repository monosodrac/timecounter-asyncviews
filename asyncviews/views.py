import asyncio
import httpx
from django.http import HttpResponse

async def time_counter():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(f"Contador: {num}")
    async with httpx.AsyncClient() as client:
        response = await client.get("https://httpbin.org/")
        print(f"Status: {response.status_code}")

async def async_counter(request):
    loop = asyncio.get_event_loop()
    loop.create_task(time_counter())
    return HttpResponse("Contador iniciado!")
