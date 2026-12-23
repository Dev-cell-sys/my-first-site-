import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
btn='<button onclick="toggle()" style="position:fixed;top:10px;right:10px;z-index:999;padding:10px 15px;border-radius:20px;background:#FFD700;border:none;font-weight:bold">☀️/🌙</button>'
script='<script>function toggle(){document.body.classList.toggle("light");if(document.body.classList.contains("light")){document.body.style.background="#f5f5f5";document.body.style.color="#000"}else{document.body.style.background="#0a0a0a";document.body.style.color="#fff"}}<\/script>'
if "toggle()" not in t:
    t=t.replace("<body",btn+"<body",1)
    t=t.replace("</body>",script+"</body>")
    p.write_text(t)
print("Theme Toggle Added!")
