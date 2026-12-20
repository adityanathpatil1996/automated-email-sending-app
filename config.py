import os
from dotenv import load_dotenv


def load_config():
    load_dotenv()

    email = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    if not email or not password:
        raise ValueError(
            "Email credentials are missing. Check your .env file.")

    return email, password
