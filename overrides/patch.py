import re, os, glob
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
V='?v=20261220a'
for f in glob.glob('**/*.html', recursive=True):
    s2=open(f).read(); o=s2
    s2=s2.replace('assets/site.css','assets/site.css'+V)
    s2=s2.replace('images/pvs02-real-front.webp','images/pvs02-real-front.webp'+V)
    s2=s2.replace('images/pvs02-cutout.webp','images/pvs02-cutout.webp'+V)
    if s2!=o: open(f,'w').write(s2)
print('CACHE-BUST-OK')

