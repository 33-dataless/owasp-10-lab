from pwdlib import PasswordHash

class PasswordHasher:
    def __init__(self):
        self.pswd_hash = PasswordHash.recommended()

    async def hash_password(self, password: str) -> str:
        return self.pswd_hash.hash(password)

    async def verify_password(self, password: str, hashed_password: str) -> str:
        return self.pswd_hash.verify(password, hashed_password)
        