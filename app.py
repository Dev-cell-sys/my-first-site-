import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#000;color:#fff;border:2px solid #FFD700;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>📱 EMPIRE APP - INSTALL NOW!</h3><p>Make Empire like real App on your phone!</p><button onclick="installApp()" style="background:#FFD700;color:#000;border:none;padding:12px 25px;border-radius:10px;font-weight:bold;font-size:16px">📲 INSTALL EMPIRE APP</button><p id="appMsg" style="font-weight:bold;margin-top:10px;color:#00FF00"></p><p style="font-size:12px;color:#aaa">Android: Menu (3 dots) → Add to Home Screen<br>iPhone: Share → Add to Home Screen</p></div>'
script='<script>function installApp(){document.getElementById("appMsg").textContent="Follow this: Menu (3 dots) → Add to Home Screen → Empire App go show for your phone like WhatsApp! 📱👑";alert("📱 HOW TO INSTALL:\\n\\nANDROID: Press 3 dots (top right) → Add to Home Screen → Install\\n\\nIPHONE: Press Share button → Add to Home Screen\\n\\nEmpire go be real App! 👑");}</script>'
if "EMPIRE APP" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("App Added!")
# Make PWA Manifest
pathlib.Path("manifest.json").write_text(\'{"name":"Dev Empire","short_name":"Empire","display":"standalone","background_color":"#000","theme_color":"#FFD700","start_url":"."}\')
print("Manifest Done!")
