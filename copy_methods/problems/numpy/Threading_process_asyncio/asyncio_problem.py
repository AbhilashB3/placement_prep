import time,asyncio
async def order(item,t):
    print(f"Your {item} is getting ready")
    await asyncio.sleep(t)
    print(f"Your {item} is ready")

async def main():
    await asyncio.gather(
        order("chicken",5),
        order("mutton",7),
        order("fish",4))
asyncio.run(main())