import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
chat='<div style="background:#111;border:2px solid #00F0FF;border-radius:15px;padding:15px;margin:15px;color:#fff"><h3 style="text-align:center">💬 EMPIRE CHAT ROOM</h3><div id="chatBox" style="background:#000;height:150px;overflow-y:auto;padding:10px;border-radius:10px;font-size:14px"></div><div style="display:flex;gap:5px;margin-top:10px"><input id="chatInput" placeholder="Type message..." style="flex:1;padding:10px;border-radius:10px;border:none"><button onclick="sendChat()" style="background:#00F0FF;color:#000;border:none;padding:10px 15px;border-radius:10px;font-weight:bold">SEND</button></div></div>'
script='<script>function loadChat(){let msgs=JSON.parse(localStorage.getItem("empireChat")||\'["🤖 Empire Bot: Welcome to Empire Chat! 👑","🤖 Empire Bot: Be kind, no insult!"]\');document.getElementById("chatBox").innerHTML=msgs.map(m=>"<p>"+m+"</p>").join("");document.getElementById("chatBox").scrollTop=9999;}function sendChat(){let inp=document.getElementById("chatInput");if(!inp.value)return;let name=localStorage.getItem("playerName")||"Player";let msgs=JSON.parse(localStorage.getItem("empireChat")||"[]");msgs.push("👤 "+name+": "+inp.value);if(msgs.length>30)msgs=msgs.slice(-30);localStorage.setItem("empireChat",JSON.stringify(msgs));inp.value="";loadChat();}setTimeout(loadChat,500);</script>'
if "EMPIRE CHAT ROOM" not in t:
    t=t.replace("</body>",chat+script+"</body>")
    p.write_text(t)
print("Chat Added!")
