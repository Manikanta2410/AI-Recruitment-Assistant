
import re


def anonymize_resume(text):

    # Hide email addresses
    text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL HIDDEN]',
        text
    )

    # Hide phone numbers
    text = re.sub(
        r'(?<!\w)(?:\+?\d{1,3}[-.\s]?)?(?:\d[-.\s]?){10}(?!\w)',
        '[PHONE HIDDEN]',
        text
    )

    return text
