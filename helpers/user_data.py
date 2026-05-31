import random
import string

def generate_random_user():
    email = f"test_{''.join(random.choices(string.ascii_lowercase, k=8))}@example.com"
    password = ''.join(random.choices(string.digits, k=8))
    name = ''.join(random.choices(string.ascii_lowercase, k=6))
    return {"email": email, "password": password, "name": name}