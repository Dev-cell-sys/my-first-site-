import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#111;border:2px solid #FF0000;border-radius:15px;padding:15px;margin:15px;text-align:center;color:#fff"><h3>🛡️ EMPIRE POLICE - REPORT BAD PLAYER</h3><p>Someone insult you? Cheat? Report am!</p><input id="reportName" placeholder="Bad Player Name..." style="padding:10px;border-radius:10px;border:none;width:80%;margin:3px"><select id="reportReason" style="padding:10px;border-radius:10px;width:85%;margin:3px"><option>Insult / Bad Words</option><option>Cheating</option><option>Scam / Fake Gift</option><option>Spam</option></select><button onclick="reportPlayer()" style="background:#FF0000;color:#fff;border:none;padding:10px 20px;border-radius:10px;font-weight:bold;margin-top:5px">REPORT 🚨</button><p id="reportMsg" style="font-weight:bold;margin-top:8px;color:#FFD700"></p><p style="font-size:11px;color:#aaa">Only Dev (King) fit ban player. Be honest!</p></div>'
script='<script>function reportPlayer(){let n=document.getElementById("reportName").value;let r=document.getElementById("reportReason").value;if(!n){document.getElementById("reportMsg").textContent="Put player name!";return;}window.open("https://wa.me/2348132036986?text=🚨%20REPORT:%20"+encodeURIComponent(n)+"%20-%20"+encodeURIComponent(r),"_blank");document.getElementById("reportMsg").textContent="Report sent to King Dev! 👑 "+n+" go face police!";}</script>'
if "EMPIRE POLICE" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Police Added!")
