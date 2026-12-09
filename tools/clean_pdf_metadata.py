"""Strip software and version details from the site's PDFs before they are published.

Keeps only the document title. Removes the Creator, Producer and any other info fields,
and the XMP metadata stream, which can name the tool and version that made the file.

Run after rebuilding any PDF:
    python3 -I tools/clean_pdf_metadata.py site/teacher-flyer.pdf es/site/folleto-docentes.pdf
Check with: pdfinfo <file>  (only the Title and page details should remain)
"""
import sys

import pikepdf

KEEP = {"/Title"}

for path in sys.argv[1:]:
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        info = pdf.docinfo
        for key in list(info.keys()):
            if key not in KEEP:
                del info[key]
        if "/Metadata" in pdf.Root:
            del pdf.Root["/Metadata"]
        pdf.save(path)
    print("cleaned", path)
