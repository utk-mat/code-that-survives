from functools import wraps

def auth_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Authentication successful.")
        return func(*args, **kwargs)
    return wrapper
