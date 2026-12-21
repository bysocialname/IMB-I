import pytest
from moyenne import moyenne, note_max, mention

def test_moyenne_simple():
    assert moyenne([10, 20]) == 15

def test_moyenne_list_vide():
    with pytest.raises(ValueError):
        moyenne([])

def test_note_max_simple():
    assert note_max([10, 15, 20]) == 20

def test_note_max_list_vide():
    with pytest.raises(ValueError):
        note_max([])

def test_mention():
    assert mention(5) == "Passable"
    assert mention(11) == "Assez bien"
    assert mention(14) == "Bien"
    assert mention(17.5) == "Tres bien"

def test_mention_over():
    with pytest.raises(ValueError):
        mention(-4)
        mention(24)