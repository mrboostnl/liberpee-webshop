"""Bouwt de Liberpee-mails: Shopify-meldingen (Liquid) + een voorbeeldpagina met voorbeelddata.
Draai:  python3 emails/build_emails.py   (schrijft de .liquid-bestanden en emails/index.html)"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
INK, BG, PAPER, PINK, SOFT = '#591933', '#FDF8E8', '#FFFFFF', '#EC7DBA', '#F5AECF'
F = "font-family:'Inter Tight',Helvetica,Arial,sans-serif"

def shell(pre, body, V, hero, tiles, banner=True):
    im = V['img']
    t1, t2 = tiles
    return f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Liberpee</title></head>
<body style="margin:0;padding:0;background:{BG}">
<div style="display:none;max-height:0;overflow:hidden">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BG}"><tr><td align="center" style="padding:30px 10px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px">
<tr><td style="padding:4px 6px 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td align="left" valign="middle"><a href="https://liberpee.com"><img src="{V['logo']}" width="140" alt="Liberpee" style="display:block;border:0;width:140px;height:auto"></a></td>
<td align="right" valign="middle" style="white-space:nowrap"><a href="https://www.instagram.com/liberpee_nl/" style="display:inline-block;margin-left:14px"><img src="{im('icon-instagram.png')}" width="24" height="24" alt="Instagram" style="display:block;border:0"></a><a href="https://www.facebook.com/liberpeenl" style="display:inline-block;margin-left:14px"><img src="{im('icon-facebook.png')}" width="24" height="24" alt="Facebook" style="display:block;border:0"></a></td>
</tr></table></td></tr>
<tr><td style="background:{PAPER};border-radius:22px;overflow:hidden">
<img src="{im(hero)}" width="560" alt="" style="display:block;width:100%;height:auto;border:0;border-radius:22px 22px 0 0">
<div style="padding:34px 34px 38px;{F};color:{INK}">{body}</div></td></tr>
{REVIEW_BANNER(im) if banner else ''}<tr><td style="padding:34px 0 0;{F};color:{INK}">
<p style="margin:0 0 14px;font-size:20px;font-weight:700;letter-spacing:-.02em;text-align:center">Waar neem jij hem mee naartoe?</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="50%" style="padding-right:6px"><img src="{im(t1)}" width="274" alt="" style="display:block;width:100%;height:auto;border:0;border-radius:18px"></td>
<td width="50%" style="padding-left:6px"><img src="{im(t2)}" width="274" alt="" style="display:block;width:100%;height:auto;border:0;border-radius:18px"></td>
</tr></table>
<p style="margin:14px 0 0;font-size:15px;text-align:center">Deel je moment met <a href="https://www.instagram.com/liberpee_nl/" style="color:{INK};font-weight:700">#sharemyfreedom</a></p></td></tr>
<tr><td align="center" style="padding:30px 10px 8px;{F};font-size:13px;line-height:1.6;color:{INK};opacity:.7">
Vragen? Antwoord gewoon op deze mail of bel 0413 256 968.<br>Liberpee, Linie 1, 5405 AR Uden<br>
<a href="https://liberpee.com" style="color:{INK}">liberpee.com</a></td></tr>
</table></td></tr></table></body></html>'''

def REVIEW_BANNER(im):
    return (f'<tr><td style="padding:16px 0 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{SOFT};border-radius:22px"><tr>'
            f'<td valign="middle" style="padding:26px 0 26px 24px;{F};color:{INK}">'
            f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 14px"><tr><td valign="middle" style="padding-right:10px"><img src="{im("trustpilot-logo.png")}" width="70" height="17" alt="Trustpilot" style="display:block;border:0"></td><td valign="middle"><img src="{im("trustpilot-sterren.png")}" width="88" height="16" alt="5 sterren" style="display:block;border:0"></td></tr></table>'
            f'<p style="margin:0 0 6px;font-size:21px;line-height:1.15;font-weight:700;letter-spacing:-.02em">Al 7.158 vrouwen gingen je voor.</p>'
            f'<p style="margin:0 0 16px;font-size:15px;line-height:1.5">Blij met je Liberpee? Vertel het andere vrouwen. Jouw review helpt iemand die nog twijfelt over de streep.</p>'
            f'<table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="background:{INK};border-radius:13px 11px 14px 10px">'
            f'<a href="https://nl.trustpilot.com/evaluate/liberpee.com" style="display:inline-block;padding:12px 18px;{F};font-size:15px;font-weight:700;color:#fff;text-decoration:none;white-space:nowrap">Laat een review achter</a></td></tr></table></td>'
            f'<td width="104" valign="top" align="right" style="padding:22px 18px 0 0"><img src="{im("liberpee-beeldmerk.png")}" width="38" height="27" alt="" style="display:block;border:0;margin:0 0 14px auto"><img src="{im("liberpee-roze.png")}" width="92" alt="" style="display:block;border:0;width:92px;height:auto;margin-left:auto"></td>'
            '</tr></table></td></tr>')

def h1(t): return f'<h1 style="margin:0 0 14px;font-size:30px;line-height:1.05;letter-spacing:-.03em;font-weight:700">{t}</h1>'
def p(t, extra=''): return f'<p style="margin:0 0 18px;font-size:16px;line-height:1.55;{extra}">{t}</p>'
def btn(t, href): return (f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 26px"><tr><td style="background:{INK};border-radius:14px 12px 15px 11px">'
                          f'<a href="{href}" style="display:inline-block;padding:15px 26px;{F};font-size:16px;font-weight:700;color:#fff;text-decoration:none">{t}</a></td></tr></table>')
def box(inner): return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BG};border-radius:16px;margin:6px 0 24px"><tr><td style="padding:18px 20px">{inner}</td></tr></table>'
TIP = box(f'<p style="margin:0 0 6px;font-size:15px;font-weight:700">Tip voor de eerste keer</p><p style="margin:0;font-size:15px;line-height:1.5">Oefen een keer onder de douche. Houd Liberpee tegen je aan, het randje sluit vanzelf aan. Na één keer weet je precies hoe het voelt.</p>')

# ---------- templates met {{placeholders}} die per modus worden ingevuld ----------
def bevestiging(V):
    rows = V['rows']
    return shell('Je bestelling is bevestigd. We pakken hem met liefde in.',
        h1(f"Dankjewel, {V['name']}.")
        + p(f"Je bestelling <b>{V['order']}</b> is binnen. We pakken hem met liefde in en je hoort van ons zodra hij onderweg is. We verzenden met DPD, meestal ben je binnen twee tot vijf werkdagen vrij.")
        + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #EFE6E9;margin:6px 0 18px">{rows}</table>'
        + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:15px;margin:0 0 24px">'
          f'<tr><td style="padding:4px 0">Subtotaal</td><td align="right">{V["sub"]}</td></tr>'
          f'<tr><td style="padding:4px 0">Verzending</td><td align="right">{V["ship"]}</td></tr>'
          f'<tr><td style="padding:10px 0 0;font-weight:700;font-size:18px">Totaal</td><td align="right" style="padding:10px 0 0;font-weight:700;font-size:18px">{V["total"]}</td></tr></table>'
        + TIP + btn('Bekijk je bestelling', V['url']), V, 'mail-hero-bedankt.jpg', ('mail-tegel-1.jpg', 'mail-tegel-2.jpg'))

def verzonden(V):
    return shell('Je Liberpee is onderweg!',
        h1('Hij komt eraan.')
        + p(f"Goed nieuws, {V['name']}: je bestelling <b>{V['order']}</b> is onderweg met DPD. Meestal is hij binnen twee tot vijf werkdagen bij je. Je kunt hem hieronder volgen.")
        + btn('Volg je pakket', V['track'])
        + TIP + p('Hoe je hem schoonmaakt? Even uitschudden, terug in het zakje en thuis afspoelen met water. Het zakje mag in de was.', 'font-size:15px;opacity:.85'), V, 'mail-hero-onderweg.jpg', ('mail-tegel-3.jpg', 'mail-tegel-1.jpg'))

def review(V):
    return shell('Hoe bevalt je Liberpee? Laat het andere vrouwen weten.',
        h1('Hoe was je eerste keer?')
        + p(f"Hoi {V['name']}, je Liberpee is nu een paar dagen bij je. We zijn heel benieuwd hoe hij bevalt. Met jouw review helpen we andere vrouwen die nog twijfelen.")
        + btn('Schrijf je review op Trustpilot', 'https://nl.trustpilot.com/evaluate/liberpee.com')
        + box('<p style="margin:0 0 6px;font-size:15px;font-weight:700">Lukt het nog niet helemaal?</p><p style="margin:0;font-size:15px;line-height:1.5">Antwoord gewoon op deze mail. We helpen je persoonlijk, met tips die echt werken.</p>')
        + p('Ken je iemand die hem ook goed kan gebruiken? Een Liberpee is een cadeau dat echt wordt gebruikt.', 'font-size:15px;opacity:.85')
        + btn('Geef er een cadeau', 'https://liberpee.com/#shop'), V, 'mail-hero-review.jpg', ('mail-tegel-4.jpg', 'mail-tegel-2.jpg'), banner=False)

# ---------- Liquid (Shopify > Instellingen > Meldingen) ----------
LIQ_ROW = ('{% for line in subtotal_line_items %}<tr><td width="64" style="padding:14px 0;border-bottom:1px solid #EFE6E9">'
           '<img src="{{ line | img_url: \'128x128\' }}" width="56" height="56" alt="" style="display:block;object-fit:cover;border-radius:12px;background:' + SOFT + '"></td>'
           '<td style="padding:14px 12px;border-bottom:1px solid #EFE6E9;font-size:15px"><b>{{ line.product.title }}</b><br><span style="opacity:.7">{{ line.variant.title }} × {{ line.quantity }}</span></td>'
           '<td align="right" style="padding:14px 0;border-bottom:1px solid #EFE6E9;font-size:15px">{{ line.final_line_price | money }}</td></tr>{% endfor %}')
LIQ = dict(name='{{ customer.first_name | default: "" }}', order='{{ order_name }}', rows=LIQ_ROW, sub='{{ subtotal_price | money }}',
           ship='{% if shipping_price == 0 %}Gratis{% else %}{{ shipping_price | money }}{% endif %}', total='{{ total_price | money_with_currency }}',
           url='{{ order_status_url }}', track='{{ fulfillment.tracking_url }}', logo="{{ 'liberpee-logo-bordeaux.png' | file_url }}",
           img=lambda n: "{{ '%s' | file_url }}" % n)
LIQ_REVIEW = dict(LIQ, name='{{ person.first_name|default:"" }}')

# ---------- voorbeelddata ----------
def demo_row(img, t, v, pr):
    return (f'<tr><td width="64" style="padding:14px 0;border-bottom:1px solid #EFE6E9"><img src="{img}" width="56" height="56" alt="" style="display:block;object-fit:cover;border-radius:12px;background:{SOFT}"></td>'
            f'<td style="padding:14px 12px;border-bottom:1px solid #EFE6E9;font-size:15px"><b>{t}</b><br><span style="opacity:.7">{v}</span></td>'
            f'<td align="right" style="padding:14px 0;border-bottom:1px solid #EFE6E9;font-size:15px">{pr}</td></tr>')
DEMO = dict(name='Sanne', order='#10482', rows=demo_row('../assets/img/roze_h.webp', 'De Duo', 'Roze · 2 stuks + zakje cadeau', '€39,90') + demo_row('../assets/img/pouch.webp', 'Opbergzakje', 'Bordeaux × 1', '€3,95'),
            sub='€43,85', ship='Gratis', total='€43,85 EUR', url='#', track='#', logo='liberpee-logo-bordeaux.png', img=lambda n: 'img/' + n)

open(f'{D}/bestelbevestiging.liquid', 'w').write(bevestiging(LIQ))
open(f'{D}/verzonden.liquid', 'w').write(verzonden(LIQ))
open(f'{D}/review-verzoek.html', 'w').write(review(LIQ_REVIEW))

frames = [('Bestelbevestiging', 'Direct na de bestelling', bevestiging(DEMO)), ('Verzonden', 'Zodra DPD het pakket heeft', verzonden(DEMO)), ('Reviewverzoek', '10 dagen na bezorging (flow)', review(DEMO))]
def srcdoc(h): return h.replace('&', '&amp;').replace('"', '&quot;')
cards = ''.join(f'<figure><figcaption><b>{t}</b><span>{w}</span></figcaption><iframe title="{t}" srcdoc="{srcdoc(h)}"></iframe></figure>' for t, w, h in frames)
open(f'{D}/index.html', 'w').write(f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Liberpee mails</title><base href="./">
<style>body{{margin:0;background:#F8F1DC;color:{INK};{F}}}h1{{font-size:clamp(28px,4vw,44px);letter-spacing:-.03em;margin:0 0 6px}}header{{padding:40px 5vw 10px}}header p{{margin:0;opacity:.7}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:24px;padding:24px 5vw 60px}}figure{{margin:0}}figcaption{{display:flex;justify-content:space-between;gap:12px;margin-bottom:10px;font-size:15px}}figcaption span{{opacity:.65}}
iframe{{width:100%;height:1700px;border:0;border-radius:22px;background:{BG}}}</style></head><body>
<header><h1>Liberpee mails</h1><p>Voorbeeld met testdata. De echte versies staan als Shopify-melding (.liquid) en flow-mail in deze map.</p></header><main>{cards}</main><script>document.querySelectorAll('iframe').forEach(f=>f.addEventListener('load',()=>{{const fit=()=>f.style.height=f.contentDocument.documentElement.scrollHeight+'px';fit();setTimeout(fit,400)}}))</script></body></html>''')
print('mails gebouwd')
