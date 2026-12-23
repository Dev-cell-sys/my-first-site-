import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#FFD700,#FF6B00);color:#000;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🎯 DAILY CHALLENGE</h3><p id="dailyText">Loading...</p><button id="dailyBtn" onclick="claim()" style="background:#000;color:#FFD700;border:none;padding:10px 20px;border-radius:10px;font-weight:bold">CLAIM +50 COINS</button></div>'
script='<script>let today=new Date().toDateString();let last=localStorage.getItem("dailyDate");let challenges=["Play 3 Games Today!","Win Memory Game!","Beat a Friend Online!","Buy Something in Shop!","Share Empire to 1 Friend!"];let ch=challenges[new Date().getDate()%challenges.length];document.getElementById("dailyText").textContent=ch+(last==today?" - ✅ DONE TODAY! Come back tomorrow!":" - Do am & Claim!");if(last==today)document.getElementById("dailyBtn").style.display="none";function claim(){let c=parseInt(localStorage.getItem("coins")||0)+50;localStorage.setItem("coins",c);localStorage.setItem("dailyDate",today);alert("You win +50 Coins! 🎉 You now get "+c+" Coins!");location.reload();}</script>'
if "DAILY CHALLENGE" not in t:
    t=t.replace("<body",box+"<body",1)
    t=t.replace("</body>",script+"</body>")
    p.write_text(t)
print("Daily Added!")
