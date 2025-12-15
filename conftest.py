import json
from pathlib import Path

import pytest


@pytest.fixture(scope="function")
# Lấy account từ json
def account_setup():
    path = Path(__file__).parent/ "data" / "account.json"
    with open(path, "r") as file:
        accounts = json.load(file)
    return accounts["username"], accounts["password"]