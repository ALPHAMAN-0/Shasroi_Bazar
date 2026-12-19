"""Markdown theke final report (Word + PDF) banai; pandoc ar LibreOffice lage."""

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

# A4 page, 1.75 cm margin, footer e page number
PAGE_SETUP = ('<w:footerReference w:type="default" r:id="rIdPageNumberFooter"/>'
              '<w:pgSz w:w="11906" w:h="16838"/>'
              '<w:pgMar w:top="1000" w:right="1000" w:bottom="1000" w:left="1000" '
              'w:header="500" w:footer="500" w:gutter="0"/>')
FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
          '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:t xml:space="preserve">Shasroi Bazar · {label} · page </w:t></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>'
          '</w:p></w:ftr>')


def set_page(docx: Path, code_size: int | None = None, label: str = "final-term report") -> None:
    """Pandoc output e A4 page ar page-number footer boshai; code_size dile code er font choto kori."""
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
                elif item.filename == "word/styles.xml" and code_size:
                    text = data.decode("utf-8")
                    text = re.sub(r'(w:styleId="VerbatimChar".*?<w:sz w:val=")\d+(")',
                                  lambda m: m.group(1) + str(code_size * 2) + m.group(2), text, flags=re.S)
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
            new.writestr("word/footer_page.xml", FOOTER.replace("{label}", label))


def page_count(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True)
    return int(re.search(r"Pages:\s+(\d+)", info.stdout).group(1))


def main() -> int:
    # onno .md dile (jemon contribution guide) oitao build kori; 7 page limit shudhu report e
    source = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOURCE
    docx, pdf = source.with_suffix(".docx"), source.with_suffix(".pdf")
    subprocess.run(["pandoc", str(source), "-o", str(docx), f"--reference-doc={TEMPLATE}",
                    f"--resource-path={FOLDER}"], check=True, cwd=FOLDER)
    if source == SOURCE:
        set_page(docx)
    else:
        set_page(docx, code_size=8, label="work split and code guide")
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(FOLDER),
                    str(docx)], check=True, capture_output=True)
    pages = page_count(pdf)
    if source != SOURCE:
        print(f"{docx.name} and {pdf.name}: {pages} pages")
        return 0
    print(f"{docx.name} and {pdf.name}: {pages} pages (limit {MAX_PAGES})")
    return 0 if pages <= MAX_PAGES else 1


if __name__ == "__main__":
    sys.exit(main())
