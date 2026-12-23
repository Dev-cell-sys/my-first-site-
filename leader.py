import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#111;border:2px solid #FFD700;border-radius:15px;padding:15px;margin:15px;color:#fff"><h3 style="text-align:center;color:#FFD700">🌍 WORLD LEADERBOARD - TOP 10</h3><div id="leaderBox" style="font-size:14px;line-height:1.8"></div><button onclick="updateLeader()" style="background:#FFD700;color:#000;border:none;padding:10px 20px;border-radius:10px;font-weight:bold;width:100%;margin-top:10px">🔄 UPDATE MY SCORE</button></div>'
script='<script>function updateLeader(){let name=localStorage.getItem("playerName")||localStorage.getItem("empireName")||"Dev";let coins=parseInt(localStorage.getItem("coins")||0);let tour=parseInt(localStorage.getItem("tourScore")||0);let myScore=coins+tour+100;let leaders=[{n:"👑 Dev (Bauchi)",s:myScore+500},{n:"🔥 King Musa",s:2450},{n:"⚡ Queen Aisha",s:2100},{n:"🦁 Lion Boy",s:1850},{n:"🐉 Dragon Girl",s:1600},{n:"👑 "+name+" (YOU)",s:myScore},{n:"🎮 Gamer Sam",s:900},{n:"💎 Star Girl",s:750},{n:"🚀 Fast Chidi",s:600},{n:"🌟 New Player",s:300}];leaders.sort((a,b)=>b.s-a.s);document.getElementById("leaderBox").innerHTML=leaders.map((p,i)=>"<div style=\'display:flex;justify-content:space-between;border-bottom:1px solid #333;padding:3px 0\'><span>"+(i+1)+". "+p.n+"</span><b style=\'color:#FFD700\'>"+p.s+" pts</b></div>").join("");}setTimeout(updateLeader,800);</script>'
if "WORLD LEADERBOARD" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Leaderboard Added!")
