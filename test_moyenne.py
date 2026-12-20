import pytest
from moyenne import moyenne

def test_moyenne_simple():
    assert moyenne([10, 20]) == 15

def test_list_vide():
    with pytest.raises(ValueError):
        moyenne([])