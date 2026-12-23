import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#FFD700,#FF6B00);color:#000;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🏆 WEEKLY TOURNAMENT</h3><p id="tourText">Loading...</p><p>🥇 1st: 1000 Coins + 👑 Crown<br>🥈 2nd: 500 Coins<br>🥉 3rd: 200 Coins</p><button onclick="joinTour()" style="background:#000;color:#FFD700;border:none;padding:12px 25px;border-radius:10px;font-weight:bold">JOIN TOURNAMENT ⚔️</button><p id="tourResult" style="font-weight:bold;margin-top:10px"></p></div>'
script='<script>let tourScore=parseInt(localStorage.getItem("tourScore")||0);document.getElementById("tourText").textContent="Your Tournament Score: "+tourScore+" points | Players Joined: "+(120+tourScore);function joinTour(){let pts=Math.floor(Math.random()*100)+50;tourScore+=pts;localStorage.setItem("tourScore",tourScore);let msg="You score "+pts+" points! Total: "+tourScore+"! ";if(tourScore>=500){let c=parseInt(localStorage.getItem("coins")||0)+1000;localStorage.setItem("coins",c);msg+="🏆 YOU WIN TOURNAMENT! +1000 Coins! You now get "+c+" Coins! 👑";localStorage.setItem("tourScore",0);}else{msg+="Need 500 points to win! Play again!";}document.getElementById("tourResult").textContent=msg;document.getElementById("tourText").textContent="Your Tournament Score: "+tourScore+" points";}</script>'
if "WEEKLY TOURNAMENT" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Tournament Added!")
