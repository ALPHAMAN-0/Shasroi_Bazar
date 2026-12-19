"""Build the final-term report (Word and PDF) from its Markdown source.

    python build_final_report.py

Needs pandoc and LibreOffice (soffice). Steps:
1. pandoc turns Shasroi_Bazar_Final_Term_Report.md into a .docx, with the fonts and spacing
   of report_template.docx;
2. the page is set to A4 with 1.75 cm margins (pandoc does not copy the page setup);
3. LibreOffice turns the .docx into a PDF, and the script checks the 7-page limit.
"""

import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

FOLDER = Path(__file__).parent
SOURCE = FOLDER / "Shasroi_Bazar_Final_Term_Report.md"
TEMPLATE = FOLDER / "report_template.docx"
DOCX = FOLDER / "Shasroi_Bazar_Final_Term_Report.docx"
PDF = FOLDER / "Shasroi_Bazar_Final_Term_Report.pdf"
MAX_PAGES = 7

# A4 (11906 x 16838 twentieths of a point), 1.75 cm margins, page number in the footer.
PAGE_SETUP = ('<w:footerReference w:type="default" r:id="rIdPageNumberFooter"/>'
              '<w:pgSz w:w="11906" w:h="16838"/>'
              '<w:pgMar w:top="1000" w:right="1000" w:bottom="1000" w:left="1000" '
              'w:header="500" w:footer="500" w:gutter="0"/>')
FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
          '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:t xml:space="preserve">Shasroi Bazar · final-term report · page </w:t></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>'
          '</w:p></w:ftr>')


def set_page(docx: Path) -> None:
    """Put the A4 page setup and a page-number footer into the pandoc output."""
    with tempfile.TemporaryDirectory() as temp:
        copy = Path(temp) / "in.docx"
        shutil.copy(docx, copy)
        with zipfile.ZipFile(copy) as old, zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as new:
            for item in old.infolist():
                data = old.read(item.filename)
                if item.filename == "word/document.xml":
                    text = data.decode("utf-8")
                    text = re.sub(r"<w:sectPr>(.*?)</w:sectPr>",
                                  lambda m: "<w:sectPr>" + PAGE_SETUP + m.group(1) + "</w:sectPr>",
                                  text, flags=re.S)
                    if 'xmlns:r="' not in text[:2000]:
                        sys.exit("document.xml has no r: namespace")
                    data = text.encode("utf-8")
                elif item.filename == "word/_rels/document.xml.rels":
                    text = data.decode("utf-8").replace(
                        "</Relationships>",
                        '<Relationship Id="rIdPageNumberFooter" Type="http://schemas.openxmlformats.org/'
                        'officeDocument/2006/relationships/footer" Target="footer_page.xml"/>'
                        "</Relationships>")
                    data = text.encode("utf-8")
                elif item.filename == "[Content_Types].xml":
                    text = data.decode("utf-8").replace(
                        "</Types>",
                        '<Override PartName="/word/footer_page.xml" ContentType="application/'
                        'vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
                    data = text.encode("utf-8")
                new.writestr(item, data)
            new.writestr("word/footer_page.xml", FOOTER)


def page_count(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True)
    return int(re.search(r"Pages:\s+(\d+)", info.stdout).group(1))


def main() -> int:
    subprocess.run(["pandoc", str(SOURCE), "-o", str(DOCX), f"--reference-doc={TEMPLATE}",
                    f"--resource-path={FOLDER}"], check=True, cwd=FOLDER)
    set_page(DOCX)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(FOLDER),
                    str(DOCX)], check=True, capture_output=True)
    pages = page_count(PDF)
    print(f"{DOCX.name} and {PDF.name}: {pages} pages (limit {MAX_PAGES})")
    return 0 if pages <= MAX_PAGES else 1


if __name__ == "__main__":
    sys.exit(main())
