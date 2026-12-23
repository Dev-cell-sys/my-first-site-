import pathlib, json
p=pathlib.Path("index.html")
t=p.read_text()
# Add manifest link + install button
if "manifest.json" not in t:
    t=t.replace("</head>",'<link rel="manifest" href="manifest.json"><meta name="theme-color" content="#FFD700"><meta name="mobile-web-app-capable" content="yes"></head>')
    install='<div style="background:#fff;color:#000;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>📱 DOWNLOAD EMPIRE APP!</h3><p>Install Empire for your phone - Play like real app!</p><button onclick="installApp()" style="background:#000;color:#FFD700;border:none;padding:12px 25px;border-radius:10px;font-weight:bold;font-size:16px">📲 INSTALL APP NOW</button><p style="font-size:12px;color:#666">On Android: Press ⋮ > Add to Home Screen<br>On iPhone: Press Share ⬆️ > Add to Home Screen</p></div>'
    script='<script>let deferred=null;window.addEventListener("beforeinstallprompt",e=>{e.preventDefault();deferred=e;});function installApp(){if(deferred){deferred.prompt();}else{alert("To Install:\\nAndroid: Press ⋮ (3 dots) > Add to Home Screen\\niPhone: Press Share > Add to Home Screen\\nThen Empire go show for your phone like real App! 📱");}}</script>'
    t=t.replace("</body>",install+script+"</body>")
    p.write_text(t)
# Create manifest.json
pathlib.Path("manifest.json").write_text(json.dumps({"name":"Dev Empire","short_name":"Empire","start_url":"./index.html","display":"standalone","background_color":"#000000","theme_color":"#FFD700","icons":[{"src":"https://cdn-icons-png.flaticon.com/512/3135/3135715.png","sizes":"512x512","type":"image/png"}]}))
print("App Ready!")
