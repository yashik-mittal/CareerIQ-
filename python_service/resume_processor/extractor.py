
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_text_from_pdf(pdf_path):

    try:
        # Read PDF
        reader = PdfReader(pdf_path)

        # Check encryption
        if reader.is_encrypted:
            print("Error: PDF is password protected.")
            return ""

        extracted_text = ""

        # Extract text from every page
        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        # Check extracted text
        if not extracted_text.strip():
            print("Warning: No readable text found.")
            return ""

        return extracted_text

    except FileNotFoundError:
        print("Error: PDF file not found.")
        return ""

    except PermissionError:
        print("Error: Permission denied.")
        return ""

    except PdfReadError:
        print("Error: Invalid or corrupted PDF.")
        return ""
