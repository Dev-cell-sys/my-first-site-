import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
board='<div style="background:#1a1a1a;border:2px solid #FFD700;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🏆 TOP PLAYERS</h3><div id="board">Loading...</div></div>'
script='<script>let name=localStorage.getItem("player")||prompt("Enter Your Name, King!");localStorage.setItem("player",name);let lb=JSON.parse(localStorage.getItem("lb")||"[]");let myCoins=parseInt(localStorage.getItem("coins")||0);let ex=lb.find(x=>x.n==name);if(ex){ex.c=Math.max(ex.c,myCoins)}else{lb.push({n:name,c:myCoins})}lb.sort((a,b)=>b.c-a.c);localStorage.setItem("lb",JSON.stringify(lb));document.getElementById("board").innerHTML=lb.slice(0,5).map((x,i)=>`${i+1}. ${x.n} - 🪙 ${x.c}`).join("<br>");</script>'
if "TOP PLAYERS" not in t:
    t=t.replace("<body",board+"<body",1)
    t=t.replace("</body>",script+"</body>")
    p.write_text(t)
print("Leaderboard Added!")
