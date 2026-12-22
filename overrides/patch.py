import re, os, glob
NL = chr(10)
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public'))
for f in glob.glob('**/*.html', recursive=True):
    s=open(f).read(); o=s
    if 'data-whatsapp-number' in s:
        s=re.sub(r'data-whatsapp-number="[^"]*"','data-whatsapp-number="8618028753746"',s)
    else:
        s=re.sub(r'<body','<body data-whatsapp-number="8618028753746"',s,count=1)
    if s!=o: open(f,'w').write(s)
css='assets/site.css'
if os.path.exists(css):
    s=open(css).read()
    if 'fls-menu-fix' not in s:
        s+='\n/* fls-menu-fix: backdrop-filter creates containing block for fixed nav */\n@media(max-width:1080px){.site-header{backdrop-filter:none;-webkit-backdrop-filter:none}}\n'
        open(css,'w').write(s)
s=open('index.html').read()
if 'hreflang' not in s:
    ins='<link rel="alternate" hreflang="en" href="https://go.freshlocksealer.com/" />\n<link rel="alternate" hreflang="ru" href="https://go.freshlocksealer.com/ru" />\n<link rel="alternate" hreflang="x-default" href="https://go.freshlocksealer.com/" />\n'
    s=s.replace('</head>', ins+'</head>',1)
    open('index.html','w').write(s)
print('PATCH-OK whatsapp+nav+hreflang')
# d) 缓存击穿：改过的资源加版本号（7天边缘缓存会挡同URL新文件）
V='?v=20261220b'
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read(); o=s2
    s2=s2.replace('assets/site.css','assets/site.css'+V)
    s2=s2.replace('images/pvs02-real-front.webp','images/pvs02-real-front.webp'+V)
    s2=s2.replace('images/pvs02-cutout.webp','images/pvs02-cutout.webp'+V)
    if s2!=o: open(f,'w').write(s2)
print('CACHE-BUST-OK')


# e) old phones without oklch: force solid menu bg
for c in ['assets/site.css']:
    if os.path.exists(c):
        t=open(c).read()
# old phones without oklch: force solid menu bg
for c in ['assets/site.css']:
    if os.path.exists(c):
        t=open(c).read()
        if 'fls-menu-fix2' not in t:
            t += NL + '/* fls-menu-fix2: solid menu bg (no oklch) */' + NL + '@media(max-width:1080px){.nav-links{background:#ffffff;z-index:300}}' + NL
            open(c,'w').write(t)
# official WhatsApp glyph for data-whatsapp icons
WA='<path fill="#25D366" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>'
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read(); o=s2
    s2=re.sub(r'(<a[^>]*data-whatsapp[^>]*>.*?<svg[^>]*>).*?(</svg>)', lambda m: m.group(1)+WA+m.group(2), s2, flags=re.S)
    if s2!=o: open(f,'w').write(s2)
print('FIX2+WA-OK')

# BLOG-FAQ-BEGIN

import os, re, json

