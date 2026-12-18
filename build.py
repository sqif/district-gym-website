import re, subprocess, shutil, base64, os, pathlib, sys, zipfile
R=pathlib.Path(__file__).resolve().parent; D=R/'site'
if D.exists(): shutil.rmtree(D)
(D/'images').mkdir(parents=True); (D/'fonts').mkdir()
# 1. Tailwind
subprocess.run(['npx','tailwindcss','-c','tailwind.config.js','-i','in.css','-o','tw.css','--minify'],cwd=R,check=True,capture_output=True)
fontface=''
for w in (800,900):
    shutil.copy(R/f'node_modules/@fontsource/sarpanch/files/sarpanch-latin-{w}-normal.woff2', D/'fonts'/f'sarpanch-{w}.woff2')
    fontface+=f"@font-face{{font-family:'Sarpanch';font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/sarpanch-{w}.woff2) format('woff2');}}\n"
tw=(R/'tw.css').read_text()
# custom <style> block from the source goes into styles.css too
src=(R/'src/index.src.html').read_text()
m=re.search(r'<style>(?!.*<style>)(.*?)</style>', src[src.index('<!-- build:css -->'):] if False else src, re.S)
styles=re.findall(r'<style>(.*?)</style>',src,re.S)
custom=[x for x in styles if 'html, body' in x][0]
css=fontface+tw+'\n'+custom
(D/'styles.css').write_text(css)
# 2. HTML: strip dev block + inline <style> (moved to styles.css), inject stylesheet + font preloads
h=re.sub(r'<!-- dev:start -->.*?<!-- dev:end -->\n','',src,flags=re.S)
h=h.replace(f'<style>{custom}</style>','')
h=re.sub(r'\n\s*\n\s*\n','\n\n',h)
h=h.replace('<!-- build:css -->','<link rel="preload" href="fonts/sarpanch-800.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="fonts/sarpanch-900.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="styles.css">')
assert 'cdn.tailwindcss' not in h and 'fonts.googleapis' not in h
(D/'index.html').write_text(h)
for f in (R/'assets/images').glob('*'):
    shutil.copy(f,D/'images'/f.name)
# 3. single-file preview (everything inlined, runs offline)
def b64(path,mime): return f'data:{mime};base64,'+base64.b64encode(open(path,'rb').read()).decode()
one=h
fc=''
for w in (800,900): fc+=f"@font-face{{font-family:'Sarpanch';font-style:normal;font-weight:{w};font-display:swap;src:url({b64(D/'fonts'/f'sarpanch-{w}.woff2','font/woff2')}) format('woff2');}}\n"
css1=fc+tw+'\n'+custom
one=re.sub(r'<link rel="preload"[^>]*>\n','',one)
one=one.replace('<link rel="stylesheet" href="styles.css">',f'<style>{css1}</style>')
def imgsub(m):
    p=m.group(2); path=D/p
    mime='image/jpeg' if p.endswith('.jpg') else 'image/png'
    return m.group(1)+b64(path,mime)+'"'
# inline only images used on the page (not og meta absolute URLs)
one=re.sub(r'((?:src|href)=")(images/[a-z0-9\-]+\.(?:jpg|png))"',imgsub,one)
(R/'dist').mkdir(exist_ok=True); (R/'dist'/'district-gym.html').write_text(one)
# 4. SEO + hosting files
(D/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: https://YOUR-DOMAIN.com/sitemap.xml\n')
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url>\n    <loc>https://YOUR-DOMAIN.com/</loc>\n    <lastmod>2026-12-03</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>1.0</priority>\n  </url>\n</urlset>\n')
(D/'_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/images/*
  Cache-Control: public, max-age=2592000

/styles.css
  Cache-Control: public, max-age=86400
''')
shutil.copy(R/'src/404.html',D/'404.html')
(D/'set-domain.sh').write_text('''#!/usr/bin/env bash
# Usage: ./set-domain.sh https://www.districtgym.ae
# Replaces the placeholder domain in index.html, sitemap.xml and robots.txt.
set -e
[ -z "$1" ] && { echo "Usage: ./set-domain.sh https://your-domain.com"; exit 1; }
NEW="${1%/}"
for f in index.html sitemap.xml robots.txt; do
  sed -i.bak "s#https://YOUR-DOMAIN.com#$NEW#g" "$f" && rm -f "$f.bak"
done
echo "Done. Domain set to $NEW"
''')
os.chmod(D/'set-domain.sh',0o755)
print('built', len(h), len(one))
