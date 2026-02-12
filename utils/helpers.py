# utils/helpers.py

def integrate_alexa(device_id):
    """
    Integrate a device with Alexa.

    Args:
        device_id (str): The ID of the device to integrate.

    Returns:
        str: A message indicating the status of the integration.
    """
    try:
        # Code to integrate the device with Alexa
        return f"Device {device_id} integrated successfully with Alexa."
    except Exception as e:
        return f"Failed to integrate device {device_id} with Alexa. Error: {e}"

def send_email(recipient, subject, message):
    """
    Send an email.

    Args:
        recipient (str): The email address of the recipient.
        subject (str): The subject of the email.
        message (str): The body of the email.

    Returns:
        bool: True if the email was sent successfully, False otherwise.
    """
    try:
        # Code to send an email
        print(f"Sending email to {recipient}: Subject - {subject}, Message - {message}")
        return True
    except Exception as e:
        print(f"Failed to send email. Error: {e}")
        return False

def format_date(date):
    """
    Format a date string.

    Args:
        date (str): The date string to format.

    Returns:
        str: The formatted date string.
    """
    try:
        # Code to format the date
        import datetime
        parsed_date = datetime.datetime.strptime(date, "%Y-%m-%d")
        return parsed_date.strftime("%B %d, %Y")
    except Exception as e:
        print(f"Failed to format date. Error: {e}")
        return None

def validate_email(email):
    """
    Validate an email address.

    Args:
        email (str): The email address to validate.

    Returns:
        bool: True if the email is valid, False otherwise.
    """
    import re
    pattern = r'^[\w\.-]+@([\w-]+\.)+[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))