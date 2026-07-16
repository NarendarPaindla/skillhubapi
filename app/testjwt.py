from app.core.security import create_access_token
from app.core.security import hash_password

data={"email":"rahul@gmail.com","password":hash_password("pass123")}

token=create_access_token(
    {
        "email":data["email"]

    }
)

print(data)

print(f" token: {token}")