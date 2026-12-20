import smtplib


def send_email(email, password, message):

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.starttls()

            server.login(email, password)

            print("Successfully connected to Gmail!")

            server.send_message(message)

            print("Email sent successfully!")

    except smtplib.SMTPAuthenticationError:
        raise RuntimeError(
            "Gmail authentication failed. Check your credentials.")

    except smtplib.SMTPConnectError:
        raise RuntimeError("Could not connect to Gmail SMTP server.")

    except smtplib.SMTPServerDisconnected:
        raise RuntimeError("Gmail SMTP server disconnected unexpectedly.")

    except smtplib.SMTPException as error:
        raise RuntimeError(f"SMTP error: {error}")

    except OSError as error:
        raise RuntimeError(f"Network error: {error}")
