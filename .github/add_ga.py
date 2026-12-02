import sys, re
SNIP = '''<!-- Google Analytics (GA4) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-57YN29RHD4"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-57YN29RHD4');
</script>
'''
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    if 'G-57YN29RHD4' in s:
        print('already', p); continue
    i = s.lower().find('</head>')
    if i < 0:
        sys.exit('no </head> in ' + p)
    s = s[:i] + SNIP + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
    print('added', p)
