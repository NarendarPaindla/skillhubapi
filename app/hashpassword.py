from core.security import hash_password,verify_password

plainpass="pass123"
hashpassword=hash_password(plainpass)

print("=========hashed password======")
print(hashpassword)

print("====verification=====")
print(verify_password("hello123",hashpassword))