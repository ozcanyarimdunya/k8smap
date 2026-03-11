# k8smap

Demo from the article *[Using Kubernetes ConfigMaps as a Real-Time State Store](#)*.

Watches ConfigMaps by label selector and fans out events to multiple async subscribers — no polling, no broker, pure
`asyncio`.

## Run

```bash
uv sync
uv run python -m k8smap
```

Three clients start and block, waiting for events: a **logger** (every event), a **counter** (total count), and a
**filter** (ADDED only).

## Trigger events

In a second terminal, create a ConfigMap with the `app=demo` label:

```bash
kubectl apply -f - <<EOF
apiVersion: v1
kind: ConfigMap
metadata:
  name: my-config
  labels:
    app: demo
data:
  environment: staging
EOF
```

Update it (re-apply with different data), or delete it:

```bash
kubectl delete configmap my-config
```

All labeled ConfigMaps are picked up automatically. Unlabelled ones are ignored.

## Requirements

- Python 3.11+
- A running Kubernetes cluster (kind, k3s, or Docker Desktop)
- `kubectl` pointed at your cluster
