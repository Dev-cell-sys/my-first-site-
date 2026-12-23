import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#00B0FF,#00C853);color:#fff;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🌍 EMPIRE WORLD - WORLD CHAT!</h3><p>Players Online: <b id="worldOnline">1,234</b> | Countries: <b>50+</b></p><div id="worldChat" style="background:#fff;color:#000;border-radius:10px;padding:10px;height:120px;overflow-y:auto;text-align:left"><p><b>🇳🇬 King Lagos:</b> Empire na the best! 👑</p><p><b>🇬🇭 Queen Accra:</b> Ghana dey here! 🔥</p><p><b>🇺🇸 King New York:</b> USA don join! 🇺🇸</p><p><b>🇿🇦 King Joburg:</b> South Africa strong! 💪</p></div><input id="worldInput" placeholder="Type message to the World..." style="padding:10px;border-radius:10px;border:none;width:70%;margin-top:8px"><button onclick="sendWorld()" style="background:#FFD700;color:#000;border:none;padding:10px 15px;border-radius:10px;font-weight:bold;margin-left:5px">SEND 🌍</button><p style="font-size:11px;margin-top:5px">Chat with Kings from all over the World!</p></div>'
script='<script>function sendWorld(){let msg=document.getElementById("worldInput").value;if(!msg)return;let chat=document.getElementById("worldChat");let flags=["🇳🇬","🇬🇭","🇰🇪","🇿🇦","🇺🇸","🇬🇧"];let f=flags[Math.floor(Math.random()*flags.length)];chat.innerHTML+="<p><b>"+f+" You:</b> "+msg+"</p>";document.getElementById("worldInput").value="";chat.scrollTop=chat.scrollHeight;let c=parseInt(localStorage.getItem("coins")||0)+10;localStorage.setItem("coins",c);}setInterval(()=>{let o=document.getElementById("worldOnline");if(o)o.textContent=(1200+Math.floor(Math.random()*200)).toLocaleString();},5000);</script>'
if "EMPIRE WORLD" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("World Added!")
