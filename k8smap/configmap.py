from typing import AsyncGenerator

import kr8s.asyncio
from kr8s.asyncio import Api
from kr8s.asyncio.objects import APIObject
from kr8s.asyncio.objects import ConfigMap


class ConfigMapManager:
    def __init__(self, namespace: str = "default"):
        self.ns = namespace
        self.api: Api | None = None

    async def __aenter__(self):
        self.api = await kr8s.asyncio.api(namespace=self.ns)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.api = None

    async def exists(self, name: str) -> bool:
        resource = {"metadata": {"name": name}}
        cm = ConfigMap(resource, self.ns, self.api)
        return await cm.exists()

    async def create(self, name: str, data: dict[str, str], labels: dict[str, str] | None = None) -> ConfigMap:
        resource = {"metadata": {"name": name, "labels": labels}, "data": data}
        cm = ConfigMap(resource, self.ns, self.api)
        await cm.create()
        return cm

    async def update(self, name: str, data: dict[str, str]) -> ConfigMap:
        resource = {"metadata": {"name": name}}
        cm = ConfigMap(resource, self.ns, self.api)
        await cm.patch([{"op": "replace", "path": "/data", "value": data}], type="json")
        return cm

    async def watch(self, selector: str) -> AsyncGenerator[tuple[str, ConfigMap | APIObject], None]:
        async for event, obj in self.api.watch(ConfigMap.kind, namespace=self.ns, label_selector=selector):
            yield event, obj
