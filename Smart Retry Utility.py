import time
import random

def retry(func, retries=3, delay=1, backoff=2):
    def wrapper(*args, **kwargs):
        current_delay = delay
        for attempt in range(retries):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if attempt == retries - 1:
                    raise
                time.sleep(current_delay + random.uniform(0, 0.5))
                current_delay *= backoff
    return wrapper