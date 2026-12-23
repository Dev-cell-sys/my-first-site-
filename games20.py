import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#7B00FF,#00F0FF);color:#fff;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🎮 20 NEW GAMES - EMPIRE 5.0!</h3><p>New Games Don Land! Play & Win Coins!</p><div id="newGames" style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:10px"></div></div>'
script='<script>let newGames=["🚀 Rocket Race","🧩 Puzzle Master","🎯 Sniper Shot","🏎️ Car Rush","🐍 Snake King","🍬 Candy Crush Clone","⚽ Penalty Shoot","🦸 Super Hero","🧠 Brain Test","💣 Bomb Defuse","🎲 Lucky Dice","🏗️ Build City","🦖 Dino Run","🎸 Guitar Hero","🏀 Basketball Star","🃏 Card King","🔫 Zombie Hunt","🍕 Pizza Maker","🚁 Helicopter","👽 Alien Attack"];document.getElementById("newGames").innerHTML=newGames.map(g=>"<button onclick=\\"playNewGame(\\'"+g+"\\')\\" style=\\"background:#fff;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold\\">"+g+"</button>").join("");function playNewGame(name){let win=Math.random()>0.4;if(win){let c=parseInt(localStorage.getItem("coins")||0)+20;localStorage.setItem("coins",c);alert(name+" - YOU WIN! 🎉 +20 Coins! You now get "+c);}else{alert(name+" - You Lose! 😅 Try Again!");}}</script>'
if "20 NEW GAMES" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("20 Games Added!")
