import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
bar='<div style="position:fixed;top:10px;left:10px;z-index:999;background:#FFD700;color:#000;padding:8px 15px;border-radius:20px;font-weight:bold">🪙 <span id="coins">0</span> Coins</div>'
script='<script>let c=parseInt(localStorage.getItem("coins")||0);document.getElementById("coins").textContent=c;document.addEventListener("click",e=>{if(e.target.closest("a")){c+=10;localStorage.setItem("coins",c);document.getElementById("coins").textContent=c}});</script>'
if "coins" not in t:
    t=t.replace("<body",bar+"<body",1)
    t=t.replace("</body>",script+"</body>")
    p.write_text(t)
print("Coins Added!")
