import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#00FF00,#006400);color:#fff;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🏟️ EMPIRE STADIUM - FOOTBALL PREDICTION</h3><p>Bet 20 Coins, Predict Winner, Win 50 Coins!</p><p style="font-weight:bold">⚽ TODAY: Real Madrid vs Barcelona</p><div style="display:flex;gap:8px;justify-content:center"><button onclick="betStadium(\'Real Madrid\')" style="background:#fff;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">Real Madrid</button><button onclick="betStadium(\'Draw\')" style="background:#FFD700;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">Draw</button><button onclick="betStadium(\'Barcelona\')" style="background:#000;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">Barcelona</button></div><p id="stadiumMsg" style="font-weight:bold;margin-top:10px"></p></div>'
script='<script>function betStadium(pick){let c=parseInt(localStorage.getItem("coins")||0);if(c<20){document.getElementById("stadiumMsg").textContent="You need 20 Coins to bet! Play games first!";return;}let results=["Real Madrid","Draw","Barcelona"];let winner=results[Math.floor(Math.random()*3)];c-=20;if(pick==winner){c+=50;document.getElementById("stadiumMsg").textContent="GOAL! 🎉 Winner: "+winner+" - YOU WIN +50 Coins! You now get "+c+"!";}else{document.getElementById("stadiumMsg").textContent="Winner: "+winner+" - You lose 20 Coins! Try again! You get "+c; }localStorage.setItem("coins",c);}</script>'
if "EMPIRE STADIUM" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Stadium Added!")
