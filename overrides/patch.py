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
