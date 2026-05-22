import random
import string

def random_email():

    letters = ''.join(random.choices(string.ascii_lowercase, k=5))

    return f"{letters}@gmail.com"


def take_screenshot(page, name):

    page.screenshot(path=f"screenshots/{name}.png")