NL = chr(10)
FAQS = {
 'blog/handheld-vacuum-sealer-wholesale-buying-guide/index.html': [
  ("What MOQ should I expect when buying handheld vacuum sealers wholesale?","Most wholesale buyers start at 500 sets for the PVS02 pump with matching valve bags. Samples ship in about 7 days, and a 500-set trial order lets you test sell-through before committing to a full container."),
  ("How is a handheld valve-bag sealer different from a heat-bar sealer?","A valve-bag system uses a reusable one-way valve and a cordless pump: no heat wire, no dedicated bags, and no cooldown between seals. For retail and gift channels this usually means fewer returns and lower consumable cost for the end user."),
  ("Which certifications should a wholesale handheld vacuum sealer have?","For EU and US markets look for CE, RoHS and FCC on the unit, plus food-contact compliance (FDA or LFGB) on the bags. SealQ provides the documents with each quotation on request."),
 ],
 'blog/embossed-vacuum-sealer-bags-complete-guide/index.html': [
  ("Are valve vacuum bags reusable for end customers?","Yes. The heavy-duty zipper and one-way valve are designed for repeated use: the customer opens the zipper, reuses the bag, and re-vacuums with the pump. This reusability is a key selling point over disposable embossed rolls."),
  ("What thickness and material work best for wholesale valve bags?","Most B2B buyers spec 80-120 micron PA/PE laminate: thick enough to resist punctures from bones and freezer edges, thin enough to stay flexible at low temperatures. SealQ supplies three sizes with custom printing from 1,000 pieces."),
  ("Do valve bags fit any handheld vacuum pump?","Bags with a standard one-way valve port are compatible with common cordless pumps including the PVS02. Matching pump and bag from one supplier avoids fit complaints and simplifies warranty handling."),
 ],
 'blog/oem-vacuum-sealer-private-label-guide/index.html': [
  ("What is the typical MOQ for a private label vacuum sealer?","Branding programs usually start at 500-1,000 units depending on the level of customization: logo print is the cheapest entry, while custom colors and retail packaging sit at the higher end."),
  ("How long does OEM branding and packaging take?","Plan for 15-30 days for production after artwork approval. Sample lead time is around 7 days, so a branded sample can reach you within about two weeks."),
  ("Can I customize the pump color, logo and retail box?","Yes. SealQ runs OEM/ODM programs covering body color, logo placement, manual languages and retail packaging design, which keeps sourcing, assembly and QC under one factory roof."),
 ],
 'blog/vacuum-sealer-certifications-explained/index.html': [
  ("Which certificates are mandatory to sell vacuum sealers in the EU?","CE and RoHS are the baseline for the electronics; WEEE registration is required in several member states. If the bags touch food, EU food-contact regulation (EU) No 10/2011 applies to the bag material."),
  ("Do vacuum sealer bags need food-contact certification?","For any food-storage use, yes: FDA compliance for the US market or LFGB for Germany are the documents distributors most often request. Ask your supplier for test reports tied to the actual bag batch."),
  ("What is the difference between CE and FCC certification?","CE covers safety, health and environmental requirements for the European Economic Area, while FCC governs electromagnetic interference for the United States. A product aimed at both markets needs both, plus RoHS for hazardous substances."),
 ],
 'blog/russia-cis-vacuum-sealer-wholesale/index.html': [
  ("Do you ship vacuum sealers to Russia and CIS countries?","Yes. SealQ arranges rail and express delivery to Russia, Kazakhstan, Belarus and Uzbekistan, with DDP options where available and full export documentation in English and Russian."),
  ("What documents are needed for customs clearance in Russia?","A standard set includes commercial invoice, packing list, and certificate of origin. Depending on the product category, an EAC declaration may apply; SealQ confirms the exact list per shipment before dispatch."),
  ("Is the PVS02 a good fit for the Russian retail market?","Compact cordless sealers sell well in Russian DIY, kitchenware and marketplace channels because apartments are small and bulk-buy food storage is common. Russian-language manuals and packaging are available for OEM orders."),
 ],
}
B = 'https://go.freshlocksealer.com'
for f, qa in FAQS.items():
    if not os.path.exists(f): print('MISS', f); continue
    s = open(f).read()
    if 'FAQPage' in s: print('SKIP', f); continue
    sec = ['<section class="post-faq"><h2>Frequently Asked Questions</h2>']
    for q, a in qa:
        sec.append('<details><summary>'+q+'</summary><p>'+a+'</p></details>')
    sec.append('</section>')
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]}
    block = NL.join(sec) + NL + '<script type="application/ld+json">' + json.dumps(ld) + '</script>' + NL
    s2 = re.sub(r'<footer', block + '<footer', s, count=1)
    if s2 == s: s2 = s.replace('</main>', block + '</main>', 1)
    open(f,'w').write(s2)
    # sitemap lastmod
    slug = f.replace('blog/','').replace('.html','')
    sm = open('sitemap.xml').read()
    sm = re.sub(r'(<loc>'+B+'/blog/'+re.escape(slug)+r'</loc>\s*<lastmod>)[^<]+', r'\g<1>2026-12-20', sm)
    open('sitemap.xml','w').write(sm)
    print('FAQ-OK', f)
print('BLOG-FAQ-DONE')

# PROMO-BEGIN

# g) 推广融合：首页场景 + 批发页对比/买家群 + 新博文
CARD_STYLE = 'background:#fff;border:1px solid #e7e9f3;border-radius:12px;padding:18px 20px;'
def card(t, d):
    return '<div style="'+CARD_STYLE+'"><h3 style="font-size:15px;margin:0 0 6px;">'+t+'</h3><p style="font-size:13.5px;color:#555;margin:0;line-height:1.55;">'+d+'</p></div>'
