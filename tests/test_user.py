import pytest
from models.user import User


def test_user_creation():
    user = User("Steven", "steven@example.com")

    assert user.name == "Steven"
    assert user.email == "steven@example.com"


def test_invalid_email_raises_error():
    with pytest.raises(ValueError):
        User("Steven", "bad-email")
