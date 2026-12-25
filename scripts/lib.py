
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re

NAVY = RGBColor(0x14, 0x2B, 0x4A)
TEAL = RGBColor(0x0E, 0x6B, 0x6B)
GREY = RGBColor(0x55, 0x55, 0x55)
FONT = "Carlito"

def shade(cell, hexcolor):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hexcolor}"/>'))

def set_cell_margins(table, **kw):
    tblPr = table._tbl.tblPr
    m = parse_xml(f'<w:tblCellMar {nsdecls("w")}>' + ''.join(f'<w:{k} w:w="{v}" w:type="dxa"/>' for k, v in kw.items()) + '</w:tblCellMar>')
    tblPr.append(m)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

def add_hyperlink(paragraph, text, url, size=None, bold=False):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = parse_xml(f'<w:hyperlink {nsdecls("w")} xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:id="{r_id}"/>')
    r = parse_xml(f'<w:r {nsdecls("w")}><w:rPr><w:rStyle w:val="Hyperlink"/><w:color w:val="0B5CAD"/><w:u w:val="single"/>'
                  + (f'<w:sz w:val="{int(size*2)}"/>' if size else '') + ('<w:b/>' if bold else '') +
                  f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/></w:rPr><w:t xml:space="preserve"></w:t></w:r>')
    r.find(qn('w:t')).text = text
    h.append(r)
    paragraph._p.append(h)

TOKEN = re.compile(r'(\*\*[^*]+\*\*|\[\[[^\]]+\]\]|\`[^\`]+\`)')

def rich(p, text, size=None, color=None, bold=False, italic=False):
    for tok in TOKEN.split(text):
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            rich(p, tok[2:-2], size, color, True, italic)
        elif tok.startswith('[[') and tok.endswith(']]'):
            label, url = tok[2:-2].split('|', 1)
            add_hyperlink(p, label, url, size, bold)
        elif tok.startswith('\`') and tok.endswith('\`'):
            r = p.add_run(tok[1:-1]); r.font.name = "Liberation Mono"; r._element.rPr.rFonts.set(qn('w:eastAsia'), "Liberation Mono")
            if size: r.font.size = Pt(size - 0.5)
            r.bold = bold
        else:
            r = p.add_run(tok)
            r.bold = bold; r.italic = italic
            if size: r.font.size = Pt(size)
            if color: r.font.color.rgb = color
    return p

def new_doc(footer_text, landscape=False, margins=(0.8, 0.8, 0.75, 0.75), base=10.5):
    d = Document()
    st = d.styles['Normal']
    st.font.name = FONT; st.font.size = Pt(base)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    st.paragraph_format.space_after = Pt(4)
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.line_spacing = 1.08
    for name, size, color, before, after in [('Heading 1', 17, NAVY, 14, 6), ('Heading 2', 13.5, TEAL, 11, 4), ('Heading 3', 11.5, NAVY, 8, 3), ('Title', 26, NAVY, 0, 4)]:
        s = d.styles[name]
        s.font.name = FONT; s.font.size = Pt(size); s.font.color.rgb = color; s.font.bold = True
        s.element.rPr.rFonts.set(qn('w:ascii'), FONT); s.element.rPr.rFonts.set(qn('w:hAnsi'), FONT)
        s.paragraph_format.space_before = Pt(before); s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.keep_with_next = True
    for name in ['List Bullet', 'List Number']:
        try:
            s = d.styles[name]; s.font.name = FONT; s.font.size = Pt(base)
        except KeyError:
            pass
    sec = d.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Inches(11), Inches(8.5)
    sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin = [Inches(x) for x in margins]
    # footer with page numbers
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(footer_text + "   ·   Page "); r.font.size = Pt(8.5); r.font.color.rgb = GREY; r.font.name = FONT
    for instr in ['PAGE']:
        fld = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="{instr}"><w:r><w:rPr><w:sz w:val="17"/><w:color w:val="555555"/></w:rPr><w:t>1</w:t></w:r></w:fldSimple>')
        fp._p.append(fld)
    r = fp.add_run(" of "); r.font.size = Pt(8.5); r.font.color.rgb = GREY
    fp._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="NUMPAGES"><w:r><w:rPr><w:sz w:val="17"/><w:color w:val="555555"/></w:rPr><w:t>1</w:t></w:r></w:fldSimple>'))
    return d

def title_block(d, kicker, title, subtitle=None, meta=None):
    p = d.add_paragraph(); r = p.add_run(kicker.upper()); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = TEAL
    p.paragraph_format.space_after = Pt(2)
    p = d.add_paragraph(style='Title'); p.add_run(title)
    if subtitle:
        p = d.add_paragraph(); rich(p, subtitle, 12.5, NAVY)
        p.paragraph_format.space_after = Pt(3)
    if meta:
        p = d.add_paragraph(); rich(p, meta, 9.5, GREY)
    # rule
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(6)
    p._p.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="1" w:color="0E6B6B"/></w:pBdr>'))

def H(d, text, level=1):
    h = d.add_heading(text, level=level)
    if getattr(d, '_pending_break', False):
        h.paragraph_format.page_break_before = True
        d._pending_break = False
    return h

def P(d, text, size=None, bold=False, italic=False, color=None, align=None, after=None, keep=False):
    p = d.add_paragraph()
    rich(p, text, size, color, bold, italic)
    if align == 'center': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if keep: p.paragraph_format.keep_with_next = True
    return p

def B(d, text, level=0, size=None):
    p = d.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    rich(p, text, size)
    p.paragraph_format.space_after = Pt(2)
    return p

def N(d, text, size=None):
    p = d.add_paragraph(style='List Number')
    rich(p, text, size)
    p.paragraph_format.space_after = Pt(2)
    return p

def callout(d, label, text, fill="EAF3F3", border="0E6B6B", size=None):
    t = d.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0)
    shade(c, fill)
    tcPr = c._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="18" w:color="{border}"/><w:top w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/></w:tcBorders>'))
    p = c.paragraphs[0]
    if label:
        r = p.add_run(label + "  "); r.bold = True; r.font.color.rgb = NAVY
        if size: r.font.size = Pt(size)
    rich(p, text, size)
    set_cell_margins(t, top=80, bottom=80, left=140, right=140)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def code(d, lines, size=9.5):
    t = d.add_table(rows=1, cols=1)
    c = t.cell(0, 0); shade(c, "F3F4F6")
    first = True
    for ln in lines:
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        r = p.add_run(ln); r.font.name = "Liberation Mono"; r.font.size = Pt(size)
        r._element.rPr.rFonts.set(qn('w:eastAsia'), "Liberation Mono")
        p.paragraph_format.space_after = Pt(0)
    set_cell_margins(t, top=60, bottom=60, left=140, right=140)
    d.add_paragraph().paragraph_format.space_after = Pt(2)

def table(d, headers, rows, widths=None, size=9.5, header_fill="142B4A", zebra=True, bold_last=False, aligns=None):
    t = d.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]; shade(c, header_fill)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        rich(p, h, size, RGBColor(0xFF, 0xFF, 0xFF), True)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        last = bold_last and ri == len(rows) - 1
        for i, val in enumerate(row):
            c = cells[i]
            if zebra and ri % 2 == 1: shade(c, "F2F6F8")
            if last: shade(c, "E3ECEC")
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            rich(p, str(val), size, None, last)
            if aligns and aligns[i] == 'r': p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for row in t.rows:
        no_split(row)
    if widths:
        t.autofit = False
        tblPr = t._tbl.tblPr
        tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    set_cell_margins(t, top=40, bottom=40, left=80, right=80)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def page_break(d):
    d._pending_break = True



def checkbox_lines(d, items, size=None):
    for it in items:
        p = d.add_paragraph(); rich(p, "☐  " + it, size)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.left_indent = Inches(0.2)
