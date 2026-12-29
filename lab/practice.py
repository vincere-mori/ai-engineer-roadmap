from math import ceil

from review import outcome, review


def pack_context(ranked, chunks, budget):
    raise NotImplementedError("04: pack_context")


def request_p95(attempts):
    raise NotImplementedError("07: request_p95")


def release(before, after, limit_ms):
    raise NotImplementedError("08: release")