USE_CASES = [
 ('Outdoor & camping','Compress clothing, keep matches and gear dry, pack lighter for the trail.'),
 ('Travel & packing','Leak-proof toiletries, space-saving compression, document protection.'),
 ('Liquids &amp; soups','Valve bags take liquids heat-bar sealers can&rsquo;t. Marinate, freeze, pour.'),
 ('Coffee, tea &amp; aromatics','Block oxygen to protect aroma and shelf life for beans and tea.'),
 ('Pet food &amp; treats','Keep kibble fresh after opening; pre-portion daily feeds.'),
 ('Cosmetics &amp; pharmacy','Shield creams, masks and supplements from moisture and oxidation.'),
]
use_html = '<section style="padding:64px 0;background:#f5f6fa;"><div class="shell"><p style="letter-spacing:.18em;font-size:12px;font-weight:700;color:#3b4bd8;margin:0 0 8px;">BEYOND FOOD PRESERVATION</p><h2 style="font-size:30px;margin:0 0 8px;">One pump, many shelves</h2><p style="color:#555;max-width:640px;margin:0 0 28px;line-height:1.6;">The PVS02 sells far past the kitchen. Six proven non-food niches give distributors extra shelf space, gifting volume and OEM stories from a single SKU.</p><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;">'+''.join(card(t,d) for t,d in USE_CASES)+'</div></div></section>'
s = open('index.html').read()
if 'One pump, many shelves' not in s:
    s = re.sub(r'<footer', use_html + NL + '<footer', s, count=1)
    open('index.html','w').write(s); print('USECASES-OK')
CMP = [('Consumables','Reusable valve bags','Roll refills, cost per seal'),('Retail demo','Cordless, one tap','Countertop unit, warm-up'),('Footprint','195 mm handheld','Desktop appliance'),('Liquids','Yes, valve bags','Difficult, single-use bags')]
rows = ''.join('<tr><td style="padding:8px 12px;color:#555;border-bottom:1px solid #eee;">'+a+'</td><td style="padding:8px 12px;font-weight:600;border-bottom:1px solid #eee;">'+b+'</td><td style="padding:8px 12px;color:#999;border-bottom:1px solid #eee;">'+c+'</td></tr>' for a,b,c in CMP)
table = '<table style="border-collapse:collapse;width:100%;font-size:13.5px;"><tr style="text-align:left;color:#999;font-size:12px;"><th style="padding:8px 12px;"></th><th style="padding:8px 12px;">PVS02 valve system</th><th style="padding:8px 12px;">Desktop heat-bar sealer</th></tr>'+rows+'</table>'
SEGS = ['Kitchenware &amp; homeware chains','Outdoor &amp; camping brands','Pet supplies retailers','Coffee &amp; tea co-branding','Marketplace sellers: Amazon, Ozon, Wildberries','Promotional &amp; gift buyers']
chips = ''.join('<span style="display:inline-block;background:#eef0fb;color:#2b3aa8;border-radius:999px;padding:6px 14px;font-size:13px;margin:0 6px 8px 0;">'+x+'</span>' for x in SEGS)
ws_html = '<section style="padding:64px 0;"><div class="shell"><h2 style="font-size:28px;margin:0 0 24px;">Why the PVS02 wins shelf space</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:32px;"><div><h3 style="font-size:16px;margin:0 0 12px;">Against desktop heat-bar sealers</h3>'+table+'</div><div><h3 style="font-size:16px;margin:0 0 12px;">Who resells PVS02</h3><p style="font-size:13.5px;color:#555;line-height:1.6;margin:0 0 12px;">One SKU, many channels — each niche gets its own box and manual through the OEM program.</p>'+chips+'</div></div></div></section>'
s = open('wholesale.html').read()
if 'wins shelf space' not in s:
    s = re.sub(r'<footer', ws_html + NL + '<footer', s, count=1)
    open('wholesale.html','w').write(s); print('WHOLESALE-OK')
import os, shutil
np_src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'overrides', 'newpost', 'index.html')
if os.path.exists(np_src):
    dst = 'blog/vacuum-sealer-uses-beyond-food'
    os.makedirs(dst, exist_ok=True)
    shutil.copy(np_src, dst + '/index.html')
    print('NEWPOST-OK')
    s = open('blog/index.html').read()
    if 'uses-beyond-food' not in s:
        CARD = '<a class="article-link" href="/blog/vacuum-sealer-uses-beyond-food"><time datetime="2026-12-20">DEC 20, 2026</time><div><h3>Vacuum sealer uses beyond food</h3><p>Camping, travel, coffee, pet food, cosmetics — six niches that open new shelf space.</p></div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>'
        s = re.sub(r'<a class="article-link"', CARD + '<a class="article-link"', s, count=1)
        open('blog/index.html','w').write(s); print('BLOGINDEX-OK')
    sm = open('sitemap.xml').read()
    if 'uses-beyond-food' not in sm:
        sm = sm.replace('</urlset>', '<url><loc>https://go.freshlocksealer.com/blog/vacuum-sealer-uses-beyond-food</loc><lastmod>2026-12-20</lastmod></url></urlset>')
        open('sitemap.xml','w').write(sm); print('SITEMAP-OK')

