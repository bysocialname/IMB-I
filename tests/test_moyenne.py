import pytest

from moyenne import mention, moy, note_max


def test_moyenne_simple() -> None:
    assert moy([10, 20]) == 15


def test_moyenne_list_vide() -> None:
    with pytest.raises(ValueError):
        moy([])


def test_note_max_simple() -> None:
    assert note_max([10, 15, 20]) == 20


def test_note_max_list_vide() -> None:
    with pytest.raises(ValueError):
        note_max([])


def test_mention() -> None:
    assert mention(5) == "Passable"
    assert mention(11) == "Assez bien"
    assert mention(14) == "Bien"
    assert mention(17.5) == "Tres bien"


def test_mention_over() -> None:
    with pytest.raises(ValueError):
        mention(-4)
        mention(24)
