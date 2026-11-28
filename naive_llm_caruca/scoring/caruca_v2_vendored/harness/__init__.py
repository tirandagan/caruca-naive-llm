# Vendored from tirandagan/caruca_v2 at commit cddf39f (tag pre-naive-split, 2026-11-28) for task 023.
# Source: src/caruca_v2/harness/__init__.py. Frozen copy; caruca_v2 may change its original without this copy following.
"""The evaluation harness (task 006): scoring, campaigns, and aggregation.

Everything here measures the pipeline; nothing here changes what a stage does. Prompt
files, decoding parameters, and stage behavior are out of bounds for this package —
a harness that edits the experiment is an experiment that edited itself.
"""
