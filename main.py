from config import load_config
from message_builder import create_message
from scheduler import schedule_email


def main():

    try:
        email, password = load_config()

        message = create_message(email)

        schedule_email(email, password, message)

    except (ValueError, FileNotFoundError, PermissionError, RuntimeError) as error:
        print(f"Error: {error}")

    except KeyboardInterrupt:
        print("\nEmail scheduling stopped.")


if __name__ == "__main__":
    main()
