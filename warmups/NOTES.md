# W7 async/await

# W7: async vs sync

I "fetched" five items, where each fetch took one second. The normal version
using 'time.sleep(1)' in a loop took 5.00 seconds. The async version using
'await asyncio.sleep(1)' with 'asyncio.gather' took 1.00 second.

'time.sleep' blocks the program: it does nothing else while it waits, so the
five waits happen one after another. 'await asyncio.sleep' tells Python "I'm
waiting, so go and do other work meanwhile". 'asyncio.gather' starts all five
fetches together, so their waits overlap.

This matters for FastAPI because a server often waits, for example for a
database or another website. With 'async', it can handle other requests during
that waiting time instead of making everyone queue.

Async only helps when the program is *waiting*. It doesn't make heavy
calculations faster.