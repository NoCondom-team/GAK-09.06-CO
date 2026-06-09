#!/usr/bin/env python3
"""Generate Spanish HTML content from text.docx following index.html structure."""

import zipfile
import xml.etree.ElementTree as ET
import re

DOCX_PATH = "/workspace/text.docx"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W_T = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"


def load_paragraphs():
    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        xml_content = z.read("word/document.xml").decode("utf-8")
    root = ET.fromstring(xml_content)
    paras = []
    for para in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
        parts = []
        for run in para.findall(".//w:r", NS):
            texts = []
            for t in run.iter(W_T):
                if t.text:
                    texts.append(t.text)
                if t.tail:
                    texts.append(t.tail)
            text = "".join(texts)
            if not text:
                continue
            rpr = run.find("w:rPr", NS)
            bold = rpr is not None and rpr.find("w:b", NS) is not None
            italic = rpr is not None and rpr.find("w:i", NS) is not None
            color_elem = rpr.find("w:color", NS) if rpr is not None else None
            color = None
            if color_elem is not None:
                color = color_elem.get(
                    "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val"
                )
            parts.append({"text": text, "bold": bold, "italic": italic, "color": color})
        if parts:
            paras.append(parts)
    return paras


def runs_to_html(parts, wrap_p=True):
    inner = ""
    for part in parts:
        t = part["text"]
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        if part["italic"]:
            t = f"<i>{t}</i>"
        if part["bold"]:
            t = f"<b>{t}</b>"
        if part.get("color") and part["color"] not in (None, "auto"):
            color = part["color"]
            if color.upper() in ("FF0000", "C00000", "B90030"):
                t = f'<b style="color: red !important;">{t}</b>'
        inner += t
    if not inner:
        return ""
    if wrap_p:
        return f"<p>{inner}</p>"
    return inner


def p(paras, idx):
    return runs_to_html(paras[idx])


def h1(paras, idx):
    return f"<h1>{runs_to_html(paras[idx], wrap_p=False)}</h1>"


def img_block(src):
    return (
        f'<p style="text-align: center;">\n'
        f'    <img src="{src}" style="max-width: 700px; width: 100%;" loading="lazy">\n'
        f"</p>"
    )


def italic_block(indices, paras):
    lines = ["<i>"]
    for idx in indices:
        lines.append(f"    {p(paras, idx)}")
    lines.append("</i>")
    return "\n".join(lines)