# NEW-ASSETS-BEGIN

# h) 12-20 new assets wiring: v bump, dims fix, gallery + size chart
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read()
    if '20261220b' in s2:
        open(f,'w').write(s2.replace('?v=20261220b','?v=20261220c'))
def fixdims(s, fname, w, h):
    pat = r'(<img[^>]*'+re.escape(fname)+r'[^>]*?)\s+width="\d+"\s+height="\d+"'
    return re.sub(pat, r'\1 width="%d" height="%d"' % (w,h), s)
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read(); o=s2
    s2=fixdims(s2,'pvs02-cutout.webp',511,2003)
    s2=fixdims(s2,'pvs02-real-front.webp',1400,1400)
    if s2!=o: open(f,'w').write(s2)
gal = ('<section style="padding:56px 0;"><div class="shell"><h2 style="font-size:26px;margin:0 0 20px;">The system in real life</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;">'
 '<figure style="margin:0;"><img src="/images/pvs02-kitchen.webp?v=20261220c" alt="PVS02 on a kitchen counter" loading="lazy" decoding="async" style="width:100%;border-radius:12px;"><figcaption style="font-size:13px;color:#777;margin-top:8px;">On the counter — compact enough for any kitchen display</figcaption></figure>'
 '<figure style="margin:0;"><img src="/images/pvs02-studio.webp?v=20261220c" alt="PVS02 studio product shot with reflection" loading="lazy" decoding="async" style="width:100%;border-radius:12px;"><figcaption style="font-size:13px;color:#777;margin-top:8px;">Diamond-cut body with chrome cap — retail-ready finish</figcaption></figure>'
 '<figure style="margin:0;"><img src="/images/mason-jar-system.webp?v=20261220c" alt="Vacuum pump with mason jar lids on jars of strawberries" loading="lazy" decoding="async" style="width:100%;border-radius:12px;"><figcaption style="font-size:13px;color:#777;margin-top:8px;">Works with matching mason-jar lids for pantry storage</figcaption></figure>'
 '</div></div></section>')
f='products/pvs02-handheld-vacuum-sealer/index.html'
if os.path.exists(f):
    s=open(f).read()
    if 'pvs02-kitchen' not in s:
        s=re.sub(r'<footer', gal+NL+'<footer', s, count=1); open(f,'w').write(s); print('GALLERY-OK')
size = ('<section style="padding:56px 0;background:#f5f6fa;"><div class="shell"><h2 style="font-size:26px;margin:0 0 8px;">Bag sizes, measured</h2><p style="color:#555;margin:0 0 20px;font-size:14px;">Outer and usable dimensions for the three standard sizes. Custom sizes and printing from 1,000 pieces.</p><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;">'
 '<img src="/images/bag-size-s.webp?v=20261220c" alt="Small valve bag dimensions: outer 21.0 x 21.5 cm, usable 19.8 x 17.8 cm" loading="lazy" decoding="async" style="width:100%;border-radius:12px;background:#fff;">'
 '<img src="/images/bag-size-m.webp?v=20261220c" alt="Medium valve bag dimensions: outer 27.5 x 25.5 cm, usable 24.7 x 23.8 cm" loading="lazy" decoding="async" style="width:100%;border-radius:12px;background:#fff;">'
 '<img src="/images/bag-size-l.webp?v=20261220c" alt="Large valve bag dimensions: outer 33.4 x 29.5 cm, usable 30.5 x 28 cm" loading="lazy" decoding="async" style="width:100%;border-radius:12px;background:#fff;">'
 '</div></div></section>')
f='products/valve-vacuum-sealer-bags/index.html'
if os.path.exists(f):
    s=open(f).read()
    if 'bag-size-s' not in s:
        s=re.sub(r'<footer', size+NL+'<footer', s, count=1); open(f,'w').write(s); print('SIZECHART-OK')

# TRUE-SELLING-POINTS-BEGIN

# i) 真卖点口径（来自项目历史会话）+ 透明 cutout 缓存刷新
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read()
    if '20261220c' in s2:
        open(f,'w').write(s2.replace('?v=20261220c','?v=20261220d'))
