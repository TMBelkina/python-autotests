from src.main.api.fixtures.api_fixture import *
from src.main.api.fixtures.object_fixture import *
from src.main.api.fixtures.user_fixture import *
from src.main.api.fixtures.db_fixture import *
import pytest


from src.main.api.db.engine import engine
from src.main.api.db.models.user_table import Base

@pytest.fixture(scope="session", autouse=True)
def create_tables():

    print("\n=== Creating database tables ===")
    Base.metadata.create_all(bind=engine)
    print("=== Tables created ===")
    yield