import asyncio
import logging

import httpx

from k8smap.configmap import ConfigMapManager
from k8smap.notifier import notifier


logger = logging.getLogger(__name__)


async def watch(selector: str) -> None:
    logger.info("Starting to watch...")
    while True:
        try:
            async with ConfigMapManager() as manager:
                async for event, configmap in manager.watch(selector=selector):
                    logger.info(f"{event:10}: {configmap.name}")
                    await notifier.notify({"event": event, "name": configmap.name, "data": configmap.data})
        except httpx.ReadError:
            logger.warning("Watch stream dropped, reconnecting...")
            await asyncio.sleep(0.5)
        except Exception as ex:
            logger.exception(ex)
            await asyncio.sleep(1)
