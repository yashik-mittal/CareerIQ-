
from pathlib import Path

from pypdf import PdfWriter

from resume_processor.extractor import extract_text_from_pdf


def create_test_pdf(file_path, text):
    writer = PdfWriter()
    page = writer.add_blank_page(width=300, height=300)

    # Add text using a simple PDF content stream.
    from reportlab.pdfgen import canvas

    pdf_canvas = canvas.Canvas(str(file_path))
    pdf_canvas.drawString(50, 200, text)
    pdf_canvas.save()


def test_extract_text_from_valid_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    create_test_pdf(pdf_path, "CareerIQ Python Resume")

    result = extract_text_from_pdf(str(pdf_path))

    assert isinstance(result, str)
    assert "CareerIQ Python Resume" in result


def test_missing_pdf_file():
    result = extract_text_from_pdf("missing_resume_file.pdf")

    assert result == ""


def test_invalid_pdf_file(tmp_path):
    pdf_path = tmp_path / "invalid.pdf"
    pdf_path.write_text("This is not a valid PDF file.")

    result = extract_text_from_pdf(str(pdf_path))

    assert result == ""


def test_empty_pdf(tmp_path):
    pdf_path = tmp_path / "empty.pdf"

    writer = PdfWriter()
    writer.add_blank_page(width=300, height=300)

    with open(pdf_path, "wb") as file:
        writer.write(file)

    result = extract_text_from_pdf(str(pdf_path))

    assert result == ""


def test_extractor_returns_string_for_sample_resume():
    sample_path = Path("datasets/sample_resume.pdf")

    if not sample_path.exists():
        return

    result = extract_text_from_pdf(str(sample_path))

    assert isinstance(result, str)
    assert len(result.strip()) > 0
