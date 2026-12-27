
import re
import pdfplumber
from docx import Document


def extract_text(uploaded_file):
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf(uploaded_file)

    elif filename.endswith(".docx"):
        return extract_docx(uploaded_file)

    return ""


def extract_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_docx(file):
    document = Document(file)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    # Also extract text from tables
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + "\n"

    return text


# ---------------- CONTACT DETAILS EXTRACTION ----------------

def extract_contact_details(text):

    # Extract email address
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    email_matches = re.findall(email_pattern, text)

    email = email_matches[0] if email_matches else "Not detected"

    # Extract Indian mobile number
    phone_pattern = (
        r'(?<!\d)(?:\+?91[\s().-]*)?'
        r'(?:0[\s().-]*)?'
        r'([6-9](?:[\s().-]*\d){9})(?!\d)'
    )

    phone_matches = re.findall(phone_pattern, text)

    phone = "Not detected"

    if phone_matches:
        digits = re.sub(r'\D', '', phone_matches[0])

        if len(digits) == 10:
            phone = digits

    return email, phone
