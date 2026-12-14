import asyncio
import time

from inspect_ai.model import GenerateConfig, get_model

from config import MODELS


async def main():
    for key, name in MODELS.items():
        m = get_model(name, config=GenerateConfig(max_tokens=500, max_retries=0, timeout=40))
        t = time.time()
        try:
            out = await m.generate("Reply with exactly: pong")
            print(key, name, "OK", round(time.time() - t, 1), "s", repr((out.completion or "")[:40]), flush=True)
        except Exception as e:
            print(key, name, "ERR", round(time.time() - t, 1), "s", type(e).__name__, str(e)[:300], flush=True)


asyncio.run(main())