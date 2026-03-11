import asyncio
import logging

from k8smap.notifier import notifier
from k8smap.watcher import watch


logger = logging.getLogger(__name__)


async def logger_client():
    """Logs every event it receives."""
    q = await notifier.subscribe()
    try:
        while True:
            event = await q.get()
            logger.info(f"[logger] {event['event']} -> {event['name']}")
    except Exception as ex:
        logger.error(f"[logger] error: {ex}")
    finally:
        await notifier.unsubscribe(q)


async def counter_client():
    """Counts total events received."""
    q = await notifier.subscribe()
    count = 0
    try:
        while True:
            await q.get()
            count += 1
            logger.info(f"[counter] total events: {count}")
    except Exception as ex:
        logger.error(f"[counter] error: {ex}")
    finally:
        await notifier.unsubscribe(q)


async def filter_client():
    """Only reacts to ADDED events."""
    q = await notifier.subscribe()
    try:
        while True:
            event = await q.get()
            if event["event"] == "ADDED":
                logger.info(f"[filter] new configmap detected: {event['name']}")
    except Exception as ex:
        logger.error(f"[filter] error: {ex}")
    finally:
        await notifier.unsubscribe(q)


async def main():
    task = asyncio.create_task(watch(selector="app=demo"))

    async with asyncio.TaskGroup() as tg:
        tg.create_task(logger_client())
        tg.create_task(counter_client())
        tg.create_task(filter_client())

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass


if __name__ == "__main__":
    asyncio.run(main())
