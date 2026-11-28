# Vendored from tirandagan/caruca_v2 at commit cddf39f (tag pre-naive-split, 2026-11-28) for task 023.
# Source: src/caruca_v2/__init__.py. Frozen copy; caruca_v2 may change its original without this copy following.
"""caruca_v2 — LLM replication of caruca v1's specification-mining pipeline.

Every stage is a typed function under `stages/`; `cli.py` is a thin argparse wrapper
over those functions so an agent can call them directly.
"""

__version__ = "0.1.0"
