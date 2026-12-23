import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:linear-gradient(90deg,#00FF88,#00F0FF);color:#000;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🎓 LEARN CODE WITH DEV!</h3><p>Dev, Age 15, Bauchi built Empire from ZERO! You fit do am too!</p><div style="background:#fff;border-radius:10px;padding:10px;text-align:left;font-size:14px"><b>📚 LESSON 1: How to make website</b><br>1. Go to github.com, create account<br>2. Create new repo<br>3. Make index.html<br><b>📚 LESSON 2: How to add game</b><br>Copy Empire code, change colors!<br><b>📚 LESSON 3: How to make money</b><br>Add Ads + VIP like Dev did!</div><button onclick="joinClass()" style="background:#000;color:#00FF88;border:none;padding:12px 25px;border-radius:10px;font-weight:bold;margin-top:10px">JOIN FREE CLASS 📱</button></div>'
script='<script>function joinClass(){window.open("https://wa.me/2348132036986?text=Hello%20Dev,%20I%20want%20to%20learn%20code!%20Teach%20me%20to%20build%20Empire!","_blank");}</script>'
if "LEARN CODE" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Learn Added!")
