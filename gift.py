import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#FF1493,#FF6B00);color:#fff;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🎁 GIFT SYSTEM - SEND LOVE!</h3><p>Send Coins to Your Friend!</p><input id="giftName" placeholder="Friend Name..." style="padding:10px;border-radius:10px;border:none;width:80%;margin:3px"><input id="giftAmount" type="number" placeholder="Coins e.g 50" style="padding:10px;border-radius:10px;border:none;width:80%;margin:3px"><button onclick="sendGift()" style="background:#fff;color:#FF1493;border:none;padding:10px 20px;border-radius:10px;font-weight:bold;margin-top:5px">SEND GIFT 🎁</button><p id="giftMsg" style="font-weight:bold;margin-top:8px"></p></div>'
script='<script>function sendGift(){let name=document.getElementById("giftName").value;let amt=parseInt(document.getElementById("giftAmount").value||0);let c=parseInt(localStorage.getItem("coins")||0);if(!name||amt<=0){document.getElementById("giftMsg").textContent="Put friend name & coins!";return;}if(c<amt){document.getElementById("giftMsg").textContent="You no get enough coins! You get "+c;return;}localStorage.setItem("coins",c-amt);let code="GIFT-"+Math.random().toString(36).substring(2,8).toUpperCase();document.getElementById("giftMsg").textContent="Gift Sent to "+name+"! 🎁 Give them this CODE: "+code+" - They go enter am to claim "+amt+" Coins!";alert("Send this CODE to "+name+" on WhatsApp: "+code+" = "+amt+" Coins!");}</script>'
if "GIFT SYSTEM" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Gift Added!")
