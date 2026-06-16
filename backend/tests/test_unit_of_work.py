import pytest
from sqlalchemy.orm import sessionmaker

from app.core.unit_of_work import BaseUoW
from tests.conftest import SampleItem


def test_commit_on_clean_exit(patch_uow_session, test_engine):
    with BaseUoW() as uow:
        item = SampleItem(name="commit_test")
        uow.session.add(item)
        uow.session.flush()
        item_id = item.id

    verify_factory = sessionmaker(bind=test_engine)
    with verify_factory() as vsession:
        result = vsession.get(SampleItem, item_id)
    assert result is not None
    assert result.name == "commit_test"


def test_rollback_on_exception(patch_uow_session, test_engine):
    item_id = None
    with pytest.raises(ValueError):
        with BaseUoW() as uow:
            item = SampleItem(name="rollback_test")
            uow.session.add(item)
            uow.session.flush()
            item_id = item.id
            raise ValueError("forced error")

    verify_factory = sessionmaker(bind=test_engine)
    with verify_factory() as vsession:
        result = vsession.get(SampleItem, item_id)
    assert result is None


def test_second_uow_gets_fresh_session(patch_uow_session):
    """Each BaseUoW instantiation must create an independent session."""
    with BaseUoW() as uow1:
        session1 = uow1.session
    with BaseUoW() as uow2:
        session2 = uow2.session
    assert session1 is not session2
