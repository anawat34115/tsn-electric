# TSN Electric — Elementor native builder (homepage, widgets only, no custom CSS)
import json, random, re, urllib.parse
random.seed(20261216)
M = json.load(open('/home/claude/tsn/wp/media.json'))   # key -> {id,url}

# ---- tokens (DESIGN.md / draft "แบบ 1 พื้นเทา") ----
PAGE = '#34373D'; TOP = '#1A1C20'; LINE_C = '#2C2F37'; PAPER = '#FFFFFF'; INK = '#121317'
TX = '#16171B'; MU = '#5C5F68'; MUD = '#A9ABB3'; SUBL = '#C9CBD1'; HL = '#E2E2E6'
OR = '#F26A1B'; ORH = '#FF7D33'; ORD = '#C24E0C'; ORS = '#FCE3D2'; LG = '#06C755'; LGH = '#05B34C'
HEAD = 'Kanit'; BODY = 'IBM Plex Sans Thai'; COND = 'Barlow Condensed'
LINE = 'https://line.me/R/ti/p/@tsnelectric'
ADDR = '2/382 ซอยนิมิตรใหม่ 1 แขวงมีนบุรี เขตมีนบุรี กรุงเทพมหานคร 10510'
MAPS = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(ADDR)
BOX = 1368

_ids = set()
def nid():
    while True:
        i = '%07x' % random.getrandbits(28)
        if i not in _ids: _ids.add(i); return i
def D(t, r=None, b=None, l=None, unit='px'):
    r = t if r is None else r; b = t if b is None else b; l = r if l is None else l
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": (t == r == b == l)}
def S(v, unit='px'): return {"unit": unit, "size": v, "sizes": []}
def GAP(v, r=None): r = v if r is None else r; return {"column": str(v), "row": str(r), "isLinked": v == r, "unit": "px", "size": v}
def L(url, ext=False): return {"url": url, "is_external": "on" if ext else "", "nofollow": "", "custom_attributes": ""}
def IMG(k): return {"id": M[k]['id'], "url": M[k]['url'], "alt": "", "source": "library"}
def typo(fam, size, weight, lh=None, tab=None, mob=None, pre='typography', ls=None, tr=None):
    d = {f"{pre}_typography": "custom", f"{pre}_font_family": fam, f"{pre}_font_weight": str(weight), f"{pre}_font_size": S(size)}
    if tab: d[f"{pre}_font_size_tablet"] = S(tab)
    if mob: d[f"{pre}_font_size_mobile"] = S(mob)
    if lh: d[f"{pre}_line_height"] = S(lh, 'em')
    if ls is not None: d[f"{pre}_letter_spacing"] = S(ls)
    if tr: d[f"{pre}_text_transform"] = tr
    return d
def W(kind, s): return {"id": nid(), "elType": "widget", "widgetType": kind, "settings": s, "elements": []}
def C(s, ch=None, tag=None):
    base = {"content_width": "full", "flex_direction": "column", "padding": D(0)}
    base.update(s)
    if tag: base["html_tag"] = tag
    return {"id": nid(), "elType": "container", "settings": base, "elements": ch or [], "isInner": True}

# Thai words that must not break mid-word
_NW = sorted(['ครบวงจร', 'อุปกรณ์ไฟฟ้า', 'ช่างไฟฟ้า', 'ผู้รับเหมา', 'งานโครงการ', 'ระบบไฟฟ้า', 'ใบเสนอราคา', 'จัดจำหน่าย',
              'ชั้นนำ', 'เกี่ยวกับเรา', 'วิสัยทัศน์', 'พันธกิจ', 'อิเล็คทริค', 'ตู้โหลดเซ็นเตอร์', 'เทอร์มินอลบล็อก',
              'ท่อร้อยสายไฟ', 'รางเดินสายไฟ', 'อุปกรณ์ประกอบท่อ', 'ความไว้วางใจ', 'มืออาชีพ', 'ต่างจังหวัด', 'หน้างาน', 'จบในที่เดียว', 'ความต้องการ', 'หนาพิเศษ', 'ท่ออ่อนเหล็ก', 'ท่ออ่อนกันน้ำ', 'ล็อคนัท', 'คอนดูทบอดี้', 'IEC 60502-1', 'มอก.11-2553', 'งบประมาณ'], key=len, reverse=True)
