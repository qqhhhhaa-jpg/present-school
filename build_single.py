import re
H=''
def strip(src):
    src=re.sub(r'^import .*?;\s*$','',src,flags=re.M)
    return src
util=strip(open(H+'js/util.js',encoding='utf-8').read()).replace('export ','')
store=strip(open(H+'js/store.js',encoding='utf-8').read())
names=re.findall(r'^export (?:const|function|let) (\w+)',store,flags=re.M)
store=re.sub(r'^export ','',store,flags=re.M)
store='const db = (() => {\n'+store+'\nreturn { '+', '.join(names)+' };\n})();\n'
views=re.sub(r'^export ','',strip(open(H+'js/views.js',encoding='utf-8').read()),flags=re.M)
app=strip(open(H+'js/app.js',encoding='utf-8').read())
app=re.sub(r'^export ','',app,flags=re.M)
js='"use strict";\n(() => {\n'+util+'\n'+store+'\n'+views+'\n'+app+'\n})();\n'
css=open(H+'css/app.css',encoding='utf-8').read()
import re as _re
FAV=_re.search(r'<link rel="icon" href="[^"]*">',open(H+'index.html',encoding='utf-8').read()).group(0)
html=f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com data:; img-src 'self' data: blob: https://*.supabase.co; media-src 'self' blob: https://*.supabase.co; connect-src 'self' https://*.supabase.co wss://*.supabase.co https://cdnjs.cloudflare.com; worker-src 'self' blob: https://cdnjs.cloudflare.com; frame-src 'self' blob:; object-src 'none'; base-uri 'self';">
<meta http-equiv="X-Content-Type-Options" content="nosniff">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>حاضر · الحضور والانصراف</title>
<meta name="theme-color" content="#1E2B5C">
{FAV}
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="حاضر">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap">
<style>
{css}
</style>
</head>
<body>
<div id="hader-intro" class="hintro" aria-label="شاشة الترحيب بمنصة حاضر">
  <div class="hintro-glow"></div>
  <div class="hintro-frame">
    <div class="hintro-pulse"></div>
    <span class="hintro-c tr"></span>
    <span class="hintro-c tl"></span>
    <span class="hintro-c br"></span>
    <span class="hintro-c bl"></span>
    <svg class="hintro-ghost" viewBox="44 4 242 140" aria-hidden="true"><g fill="none" stroke-width="19" stroke-linecap="round" stroke-linejoin="round" stroke="#FFFFFF"><path d="M198 100 V16"/><path d="M118 100 V88 Q118 64 141 64 Q164 64 164 88 V100 H78 Q62 100 60 116 L57 132"/><path d="M98 100 V86"/><path d="M226 62 H272 L240 100 H198"/></g></svg>
    <div class="hintro-trail"></div>
    <div class="hintro-reveal">
      <svg viewBox="44 4 242 140" aria-hidden="true"><g fill="none" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"><g stroke="#FFFFFF"><path d="M198 100 V16"/><path d="M118 100 V88 Q118 64 141 64 Q164 64 164 88 V100 H78 Q62 100 60 116 L57 132"/><path d="M98 100 V86"/></g><g stroke="#34C3AE"><path d="M226 62 H272 L240 100 H198"/></g></g><rect x="131.5" y="26.5" width="19" height="19" rx="2.5" transform="rotate(45 141 36)" fill="#F2A93B"/></svg>
    </div>
    <div class="hintro-beam"></div>
    <div class="hintro-pill">حاضر ✓</div>
  </div>
  <div class="hintro-cap">
    <b>مدرستك في جيبك</b>
    <span>منظومة الحضور والمتابعة الذكية</span>
  </div>
</div>
<div id="app"></div>
<noscript>يحتاج هذا الموقع تفعيل JavaScript.</noscript>
<script>
{js}
</script>
</body>
</html>
'''
open('حاضر.html','w',encoding='utf-8').write(html)
open('index.html','w',encoding='utf-8').write(html)
art=f'''<title>حاضر · الحضور والانصراف</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap">
<style>
{css}
</style>
<div id="app"></div>
<script>
{js}
</script>
'''
pass
print(len(names), 'store exports')
