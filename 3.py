import random
import string


def make_password_generator(length):
    def generate_password():
        characters = string.ascii_letters + string.digits
        password = ''.join(random.choice(characters) for _ in range(length))
        return password

    return generate_password


gen = make_password_generator(8)
print(gen())
