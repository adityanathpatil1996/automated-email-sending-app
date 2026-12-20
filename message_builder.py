import mimetypes
from pathlib import Path
from email.message import EmailMessage


def create_message(sender):

    message = EmailMessage()

    recipients = input("Enter recipient emails (comma-separated): ")
    recipients = [recipient.strip()
                  for recipient in recipients.split(",") if recipient.strip()]

    if not recipients:
        raise ValueError("At least one recipient email is required.")

    subject = input("Enter email subject: ")
    body = input("Enter email message: ")

    message["From"] = sender
    message["To"] = ", ".join(recipients)
    message["Subject"] = subject

    message.set_content(body)

    file_paths = input(
        "Enter attachment paths (comma-separated, press Enter to skip): ")
    file_paths = file_paths.split(",")

    for file_path in file_paths:
        file_path = file_path.strip()

        if file_path:
            file_path = Path(file_path)

            try:
                with open(file_path, "rb") as file:
                    file_data = file.read()

            except FileNotFoundError:
                raise FileNotFoundError(f"Attachment not found: {file_path}")

            except PermissionError:
                raise PermissionError(f"Permission denied: {file_path}")

            mime_type, _ = mimetypes.guess_type(file_path)

            if mime_type is None:
                mime_type = "application/octet-stream"

            maintype, subtype = mime_type.split("/", 1)

            message.add_attachment(
                file_data,
                maintype=maintype,
                subtype=subtype,
                filename=file_path.name
            )

    return message
