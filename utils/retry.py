import datetime 
import time 
from functools import wraps

def retry(attempts=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts+1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed with error: {e}")
                    time.sleep(delay)
            raise Exception("Max retry attempts exceeded")
        return wrapper
    return decorator