_NWRE = re.compile('|'.join(_NW))
def TH(t): return _NWRE.sub(lambda m: '<span style="white-space:nowrap">%s</span>' % m.group(0), t)

def H(text, tag, color, size, weight=600, fam=HEAD, lh=1.3, tab=None, mob=None, align='start', extra=None, link=None, ls=None, tr=None):
    s = {"title": TH(text), "header_size": tag, "title_color": color, "align": align}
    s.update(typo(fam, size, weight, lh, tab, mob, ls=ls, tr=tr))
    if link: s["link"] = link
    if extra: s.update(extra)
    return W('heading', s)
def P(html, color=MU, size=16, tab=None, mob=None, align='start', lh=1.7, extra=None, weight=400):
    s = {"editor": TH(html), "text_color": color, "align": align}
    s.update(typo(BODY, size, weight, lh, tab, mob))
    if extra: s.update(extra)
    return W('text-editor', s)
def BTN(text, url, variant='or', icon=None, ext=False, align='left', extra=None, small=False):
    s = {"text": text, "link": L(url, ext), "align": align, "text_padding": D(12 if small else 14, 20 if small else 24),
         "border_radius": D(8), "border_border": "solid", "border_width": D(2)}
    s.update(typo(HEAD, 15 if small else 16, 600, 1.2))
    if icon:
        s.update({"selected_icon": {"value": icon, "library": "fa-brands" if icon.startswith('fab') else "fa-solid"},
                  "icon_align": "left", "icon_indent": S(8)})
    pal = {'or': (OR, '#FFFFFF', ORH), 'line': (LG, '#FFFFFF', LGH)}
    if variant in pal:
        bg, fg, hv = pal[variant]
        s.update({"background_color": bg, "button_text_color": fg, "border_color": bg,
                  "hover_color": fg, "button_background_hover_color": hv, "button_hover_border_color": hv})
    else:  # ghost on white
        s.update({"background_color": "rgba(0,0,0,0)", "button_text_color": TX, "border_color": TX,
                  "hover_color": "#FFFFFF", "button_background_hover_color": TX, "button_hover_border_color": TX})
    if extra: s.update(extra)
    return W('button', s)
def IMAGE(k, extra=None):
    s = {"image": IMG(k), "image_size": "full", "width": S(100, '%')}
    if extra: s.update(extra)
    return W('image', s)
def ICON_LIST(items, color, icolor, size=15, inline=False, extra=None, gap=8, fam=BODY, weight=400):
    s = {"icon_list": [], "icon_color": icolor, "text_color": color, "text_color_hover": OR, "icon_size": S(18),
         "space_between": S(gap), "icon_self_align": "left"}
    if inline: s["view"] = "inline"
    s.update(typo(fam, size, weight, 1.5, pre='icon_typography'))
    for text, icon, url, ext in items:
        it = {"_id": nid(), "text": text, "selected_icon": {"value": icon or "", "library": ("fa-brands" if (icon or '').startswith('fab') else "fa-solid") if icon else ""}}
        if url: it["link"] = L(url, ext)
        s["icon_list"].append(it)
    if extra: s.update(extra)
    return W('icon-list', s)

def band(children, bg, pad=(80, 64, 56), tag='section', anchor=None, extra=None, inner_extra=None):
    ins = {"content_width": "boxed", "boxed_width": S(BOX), "flex_gap": GAP(40), "flex_gap_mobile": GAP(32),
           "padding": D(0, 24), "padding_mobile": D(0, 16), "width": S(100, '%')}
    if inner_extra: ins.update(inner_extra)
    inner = C(ins, children)
    s = {"flex_align_items": "center", "background_background": "classic", "background_color": bg,
         "padding": D(pad[0], 0), "padding_tablet": D(pad[1], 0), "padding_mobile": D(pad[2], 0)}
    if anchor: s["_element_id"] = anchor
    if extra: s.update(extra)
    e = C(s, [inner], tag); e['isInner'] = False; return e

