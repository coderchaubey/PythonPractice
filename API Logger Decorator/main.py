
from Logger import api_logger
import time


@api_logger
def get_user(user_id, include_posts=False):
    # Simulate API call
    time.sleep(0.1)
    if user_id < 0:
        raise ValueError("Invalid user ID")
    return {"id": user_id, "name": "John", "posts": [] if not include_posts else [1,2,3]}

@api_logger
def create_order(items, discount=0):
    total = sum(items) * (1 - discount)
    return {"total": total, "items_count": len(items)}

# Test calls
get_user(123)
create_order([10, 20, 30], discount=0.1)
get_user(-1)  # Should raise error