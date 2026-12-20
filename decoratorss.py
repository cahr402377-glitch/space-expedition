import time
from functools import wraps


def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Starting {func.__name__}")
        try:
            return func(*args, **kwargs)
        finally:
            print(f"[LOG] Finished {func.__name__}")
    return wrapper


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"[TIMER] Function: {func.__name__}")
            print(f"[TIMER] Execution time: {elapsed:.4f} seconds")
    return wrapper