def sec_head(title, sub=None, tcolor=OR, scolor=SUBL):
    ch = [H(title, 'h2', tcolor, 36, 600, HEAD, 1.3, 32, 26, 'center')]
    if sub: ch.append(P(sub, scolor, 16, None, None, 'center'))
    return C({"flex_gap": GAP(8), "width": S(100, '%'), "flex_align_items": "center"}, ch)

# ---------------- header ----------------
def brand_lockup(size=48, sub=True, color='#FFFFFF', subc=MUD):
    logo = IMAGE('logo', {"width": S(size), "width_mobile": S(40), "_element_width": "auto", "link_to": "custom", "link": L('/'),
                          "image": {**IMG('logo'), "alt": "หน้าแรก บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด"}})
    name = H('บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด' + ('<br><span style="font-family:\'IBM Plex Sans Thai\';font-weight:500;font-size:0.82em;color:%s;white-space:nowrap">THREE.S.N. ELECTRIC CO., LTD.</span>' % subc if sub else ''),
             'p', color, 14, 600, HEAD, 1.4, None, 12, 'start',
             {"_element_width": "auto", "_padding": D(0, 0, 0, 12), "_border_border": "solid", "_border_width": D(0, 0, 0, 1), "_border_color": LINE_C})
    return C({"flex_direction": "row", "flex_wrap": "nowrap", "flex_wrap_mobile": "nowrap", "flex_align_items": "center", "flex_gap": GAP(12),
              "width": S(40, '%'), "width_tablet": S(70, '%'), "width_mobile": S(70, '%')}, [logo, name])

def header():
    nav = ICON_LIST([(t, None, u, False) for t, u in [('หน้าแรก', '/'), ('เกี่ยวกับเรา', '#about'), ('สินค้า', '#products'),
                                                     ('คำถามที่พบบ่อย', '#faq'), ('ติดต่อเรา', '#contact')]],
                    '#FFFFFF', OR, 15, True, {"space_between": S(32), "hide_tablet": "hidden-tablet", "hide_mobile": "hidden-mobile",
                                              "_element_width": "auto"}, fam=HEAD, weight=500)
    cont = ICON_LIST([('081-817-9489', 'fas fa-phone', 'tel:0818179489', False), ('@tsnelectric', 'fab fa-line', LINE, True)],
                     '#FFFFFF', OR, 14, True, {"space_between": S(24), "hide_tablet": "hidden-tablet", "hide_mobile": "hidden-mobile",
                                               "_element_width": "auto"}, weight=600)
    mline = BTN('LINE', LINE, 'line', 'fab fa-line', True, 'right', {"hide_desktop": "hidden-desktop", "_element_width": "auto", "text_padding_mobile": D(10, 12), "icon_indent": S(6)}, small=True)
    right = C({"flex_direction": "row", "flex_wrap": "nowrap", "flex_wrap_mobile": "nowrap", "flex_align_items": "center",
               "flex_justify_content": "flex-end", "flex_gap": GAP(40), "width": S(60, '%'), "width_tablet": S(30, '%'), "width_mobile": S(30, '%')},
              [nav, cont, mline])
    row = C({"content_width": "boxed", "boxed_width": S(BOX), "flex_direction": "row", "flex_wrap": "nowrap", "flex_wrap_mobile": "nowrap",
             "flex_justify_content": "space-between", "flex_align_items": "center", "flex_gap": GAP(16), "width": S(100, '%'),
             "padding": D(12, 24), "padding_mobile": D(12, 16)}, [brand_lockup(), right])
    e = C({"flex_align_items": "center", "background_background": "classic", "background_color": TOP,
           "border_border": "solid", "border_width": D(0, 0, 1, 0), "border_color": LINE_C}, [row], 'header'); e['isInner'] = False
    return e

# ---------------- hero ----------------
def trust(icon, text):
    return W('icon-box', {"selected_icon": {"value": icon, "library": "fa-solid"}, "view": "stacked", "shape": "square",
                          "position": "left", "position_tablet": "left", "position_mobile": "left", "text_align": "left", "text_align_mobile": "left", "title_text": text, "description_text": "", "title_size": "p",
                          "primary_color": ORS, "secondary_color": ORD, "icon_size": S(20), "icon_padding": S(10),
                          "border_radius": D(8), "icon_space": S(12), "content_vertical_alignment": "middle",
                          "title_color": TX, **typo(BODY, 14, 500, 1.4, pre='title_typography'),
                          "_element_width": "initial", "_element_custom_width": S(31, '%'), "_element_custom_width_mobile": S(100, '%')})
