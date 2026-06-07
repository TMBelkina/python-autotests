from src.main.api.db.models.user_table import User

class UserCrudDb:
    @staticmethod
    def get_user_by_username(db_session, username: str):
        return db_session.query(User).filter_by(username=username).first()