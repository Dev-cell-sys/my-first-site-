import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
profile='<div id="profile" style="background:#1a1a1a;border:2px solid #FFD700;border-radius:15px;padding:15px;margin:15px;text-align:center"></div>'
script='''<script>
let user=JSON.parse(localStorage.getItem("devUser")||"null");
if(!user){
  let n=prompt("Enter Your Name for Empire 2.0:");
  let av=prompt("Pick Avatar: 👑 🦁 🐉 🔥 😎","");
  user={name:n||"Player",avatar:av||"👑",coins:parseInt(localStorage.getItem("coins")||0),joined:new Date().toLocaleDateString()};
  localStorage.setItem("devUser",JSON.stringify(user));
}
document.getElementById("profile").innerHTML=`<div style="font-size:40px">${user.avatar}</div><h2>${user.name}</h2><p>🪙 ${user.coins} Coins | 📅 Joined: ${user.joined}</p><button onclick="logout()" style="background:red;color:#fff;border:none;padding:8px 15px;border-radius:10px">Logout</button>`;
function logout(){localStorage.removeItem("devUser");location.reload();}
</script>'''
if "devUser" not in t:
    t=t.replace("<body",profile+"<body",1)
    t=t.replace("</body>",script+"</body>")
    p.write_text(t)
print("Login Added!")