def hero():
    left = C({"width": S(50, '%'), "width_tablet": S(100, '%'), "flex_gap": GAP(24), "flex_align_items": "flex-start"}, [
        H('อุปกรณ์ไฟฟ้าครบ <span style="color:%s">จบในที่เดียว</span>' % OR, 'h1', TX, 56, 700, HEAD, 1.2, 44, 34),
        P('ศูนย์จำหน่ายอุปกรณ์ไฟฟ้าครบวงจร สำหรับช่างไฟฟ้า ผู้รับเหมา ร้านค้า โรงงาน และงานโครงการ', MU, 18, 17, 16,
          extra={"_element_width": "initial", "_element_custom_width": S(480), "_element_custom_width_mobile": S(100, '%')}),
        C({"flex_direction": "row", "flex_wrap": "wrap", "flex_gap": GAP(16), "flex_align_items": "center"}, [
            BTN('สอบถาม / สั่งซื้อทาง LINE', LINE, 'line', 'fab fa-line', True, extra={"_element_width": "auto"}),
            BTN('ดูสินค้า', '#products', 'ghost', extra={"_element_width": "auto"})]),
        C({"flex_direction": "row", "flex_wrap": "wrap", "flex_gap": GAP(16), "width": S(100, '%'), "padding": D(24, 0, 0, 0),
           "border_border": "solid", "border_width": D(1, 0, 0, 0), "border_color": HL}, [
            trust('fas fa-certificate', 'สินค้า 17 แบรนด์ชั้นนำ'),
            trust('fas fa-layer-group', '9 กลุ่มสินค้างานระบบไฟฟ้า'),
            trust('fas fa-file-invoice', 'ขอใบเสนอราคาทาง LINE')])])
    right = C({"width": S(46, '%'), "width_tablet": S(100, '%')}, [
        IMAGE('hero', {"image_border_radius": D(16), "image": {**IMG('hero'), "alt": "อุปกรณ์ไฟฟ้า เบรกเกอร์ ตู้คอนโทรล สายไฟ และหางปลา"}})])
    row = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_justify_content": "space-between", "flex_align_items": "center",
             "flex_gap": GAP(40), "width": S(100, '%')}, [left, right])
    return band([row], PAPER, (56, 48, 32))

# ---------------- brands ----------------
BR = ["sc", "arrow", "schneider", "abb", "kjl", "panasonic", "haco", "bcc", "thaiyazaki", "union", "link", "tlug", "3m", "teeflex", "bandex", "fastenic", "tend"]
def carousel(keys, rtl=False):
    return W('image-carousel', {"carousel": [IMG('tile-' + k) for k in keys], "thumbnail_size": "full",
                                "slides_to_show": "8", "slides_to_show_tablet": "5", "slides_to_show_mobile": "3",
                                "slides_to_scroll": "1", "navigation": "none", "autoplay": "yes", "pause_on_hover": "yes",
                                "pause_on_interaction": "yes", "autoplay_speed": 2200, "infinite": "yes", "speed": 700,
                                "direction": "rtl" if rtl else "ltr", "image_spacing": "custom", "image_spacing_custom": S(16),
                                "image_spacing_custom_mobile": S(12), "image_border_radius": D(12), "link_to": "none", "caption_type": ""})
def brands():
    return band([H('แบรนด์ชั้นนำที่เราจัดจำหน่าย', 'h2', '#FFFFFF', 28, 600, HEAD, 1.3, 26, 22, 'center'),
                 C({"flex_gap": GAP(16), "width": S(100, '%')}, [carousel(BR[:9] * 2), carousel(BR[9:] * 2, True)])],
                PAGE, (48, 48, 40), inner_extra={"flex_gap": GAP(24), "content_width": "full", "padding": D(0, 16), "padding_mobile": D(0, 12)})

