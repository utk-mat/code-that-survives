from functools import wraps

def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Booking Started.")
        return func(*args, **kwargs)
    return wrapper