def build_content(paras):
    chunks = []

    # Title paragraph P0 is handled separately in <title>
    chunks.append(h1(paras, 1))
    chunks.append("<br>")
    for idx in range(2, 7):
        chunks.append(p(paras, idx))
    chunks.append(img_block("doc4.png"))
    chunks.append(h1(paras, 7))
    chunks.append(p(paras, 8))
    chunks.append(img_block("rep1.png"))
    for idx in range(9, 15):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 15))
    chunks.append(p(paras, 16))
    chunks.append(img_block("doc1.png"))
    for idx in range(17, 20):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 20))
    for idx in range(21, 24):
        chunks.append(p(paras, idx))
    chunks.append(h1(paras, 24))
    for idx in range(25, 29):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 29))
    chunks.append(p(paras, 30))
    chunks.append(img_block("rep2.png"))
    chunks.append(p(paras, 31))
    chunks.append(h1(paras, 32))
    chunks.append(p(paras, 33))
    chunks.append(p(paras, 34))
    chunks.append(img_block("doc2.png"))
    for idx in range(35, 37):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 37))
    chunks.append(p(paras, 38))
    chunks.append(p(paras, 39))
    chunks.append(h1(paras, 40))
    for idx in range(41, 52):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 52))
    chunks.append(p(paras, 53))
    chunks.append(img_block("rep3.png"))
    chunks.append(img_block("doc3.png"))
    chunks.append(p(paras, 54))
    chunks.append(h1(paras, 55))
    for idx in range(56, 61):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 61))
    chunks.append(img_block("k1.jpg"))
    for idx in range(62, 68):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 68))
    chunks.append(p(paras, 69))
    chunks.append(img_block("k2.jpg"))
    chunks.append(h1(paras, 70))
    for idx in range(71, 76):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 76))
    chunks.append(p(paras, 77))
    chunks.append(img_block("nk3.jpg"))
    for idx in range(78, 82):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 82))
    chunks.append(p(paras, 83))
    chunks.append(img_block("nk2.jpg"))
    chunks.append(h1(paras, 84))
    chunks.append(p(paras, 85))
    chunks.append("<br>")

    condition_blocks = [
        (86, "k1.jpg", 87),
        (88, "k2.jpg", 89),
        (90, "nk3.jpg", 91),
        (92, "nk2.jpg", 93),
        (94, "nk1.jpg", 95),
    ]
    for h_idx, img, p_idx in condition_blocks:
        chunks.append(h1(paras, h_idx))
        chunks.append(img_block(img))
        chunks.append(p(paras, p_idx))
        chunks.append("<br>")

    for idx in range(96, 99):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 99))
    chunks.append(p(paras, 100))
    chunks.append(img_block("rep4.png"))
    chunks.append(img_block("doc4.png"))
    chunks.append(h1(paras, 101))
    for idx in range(102, 107):
        chunks.append(p(paras, idx))
    chunks.append(img_block("k6.jpg"))
    for idx in range(107, 111):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 111))
    chunks.append(p(paras, 112))
    chunks.append(h1(paras, 113))
    chunks.append(img_block("doc1.png"))
    for idx in range(114, 118):
        chunks.append(p(paras, idx))
    chunks.append(img_block("k7.jpg"))
    chunks.append(p(paras, 118))
    chunks.append(p(paras, 119))
    chunks.append(img_block("k8.jpg"))
    for idx in range(120, 127):
        chunks.append(p(paras, idx))
    chunks.append(img_block("k9.jpg"))
    chunks.append(p(paras, 127))

    chunks.append(h1(paras, 128))
    chunks.append(p(paras, 129))
    chunks.append(p(paras, 130))
    chunks.append(img_block("rep1.png"))
    chunks.append(h1(paras, 131))
    chunks.append(img_block("doc1.png"))
    for idx in range(132, 139):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 139))
    chunks.append(p(paras, 140))
    chunks.append(h1(paras, 141))
    chunks.append(img_block("bigOt1.jpg"))
    chunks.append(italic_block(range(142, 148), paras))
    chunks.append("<br>")
    chunks.append(h1(paras, 148))
    chunks.append(img_block("bigOt2.jpg"))
    chunks.append(italic_block(range(149, 152), paras))
    chunks.append("<br>")
    chunks.append(h1(paras, 152))
    chunks.append(img_block("bigOt3.jpg"))
    chunks.append(italic_block(range(153, 157), paras))
    chunks.append("<br>")

    chunks.append(h1(paras, 157))
    chunks.append(p(paras, 158))
    chunks.append(img_block("doc2.png"))
    for idx in range(159, 163):
        chunks.append(p(paras, idx))
    chunks.append(img_block("k10.jpg"))
    for idx in range(163, 167):
        chunks.append(p(paras, idx))
    chunks.append(img_block("k11.jpg"))
    chunks.append(p(paras, 167))

    chunks.append(h1(paras, 168))
    chunks.append(p(paras, 169))
    chunks.append(h1(paras, 170))
    chunks.append(p(paras, 171))
    chunks.append(p(paras, 172))
    for idx in range(173, 179):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 179))
    chunks.append(img_block("rep2.png"))
    chunks.append(p(paras, 180))
    chunks.append(h1(paras, 181))
    for idx in range(182, 185):
        chunks.append(p(paras, idx))
    chunks.append(img_block("doc1-1.png"))
    for idx in range(185, 187):
        chunks.append(p(paras, idx))

    chunks.append(h1(paras, 187))
    chunks.append(p(paras, 188))
    chunks.append(h1(paras, 189))
    chunks.append(p(paras, 190))
    chunks.append(p(paras, 191))
    chunks.append(img_block("k12.jpg"))
    chunks.append(p(paras, 192))
    chunks.append(img_block("k13.jpg"))
    chunks.append(p(paras, 193))

    chunks.append(h1(paras, 194))
    chunks.append(p(paras, 195))
    chunks.append(h1(paras, 196))
    for idx in range(197, 200):
        chunks.append(p(paras, idx))
    chunks.append(h1(paras, 200))
    chunks.append(p(paras, 201))
    chunks.append(h1(paras, 202))
    for idx in range(203, 211):
        chunks.append(p(paras, idx))
    chunks.append(img_block("doc1-1.png"))
    chunks.append(p(paras, 211))

    chunks.append(h1(paras, 212))
    chunks.append(img_block("bigOt4.jpg"))
    chunks.append(italic_block(range(213, 215), paras))
    chunks.append("<br>")
    chunks.append(h1(paras, 215))
    chunks.append(img_block("bigOt5.jpg"))
    chunks.append(italic_block(range(216, 218), paras))
    chunks.append("<br>")
    chunks.append(h1(paras, 218))
    chunks.append(img_block("b6.jpg"))
    chunks.append(italic_block(range(219, 220), paras))
    chunks.append("<br>")

    chunks.append(h1(paras, 220))
    for idx in range(221, 224):
        chunks.append(p(paras, idx))
    chunks.append("<br>")
    chunks.append("<h1>Para pedir Gota Africana</h1>")
    chunks.append(
        "<p>Ingrese su nombre y número de teléfono en el formulario de abajo. "
        "Un asistente le devolverá la llamada para la consulta y confirmación. "
        "En dos o tres días recibirá el Gota Africana original. Sin pago por adelantado. "
        "Envío a toda Colombia.</p>"
    )
    chunks.append("<br>")

    return "\n".join(chunks)


def get_title(paras):
    return runs_to_html(paras[0], wrap_p=False)


def get_comments(paras):
    comments = []
    for idx in range(225, 241):
        parts = paras[idx]
        name = parts[0]["text"].rstrip(":").strip()
        text_parts = parts[1:] if len(parts) > 1 else []
        text = runs_to_html(text_parts, wrap_p=False) if text_parts else ""
        comments.append((name, text))
    return comments


if __name__ == "__main__":
    paras = load_paragraphs()
    print("TITLE:", get_title(paras)[:120])
    print("COMMENTS:", len(get_comments(paras)))
    content = build_content(paras)
    with open("/workspace/content_spanish.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("Written", len(content), "chars")