# ---------------- about ----------------
def about():
    mission = ICON_LIST([(t, 'fas fa-square', None, False) for t in [
        'คัดสรรสินค้าไฟฟ้าที่มีคุณภาพและตอบโจทย์การใช้งาน', 'บริการด้วยความซื่อสัตย์ จริงใจ และเป็นมืออาชีพ',
        'พัฒนาความรู้ด้านสินค้าและเทคโนโลยีระบบไฟฟ้าอย่างต่อเนื่อง', 'สร้างความพึงพอใจและความไว้วางใจในระยะยาว']],
        '#3C3E45', OR, 16, extra={"icon_size": S(8), "text_indent": S(12), "icon_self_vertical_align": "flex-start",
                                  "icon_vertical_offset": S(9)}, gap=4)
    col = lambda ch: C({"flex_gap": GAP(8), "width": S(47, '%'), "width_mobile": S(100, '%')}, ch)
    vm = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_justify_content": "space-between", "flex_gap": GAP(48, 24),
            "width": S(960), "width_tablet": S(100, '%'), "padding": D(32, 0, 0, 0), "_margin": D(16, 0, 0, 0),
            "border_border": "solid", "border_width": D(1, 0, 0, 0), "border_color": HL}, [
        col([H('วิสัยทัศน์', 'h3', ORD, 18, 600), P('เป็นผู้จัดจำหน่ายอุปกรณ์ไฟฟ้าที่ลูกค้าไว้วางใจ ด้วยสินค้าและบริการที่มีคุณภาพ และเติบโตไปพร้อมกับลูกค้าและพันธมิตรทางธุรกิจ', '#3C3E45', 16)]),
        col([H('พันธกิจ', 'h3', ORD, 18, 600), mission])])
    top = C({"flex_gap": GAP(16), "width": S(760), "width_tablet": S(100, '%'), "flex_align_items": "center"}, [
        H('เกี่ยวกับเรา', 'h2', ORD, 32, 600, HEAD, 1.3, 28, 24, 'center'),
        H('TSN ELECTRIC – ศูนย์จำหน่ายอุปกรณ์ไฟฟ้า ครบวงจร', 'p', TX, 17, 600, HEAD, 1.5, None, 16, 'center'),
        P('บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด (TSN ELECTRIC) จำหน่ายอุปกรณ์ไฟฟ้าที่คัดสรรคุณภาพ สำหรับงานติดตั้งระบบไฟฟ้า งานก่อสร้าง งานโรงงานอุตสาหกรรม และงานโครงการ', '#3C3E45', 16, align='center'),
        P('เราให้บริการด้วยความจริงใจ ใส่ใจรายละเอียดของสินค้า และช่วยแนะนำอุปกรณ์ให้เหมาะกับลักษณะงาน เพื่อให้คุณได้สินค้าที่ตรงความต้องการ', '#3C3E45', 16, align='center')])
    return band([top, vm], PAPER, (56, 48, 48), anchor='about', inner_extra={"flex_align_items": "center", "flex_gap": GAP(16)})

# ---------------- products ----------------
def parse_cats():
    s = open('/home/claude/tsn/repo/assets/data.js').read()
    block = re.search(r'const CATS = \[(.*?)\n\];', s, re.S).group(1)
    js = block.replace('\\u00a0', ' ')
    cats = []
    for m in re.finditer(r'\{id:"(\w+)",name:"([^"]*)",en:"([^"]*)",brand:(false|null|"[^"]*")(?:,blist:"[^"]*")?,\s*spec:(\[.*?\]\])\}', js, re.S):
        cid, name, en, brand, spec = m.groups()
        cats.append(dict(id=cid, name=name, en=en, brand=None if brand in ('false', 'null') else brand.strip('"'), spec=json.loads(spec)))
    return cats
def spec_table(rows):
    tr = ''.join('<tr><td style="padding:8px 8px 8px 0;border:0;border-top:1px solid %s;background:transparent;color:%s;width:40%%;vertical-align:top;line-height:1.5">%s</td>'
                 '<td style="padding:8px 0;border:0;border-top:1px solid %s;background:transparent;color:%s;font-weight:500;vertical-align:top;line-height:1.5">%s</td></tr>'
                 % (HL, MU, k, HL, TX, v) for k, v in rows)
    return '<table style="width:100%%;border-collapse:collapse;margin:0;border:0;background:transparent">%s</table>' % tr
