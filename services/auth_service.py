from repositories.user_repo import UserRepository
from models.user import User
from core.security import hash_password, verify_password, create_access_token
from core.config import ACCESS_TOKEN_EXPIRE_MINUTES

class AuthService:

    def __init__(self):
        self.user_repo = UserRepository()

    def register(self, session, email: str, password: str):
        if self.user_repo.get_by_email(session, email):
            raise ValueError("User already exists")

        user = User(
            email=email,
            password_hash=hash_password(password),
            role="user"
        )
        return self.user_repo.create(session, user)

    def login(self, session, email: str, password: str):
        user = self.user_repo.get_by_email(session, email)
        if not user or not verify_password(password, user.password_hash):
            raise ValueError("Invalid credentials")

        token = create_access_token(
            {"sub": str(user.id), "role": user.role},
            ACCESS_TOKEN_EXPIRE_MINUTES
        )
        return token