CARD2 = 'background:#fff;border:1px solid #e7e9f3;border-radius:12px;padding:20px;'
def fcard(t, d):
    return '<div style="'+CARD2+'"><h3 style="font-size:15px;margin:0 0 6px;">'+t+'</h3><p style="font-size:13.5px;color:#555;margin:0;line-height:1.55;">'+d+'</p></div>'
FEATS = [
 ('Seals juicy food, safely','An absorbent sponge tip and a drain tube route liquid away from the motor — the pump body never touches juice. Shrimp, fresh meat and marinades go straight into the bag.'),
 ('Three containers, one pump','Universal valve bags, mason jars with proprietary 86/70&nbsp;mm lids, and vacuum canisters. One SKU covers the whole kitchen.'),
 ('Quiet and relentless','Under 60&nbsp;dB, 80-100 seals per USB-C charge, 210&nbsp;g in the hand — built for countertop demos and daily use.'),
]
FRESH = [('Meat','10-14 days'),('Seafood','8-10 days'),('Fresh produce','14-20 days'),('Nuts &amp; dry goods','6-12 months')]
frows = ''.join('<tr><td style="padding:8px 12px;color:#555;border-bottom:1px solid #eee;">'+a+'</td><td style="padding:8px 12px;font-weight:600;border-bottom:1px solid #eee;">'+b+'</td></tr>' for a,b in FRESH)
ftable = '<table style="border-collapse:collapse;width:100%;font-size:13.5px;margin-top:4px;"><tr style="text-align:left;color:#999;font-size:12px;"><th style="padding:8px 12px;">In a vacuum bag</th><th style="padding:8px 12px;">vs traditional storage</th></tr>'+frows+'</table>'
sec = ('<section style="padding:64px 0;"><div class="shell"><p style="letter-spacing:.18em;font-size:12px;font-weight:700;color:#3b4bd8;margin:0 0 8px;">ENGINEERED FOR REAL FOOD</p>'
 '<h2 style="font-size:30px;margin:0 0 8px;">Juicy food is the whole point</h2>'
 '<p style="color:#555;max-width:680px;margin:0 0 28px;line-height:1.6;">Most handheld pumps choke on wet food. The PVS02 is built around it — that is the demo your buyers will remember.</p>'
 '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-bottom:32px;">'+''.join(fcard(t,d) for t,d in FEATS)+'</div>'
 '<h3 style="font-size:16px;margin:0 0 10px;">How long food stays fresh</h3>'+ftable+'</div></section>')
f='index.html'
s=open(f).read()
if 'Juicy food is the whole point' not in s:
    s=re.sub(r'<footer', sec+NL+'<footer', s, count=1)
    open(f,'w').write(s); print('FEATURES-OK')
# 画廊 caption 升级
f='products/pvs02-handheld-vacuum-sealer/index.html'
s=open(f).read()
o=s
s=s.replace('Works with matching mason-jar lids for pantry storage','Proprietary 86/70&nbsp;mm mason-jar lids — a reusable consumable customers come back for')
if s!=o: open(f,'w').write(s); print('MASON-CAPTION-OK')

# DEMO-VIDEO-BEGIN

# j) demo video section (products page)
vid = ('<section style="padding:56px 0;"><div class="shell" style="text-align:center;"><h2 style="font-size:26px;margin:0 0 8px;">Watch it work</h2>'
 '<p style="color:#555;margin:0 0 20px;font-size:14px;">Real unit, real bag — the display climbs toward -60&nbsp;kPa as the bag tightens around the food.</p>'
 '<video src="/videos/demo-pvs02.mp4?v=20261220d" poster="/images/demo-poster.jpg?v=20261220d" autoplay muted loop playsinline controls preload="metadata" style="width:100%;max-width:400px;border-radius:14px;box-shadow:0 12px 32px rgba(20,30,80,.18);"></video>'
 '</div></section>')
f='products/pvs02-handheld-vacuum-sealer/index.html'
if os.path.exists(f):
    s=open(f).read()
    if 'demo-pvs02.mp4' not in s:
        s=re.sub(r'<footer', vid+NL+'<footer', s, count=1)
        open(f,'w').write(s); print('VIDEO-OK')

# INDEXNOW-BEGIN

# k) robots sitemap line + IndexNow key file
NL = chr(10)
KEY = "e482acbb55a0d7d3"
f = 'robots.txt'
if os.path.exists(f):
    s = open(f).read()
    if 'Sitemap:' not in s:
        open(f,'w').write(s + NL + 'Sitemap: https://go.freshlocksealer.com/sitemap.xml' + NL)
        print('ROBOTS-SITEMAP-OK')
open(KEY + '.txt','w').write(KEY)
print('INDEXNOW-KEY-OK')