def card(c):
    ch = []
    if c['brand']: ch.append(H(c['brand'], 'p', '#2B2D33', 18, 700, COND, 1.2))
    ch += [IMAGE('cat-' + c['id'], {"height": S(300), "height_tablet": S(280), "height_mobile": S(220), "object-fit": "cover",
                                    "image_border_radius": D(8), "image": {**IMG('cat-' + c['id'])}}),
           C({"flex_gap": GAP(4), "width": S(100, '%')}, [
               H(c['name'], 'h3', ORD, 19, 600, HEAD, 1.35, None, 18, 'center'),
               H(c['en'], 'p', MU, 16, 600, COND, 1.3, None, None, 'center')]),
           P(spec_table(c['spec']), TX, 14, None, None, 'start', 1.5, {"_element_width": "initial", "_element_custom_width": S(100, '%'),
                                                                        "_flex_grow": 1, "_flex_size": "grow"}),
           BTN('สอบถามราคา', LINE, 'or', None, True, 'justify')]
    return C({"flex_gap": GAP(16), "padding": D(24), "padding_mobile": D(20), "width": S(31.5, '%'), "width_tablet": S(48, '%'), "width_mobile": S(100, '%'),
              "background_background": "classic", "background_color": PAPER, "border_radius": D(16),
              "border_border": "solid", "border_width": D(0, 0, 0, 4), "border_color": OR}, ch, 'article')
def products():
    cards = [card(c) for c in parse_cats()]
    grid = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_gap": GAP(24), "flex_align_items": "stretch", "flex_justify_content": "space-between", "width": S(100, '%')}, cards)
    return band([sec_head('สินค้าของเรา', '9 กลุ่มสินค้าสำหรับงานติดตั้งระบบไฟฟ้า'), grid], PAGE, anchor='products')

# ---------------- why ----------------
WHY = [('fas fa-layer-group', 'สินค้าหลากหลาย', 'รองรับงานระบบไฟฟ้าหลายประเภทในที่เดียว'),
       ('fas fa-certificate', 'ใส่ใจคุณภาพ', 'คัดสินค้าที่มีคุณภาพและเหมาะกับการใช้งาน'),
       ('fas fa-comments', 'แนะนำอย่างจริงใจ', 'ช่วยเลือกสินค้าให้ตรงลักษณะงานและงบประมาณ'),
       ('fas fa-truck', 'บริการรวดเร็ว', 'ดูแลตั้งแต่สอบถาม เสนอราคา จนถึงจัดส่ง'),
       ('fas fa-users', 'ดูแลลูกค้าทุกกลุ่ม', 'ช่างไฟฟ้า ผู้รับเหมา ร้านค้า โรงงาน และโครงการ')]
def why():
    items = []
    for ic, t, d in WHY:
        items.append(C({"padding": D(24), "padding_mobile": D(20), "background_background": "classic", "background_color": PAPER, "border_radius": D(16),
                        "width": S(18.5, '%'), "width_tablet": S(31.5, '%'), "width_mobile": S(100, '%')}, [
            W('icon-box', {"selected_icon": {"value": ic, "library": "fa-solid"}, "view": "default", "position": "top", "position_mobile": "left", "title_text": t,
                           "description_text": d, "title_size": "h3", "text_align": "left", "primary_color": OR, "icon_size": S(28),
                           "icon_space": S(12), "title_color": TX, "description_color": MU, "title_bottom_space": S(4),
                           **typo(HEAD, 17, 600, 1.35, pre='title_typography'), **typo(BODY, 14, 400, 1.6, pre='description_typography')})]))
    grid = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_gap": GAP(16), "flex_align_items": "stretch", "flex_justify_content": "space-between", "width": S(100, '%')}, items)
    return band([sec_head('ทำไมลูกค้าเลือก TSN ELECTRIC'), grid], PAGE, (0, 0, 0), anchor='why', extra={"padding": D(0, 0, 80, 0),
                "padding_tablet": D(0, 0, 64, 0), "padding_mobile": D(0, 0, 56, 0)})

