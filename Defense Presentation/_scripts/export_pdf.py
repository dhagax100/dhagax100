"""Export the deck to PDF with clean metadata (author only)."""
import os, shutil, subprocess, tempfile
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NAME = "MSc Defense - Nuradin Abdukadir Ahmed"
tmp = tempfile.mkdtemp()
shutil.copy(os.path.join(ROOT, NAME + ".pptx"), os.path.join(tmp, "deck.pptx"))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "deck.pptx"], cwd=tmp,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
d = pymupdf.open(os.path.join(tmp, "deck.pdf"))
d.set_metadata({"author": "Nuradin Abdukadir Ahmed", "title": "MSc Thesis Defense - Nuradin Abdukadir Ahmed",
                "subject": "MSc Thesis Defense", "creator": "", "producer": "", "keywords": ""})
d.save(os.path.join(tmp, "out.pdf"), garbage=3, deflate=True)
shutil.copy(os.path.join(tmp, "out.pdf"), os.path.join(ROOT, NAME + ".pdf"))
print("pdf pages:", len(d))
