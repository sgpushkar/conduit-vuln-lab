import os

import pytest

os.environ.setdefault("SECRET_KEY", "only-for-tests")

from shop import create_app  # noqa: E402


@pytest.fixture
def client():
    return create_app().test_client()
