import re
s=open("src/base.html",encoding="utf-8").read()
css=open("src/style.css",encoding="utf-8").read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a)); s=s.replace(a,b)
I=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICO={
'today':'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
'program':'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 14h2M14 14h2M8 18h2"/>',
'library':'<path d="M6 7v10M18 7v10M3 9v6M21 9v6M6 12h12"/>',
'motion':'<circle cx="14" cy="4" r="2"/><path d="m8 21 3-6 3 2v5M5 12l4-4 4 1 3 4h4M11 15l-2-4"/>',
'progress':'<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
'body':'<path d="M3 8h18v8H3z"/><path d="M7 8v3M11 8v4M15 8v3M19 8v4"/>',
'book':'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M8 7h8M8 11h6"/>',
}
MARK='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M3 3h18"/><path d="M8 3l2 6M16 3l-2 6"/><circle cx="12" cy="8.5" r="2"/><path d="M12 11v6M12 17l-3 4M12 17l3 4"/></svg>'
head='''<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#060709">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="كاليسثينيكس">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">'''
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',head)
rep('<title>برنامج الكاليسثينيكس</title>','<title>كاليسثينيكس</title>')
s=re.sub(r"<style>.*?</style>","<style>\n"+css.replace("\\","\\\\")+"</style>",s,count=1,flags=re.S)
nav=[('today','اليوم'),('program','البرنامج'),('library','التمارين'),('motion','الحركة'),('progress','التقدم'),('body','الجسم')]
old_hdr=s[s.index('<header>'):s.index('</nav>')+6]
new_hdr=f'''<div class="top"><div class="wrap"><a class="brand" href="#today"><span class="mk">{MARK}</span><span><b>كاليسثينيكس</b><small>CALISTHENICS</small></span></a><a class="ib" href="#sources" aria-label="المصادر والنسخة الاحتياطية">{I(ICO['book'])}</a></div></div>
<header class="hero"><div class="wrap hd"><div class="ht"><div class="kick">٥ أيام · قوة · مرونة · ريكومب</div><h1>ابنِ <em>جسمك</em><br>بوزنك</h1><p id="hstat"></p><p><span id="sync">البيانات محفوظة في جهازك</span></p></div><svg id="hfig" viewBox="0 0 300 320" aria-hidden="true"></svg></div></header>
<nav id="nav" aria-label="الأقسام">
{"".join(f'<a href="#{k}">{I(ICO[k])}<span>{n}</span></a>' for k,n in nav)}
</nav>'''
s=s.replace(old_hdr,new_hdr)
rep(" const r=(location.hash||'#today').slice(1);const k=V[r]?r:'today';",
    " const r=(location.hash||'#today').slice(1);const k=V[r]?r:'today';document.body.dataset.r=k;\n {const L=sessList(),wk=L.filter(s=>(new Date()-pdate(s.date))<6048e5&&s.sid!=='REST').length;$('hstat').innerHTML=`<b style=\"color:#fff;font:900 18px Cairo\">${ar(wk)}/${ar(planN())}</b> جلسات هالأسبوع · ${ar(L.length)} جلسة محفوظة`}")
# backup
rep("V.sources=()=>`<h2>المصادر</h2>",
 "V.sources=()=>`<h2>النسخة الاحتياطية</h2><div class=\"card\"><p style=\"margin:0\">بياناتك محفوظة في هذا الجهاز بس. صدّرها ملف واحفظه، وتقدر ترجّعها في أي جهاز.</p><div class=\"bk\"><button class=\"pri\" id=\"bkx\">صدّر بياناتي</button><label for=\"bki\">استورد ملف</label><input type=\"file\" id=\"bki\" accept=\"application/json,.json\"></div></div><h2 style=\"margin-top:26px\">المصادر</h2>")
rep(" <div class=\"zone\"><b>ملاحظة:</b> شروط الهيومان فلاق والجداول الزمنية مبنية على خبرة المدربين، مو على دراسات (Coaching experience). البرنامج ما يغني عن تقييم أخصائي إذا عندك ألم.</div>`;",
 " <div class=\"zone\"><b>ملاحظة:</b> شروط الهيومان فلاق والجداول الزمنية مبنية على خبرة المدربين، مو على دراسات (Coaching experience). البرنامج ما يغني عن تقييم أخصائي إذا عندك ألم.</div><p class=\"cpy\">© Ph.Mahmoud Alhifdhi</p>`;\n"
 "A.sources=()=>{$('bkx').onclick=()=>{const b=new Blob([JSON.stringify({app:'cal',v:1,at:new Date().toISOString(),data:st},null,1)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='calisthenics-'+today()+'.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)};\n"
 " $('bki').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const j=JSON.parse(await f.text()),d=j.data||j;if(!d.settings||typeof d.sessions!=='object')throw 0;if(!confirm('الاستيراد يستبدل بياناتك الحالية في هذا الجهاز. متأكد؟'))return;st={settings:d.settings,sessions:d.sessions||{},body:d.body||{}};lsSave();toast('رجعت بياناتك');location.hash='today'}catch{toast('الملف غير صالح')}e.target.value=''}};")
rep("</script>\n</body>","</script>\n<script>if('serviceWorker' in navigator&&location.protocol==='https:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js'))</script>\n</body>")
rep("A.today=()=>{\n const d=getDraft(),v=$('view');","A.today=()=>{\n const d=getDraft(),v=$('view');{const o=document.querySelector('.day.on'),sc=o?.parentElement;if(o&&sc)sc.scrollLeft+=o.getBoundingClientRect().left-sc.getBoundingClientRect().left-(sc.clientWidth-o.clientWidth)/2}")
rep("البرتقالي هي خطوتك الحالية","الأحمر هي خطوتك الحالية، والذهبي اللي خلّصتها")
# claude-only hooks are harmless outside claude.ai; keep.
open("index.html","w",encoding="utf-8").write(s)
print("ok",len(s))
