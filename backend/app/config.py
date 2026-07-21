# config file is use to store the configuration settings of an application
# Instead of writing sensitive information (like database passwords or secret keys)
# directly in your code, you keep them in a .env file and load them through config.py.

import os                             # It helps Python communicate with the operating system
from dotenv import load_dotenv        # Without this package, Python cannot automatically read the .env file

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")         # secret key is use to validate the token cerated by JWT when a user is login
ALGORITHM = os.getenv("ALGORITHM")          # It is the algorithm used to sign JWT tokens.
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))     # if a variable do not exixt in our env then it resumes the code because we use (int) but defailt it is (string)