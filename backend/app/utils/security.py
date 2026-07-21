# security.py = this is the security files in FastAPI project because it protects users' passwords.
#  when a user enters its password then the password is hashed and then saved in DB

from passlib.context import CryptContext         # (passlib) library is use for hashing and verifying the password


pwd_context = CryptContext(                     # Create the object, that is use for password hashing
    schemes=["bcrypt"],                         # use (bycrypt) hashing algorithm to save the password in bycrypt form
    deprecated="auto"                           # agr koi user bhot time bad dobara loging krta h to passlib use automatic detetect kr lega kuki uska password phele se hi hashed form m save tha  
)

def hash_password(password: str) -> str:       # this fuction recieved a plain password  in string form
    return pwd_context.hash(password)          # but it give the hashed password in string form


def verify_password(plain_password: str, hashed_password: str) -> bool:    # This function is used during login to verify the password
    return pwd_context.verify(plain_password, hashed_password)             # Passlib hashes the plain password internally and compare the password given by user and stored password