import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.user import User


def test_user_creation():
    user = User("Ashli", "ashli@email.com")

    assert user.name == "Ashli"
    assert user.email == "ashli@email.com"