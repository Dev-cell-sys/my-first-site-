import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#000;color:#FFD700;border:3px solid #FFD700;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🏆 EMPIRE HALL OF FAME - LEGENDS FOREVER!</h3><div style="background:#111;border-radius:10px;padding:10px;text-align:left"><p>🥇 <b>1. King Dev</b> - Founder - 999,999 Coins 👑</p><p>🥈 <b>2. Queen Lagos</b> - 50,000 Coins 🌟</p><p>🥉 <b>3. King Accra</b> - 45,000 Coins 🔥</p><p>4. <b>Warrior Abuja</b> - 30,000 Coins ⚔️</p><p>5. <b>Star Kano</b> - 25,000 Coins ⭐</p></div><p>Your Coins: <b id="hallCoins">0</b></p><p id="hallRank" style="font-weight:bold"></p><button onclick="claimHall()" style="background:#FFD700;color:#000;border:none;padding:12px 25px;border-radius:10px;font-weight:bold">🏆 CLAIM YOUR RANK!</button><p id="hallMsg" style="font-weight:bold;margin-top:10px"></p></div>'
script='<script>function claimHall(){let c=parseInt(localStorage.getItem("coins")||0);let rank="";if(c>=10000)rank="🥇 LEGEND! You enter TOP 10!";else if(c>=5000)rank="🥈 MASTER! Top 50!";else if(c>=1000)rank="🥉 RISING LEGEND! Top 100!";else rank="Keep grinding! You need 1000 Coins to enter Hall of Fame! Play games!";document.getElementById("hallRank").textContent="Your Rank: "+rank;document.getElementById("hallMsg").textContent="Coins: "+c+" - "+rank;}document.getElementById("hallCoins").textContent=parseInt(localStorage.getItem("coins")||0);</script>'
if "HALL OF FAME" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Hall Added!")
