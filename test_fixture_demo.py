
import pytest


@pytest.fixture
def sample_data():
    print("Preparing test data")

    return 100


def test_addition(sample_data):
    result = sample_data + 50

    assert result == 150
