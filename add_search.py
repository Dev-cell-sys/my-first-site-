t=open('index.html').read()
if 'id="searchBox"' not in t:
    search='<input id="searchBox" placeholder="🔍 Search game..." style="width:90%;padding:15px;border-radius:20px;border:none;font-size:18px;margin:15px 0" oninput="s(this.value)">'
    t=t.replace('<body',search+'<body',1) if False else t
    # put search after first <h1> or body
    import re
    t=re.sub(r'(<body[^>]*>)',r'\1'+search, t, count=1)
    js='<script>function s(q){q=q.toLowerCase();document.querySelectorAll("a").forEach(a=>{if(a.href.includes(".html")){a.style.display=a.textContent.toLowerCase().includes(q)?"":"none"}})}</script>'
    t=t.replace('</body>',js+'</body>')
    open('index.html','w').write(t)
    print('Search added!')
else:
    print('Search already dey!')
