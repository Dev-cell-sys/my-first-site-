import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
ai='<div style="background:linear-gradient(90deg,#00F0FF,#7B00FF);color:#fff;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🤖 PLAY VS AI COMPUTER</h3><p>Beat the Robot, Win +30 Coins!</p><div style="display:flex;gap:10px;justify-content:center"><button onclick="playAI(\'easy\')" style="background:#00FF88;color:#000;border:none;padding:10px 15px;border-radius:10px;font-weight:bold">EASY 😊</button><button onclick="playAI(\'hard\')" style="background:#FFD700;color:#000;border:none;padding:10px 15px;border-radius:10px;font-weight:bold">HARD 😤</button><button onclick="playAI(\'impossible\')" style="background:#FF0000;color:#fff;border:none;padding:10px 15px;border-radius:10px;font-weight:bold">IMPOSSIBLE 💀</button></div><p id="aiResult" style="margin-top:10px;font-weight:bold"></p></div>'
script='<script>function playAI(level){let you=Math.floor(Math.random()*100)+1;let ai=Math.floor(Math.random()*100)+1;if(level=="easy")ai=Math.floor(Math.random()*60)+1;if(level=="hard")ai=Math.floor(Math.random()*80)+20;if(level=="impossible")ai=Math.floor(Math.random()*30)+70;let msg="You: "+you+" | AI Robot: "+ai+" - ";if(you>ai){let c=parseInt(localStorage.getItem("coins")||0)+30;localStorage.setItem("coins",c);msg+="YOU WIN! 🎉 +30 Coins! You now get "+c;}else if(you==ai){msg+="DRAW! 🤝 Try Again!";}else{msg+="AI WIN! 🤖 Robot too strong! Try Again!";}document.getElementById("aiResult").textContent=msg;}</script>'
if "PLAY VS AI" not in t:
    t=t.replace("</body>",ai+script+"</body>")
    p.write_text(t)
print("AI Added!")