# ---------------- delivery gallery ----------------
CAPS = json.load(open('/tmp/caps.json'))
def work():
    tiles = []
    for i, c in enumerate(CAPS, 1):
        k = 'w%02d' % i
        tiles.append(IMAGE(k, {"image": {**IMG(k)}, "link_to": "custom", "link": L(M[k + '-l']['url']), "open_lightbox": "yes",
                               "caption_source": "custom", "caption": c, "caption_align": "left", "text_color": SUBL,
                               **typo(BODY, 14, 400, 1.4, None, 12, pre='caption_typography'), "caption_typography_font_style": "normal", "caption_space": S(8),
                               "image_border_radius": D(16),
                               "_element_width": "initial", "_element_custom_width": S(23.5, '%'), "_element_custom_width_tablet": S(31.5, '%'),
                               "_element_custom_width_mobile": S(48, '%')}))
    grid = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_gap": GAP(16, 24), "flex_gap_mobile": GAP(12, 16), "flex_justify_content": "space-between", "width": S(100, '%')}, tiles)
    return band([sec_head('ภาพการจัดส่งสินค้า', 'ส่งสินค้าถึงหน้างาน ทั้งกรุงเทพฯ และต่างจังหวัด'), grid], PAGE, (0, 0, 0), anchor='work',
                extra={"padding": D(0, 0, 80, 0), "padding_tablet": D(0, 0, 64, 0), "padding_mobile": D(0, 0, 56, 0)})

# ---------------- consult band ----------------
def consult():
    left = C({"flex_gap": GAP(8), "width": S(65, '%'), "width_tablet": S(100, '%')}, [
        H('เรื่องอุปกรณ์ไฟฟ้า <span style="color:%s">ให้เราดูแล</span>' % OR, 'h2', '#FFFFFF', 34, 600, HEAD, 1.3, 30, 24),
        P('งานติดตั้งเล็ก งานผู้รับเหมา งานโรงงาน หรือโครงการใหญ่ ส่งรายการสินค้ามาทาง LINE เราพร้อมแนะนำและเสนอราคาให้', MUD, 16,
          extra={"_element_width": "initial", "_element_custom_width": S(560), "_element_custom_width_mobile": S(100, '%')})])
    row = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_justify_content": "space-between", "flex_align_items": "center",
             "flex_gap": GAP(24), "width": S(100, '%')}, [left, BTN('LINE @tsnelectric', LINE, 'line', 'fab fa-line', True, extra={"_element_width": "auto"})])
    return band([row], INK, (56, 48, 48))

# ---------------- FAQ ----------------
FAQ = [("ขอใบเสนอราคาได้อย่างไร?", "ส่งรายการสินค้า ขนาด และจำนวนมาทาง LINE @tsnelectric หรืออีเมล three.s.n.electric@gmail.com ทีมงานจะจัดราคาส่งกลับให้"),
       ("มีสินค้าแบรนด์อะไรบ้าง?", "เรามีสินค้าจากแบรนด์ชั้นนำ เช่น Schneider Electric, ABB, KJL, SC, Arrow Syndicate, Panasonic, HACO, BCC, Thai Yazaki และ LINK สอบถามรุ่นที่ต้องการได้ทาง LINE"),
       ("รับงานโครงการหรือสั่งจำนวนมากไหม?", "รับ เราดูแลทั้งช่างไฟฟ้า ผู้รับเหมา ร้านค้า โรงงาน และลูกค้าโครงการ ส่งรายการวัสดุมาให้ทีมงานเสนอราคาได้เลย"),
       ("รางเดินสายไฟสั่งขนาดพิเศษได้ไหม?", "สอบถามขนาด วัสดุ และผิวที่ต้องการได้ทาง LINE ทีมงานจะเช็กให้")]
