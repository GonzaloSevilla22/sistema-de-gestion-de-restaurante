from tests.conftest import SampleItem


def test_get_all_empty(item_repo):
    result = item_repo.get_all()
    assert result == []


def test_add_and_get_by_id(item_repo):
    added = item_repo.add(SampleItem(name="alpha"))
    assert added.id is not None
    found = item_repo.get_by_id(added.id)
    assert found is not None
    assert found.name == "alpha"


def test_get_by_id_nonexistent_returns_none(item_repo):
    result = item_repo.get_by_id(9999)
    assert result is None


def test_delete_existing_returns_true(item_repo):
    item = item_repo.add(SampleItem(name="to_delete"))
    result = item_repo.delete(item.id)
    assert result is True
    assert item_repo.get_by_id(item.id) is None


def test_delete_nonexistent_returns_false(item_repo):
    result = item_repo.delete(9999)
    assert result is False


def test_get_all_returns_all_items(item_repo):
    item_repo.add(SampleItem(name="first"))
    item_repo.add(SampleItem(name="second"))
    all_items = item_repo.get_all()
    assert len(all_items) == 2
    names = {i.name for i in all_items}
    assert names == {"first", "second"}
