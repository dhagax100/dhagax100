"""Checks: render slides to PNG, words per slide, banned-word scan (slides + markdown deliverables)."""
import os, re, sys, glob, shutil, subprocess
from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NAME = "MSc Defense - Nuradin Abdukadir Ahmed"
PPTX = os.path.join(ROOT, NAME + ".pptx")
REND = os.path.join(ROOT, "_work", "render")

BANNED = [r"\bmay\b", r"\bmight\b", r"\bpotentially\b", r"it is worth noting", r"\bnotably\b", r"\bcrucial\b",
          r"\bdelve", r"\bleverage", r"\bcomprehensive\b", r"\brobust\b", r"\bshowcase", r"In this work:",
          r"Key takeaway", r"\bv2\b", r"\bfinal\b", r"(^|[.!?]\s+)So\b", r"\bthesis says\b", r"Figure \d", r"Table \d",
          r"Section \d", r"\bStep \d"]
BANNED_SLIDE_ONLY = [r"\bmy\b"]


def slide_texts(prs):
    out = []
    for s in prs.slides:
        parts = []
        for sh in s.shapes:
            if sh.has_text_frame:
                parts.append(sh.text_frame.text)
            if sh.has_table:
                for r in sh.table.rows:
                    for c in r.cells:
                        parts.append(c.text_frame.text)
        out.append(parts)
    return out


def main(render=True):
    prs = Presentation(PPTX)
    texts = slide_texts(prs)
    foot = "PTSC Receiver with Hollow Twisted Square Promoter"
    print("== words per slide (body text, title and footer excluded) ==")
    over = []
    for i, parts in enumerate(texts, 1):
        body = [p for p in parts[1:] if foot not in p and not re.fullmatch(r"\d+( / \d+)?", p.strip())]
        n = len(re.findall(r"[A-Za-z][A-Za-z\-–']+", " ".join(body)))
        flag = "  <-- over 60" if n > 60 else ""
        if flag:
            over.append(i)
        print(f"{i:2d}: {n:3d}  {parts[0][:50] if parts else ''}{flag}")
    print("over 60 words:", over)
    print("== banned-word scan: slides ==")
    hits = 0
    for i, parts in enumerate(texts, 1):
        t = "\n".join(parts)
        for b in BANNED + BANNED_SLIDE_ONLY:
            for mm in re.finditer(b, t, flags=re.I if b not in (r"(^|[.!?]\s+)So\b",) else 0):
                if b == r"\bmy\b" and "Acknowledg" in t:
                    continue
                hits += 1
                print(f"slide {i}: {b} -> ...{t[max(0, mm.start()-30):mm.end()+30]!r}")
    print("== banned-word scan: markdown deliverables ==")
    for md in glob.glob(os.path.join(ROOT, "*.md")):
        if os.path.basename(md) in ("PLAN.md", "BUILD.md", "Decisions for Nuradin.md", "Comments - task list.md",
                                    "Number trace.md", "Q&A preparation.md"):
            continue
        t = open(md, encoding="utf-8").read()
        for b in BANNED:
            for mm in re.finditer(b, t, flags=re.I if b != r"(^|[.!?]\s+)So\b" else 0):
                hits += 1
                print(f"{os.path.basename(md)}: {b} -> ...{t[max(0, mm.start()-30):mm.end()+30]!r}")
    print("banned hits:", hits)
    if render:
        shutil.rmtree(REND, ignore_errors=True)
        os.makedirs(REND)
        shutil.copy(PPTX, os.path.join(REND, "deck.pptx"))
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "deck.pptx"], cwd=REND,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        subprocess.run(["pdftoppm", "-png", "-r", "80", "deck.pdf", "s"], cwd=REND, check=True)
        print("rendered", len(glob.glob(os.path.join(REND, "s-*.png"))), "slides")


if __name__ == "__main__":
    main(render="--norender" not in sys.argv)