def faq():
    items = []
    for q, a in FAQ:
        t = W('toggle', {"tabs": [{"_id": nid(), "tab_title": TH(q), "tab_content": '<p>%s</p>' % TH(a)}],
                         "selected_icon": {"value": "fas fa-plus", "library": "fa-solid"},
                         "selected_active_icon": {"value": "fas fa-times", "library": "fa-solid"},
                         "title_html_tag": "h3", "icon_align": "right", "border_width": S(0), "space_between": S(0),
                         "title_background": PAPER, "title_color": TX, "tab_active_color": TX, "icon_color": OR, "icon_active_color": OR,
                         "icon_space": S(16), "title_padding": D(28, 32), "title_padding_mobile": D(20, 20),
                         "content_background_color": PAPER, "content_color": MU,
                         "content_padding": D(0, 32, 28, 32), "content_padding_mobile": D(0, 20, 20, 20),
                         **typo(HEAD, 18, 600, 1.45, None, 16, pre='title_typography'),
                         **typo(BODY, 17, 400, 1.75, None, 15, pre='content_typography')})
        items.append(C({"width": S(100, '%'), "background_background": "classic", "background_color": PAPER,
                        "border_radius": D(16), "overflow": "hidden"}, [t]))
    box = C({"width": S(840), "width_tablet": S(100, '%'), "flex_gap": GAP(16)}, items)
    return band([sec_head('คำถามที่พบบ่อย'), box], PAGE, anchor='faq', inner_extra={"flex_align_items": "center"})

# ---------------- footer ----------------
def footer():
    c1 = C({"flex_gap": GAP(12), "width": S(40, '%'), "width_mobile": S(100, '%')}, [
        IMAGE('logo', {"width": S(64), "align": "left", "_element_width": "auto", "image": {**IMG('logo'), "alt": "โลโก้ บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด"}}),
        H('บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด', 'p', '#FFFFFF', 16, 600, HEAD, 1.4),
        P('TSN ELECTRIC – เรื่องอุปกรณ์ไฟฟ้า ให้เราดูแล', MUD, 14)])
    c2 = C({"flex_gap": GAP(16), "width": S(32, '%'), "width_tablet": S(28, '%'), "width_mobile": S(100, '%')}, [
        H('ติดต่อเรา', 'h2', '#FFFFFF', 17, 600, HEAD, 1.4),
        ICON_LIST([('081-817-9489', 'fas fa-phone', 'tel:0818179489', False),
                   ('three.s.n.electric@gmail.com', 'fas fa-envelope', 'mailto:three.s.n.electric@gmail.com', False),
                   (ADDR, 'fas fa-map-marker-alt', MAPS, True)], '#D6D7DC', OR, 15, gap=12,
                  extra={"icon_self_vertical_align": "flex-start", "icon_vertical_offset": S(3), "text_indent": S(12)})])
    c3 = C({"flex_gap": GAP(16), "width": S(20, '%'), "width_tablet": S(22, '%'), "width_mobile": S(100, '%')}, [
        H('ติดตามเรา', 'h2', '#FFFFFF', 17, 600, HEAD, 1.4),
        ICON_LIST([('ธรี.เอส.เอ็น.อิเล็คทริค', 'fab fa-facebook', None, False), ('@tsnelectric', 'fab fa-line', LINE, True)],
                  '#D6D7DC', OR, 15, gap=12, extra={"text_indent": S(12)})])
    row = C({"flex_direction": "row", "flex_wrap": "wrap", "flex_justify_content": "space-between", "flex_gap": GAP(32), "width": S(100, '%')}, [c1, c2, c3])
    copy = C({"flex_gap": GAP(4), "width": S(100, '%'), "padding": D(24, 0, 0, 0), "border_border": "solid", "border_width": D(1, 0, 0, 0), "border_color": LINE_C}, [
        P('© บริษัท ธรี.เอส.เอ็น. อิเล็คทริค จำกัด', '#80838C', 13),
        P('ภาพประกอบจาก Wikimedia Commons: งานติดตั้งท่อร้อยสายไฟเหล็ก โดย MTA Capital Construction (CC BY 2.0) · มอเตอร์ไฟฟ้า โดย VEM motors GmbH (CC BY-SA 4.0)', '#80838C', 12)])
    return band([row, copy], TOP, (56, 48, 40), 'footer', 'contact', extra={"border_border": "solid", "border_width": D(1, 0, 0, 0), "border_color": LINE_C})

content = [header(), hero(), brands(), about(), products(), why(), work(), consult(), faq(), footer()]
for e in content: e['isInner'] = False
tpl = {"version": "0.4", "title": "TSN Home (built)", "type": "page", "content": content, "page_settings": {"hide_title": "yes"}}
json.dump(tpl, open('/home/claude/tsn/wp/tsn-home.json', 'w'), ensure_ascii=False)
print('cats', len(parse_cats()), 'bytes', len(json.dumps(tpl, ensure_ascii=False)))
