import pytest


@pytest.fixture()
def setup():
    print("I will be executing first")
    yield
    print("I will be executing last")

@pytest.fixture()
def dataLoad():
    print("user profile data is being created")
    return ["Shubham", "Siddharth", "shubhamsid9@gmail.com"]



