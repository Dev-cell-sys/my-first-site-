import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
ad='<div style="background:#111;border:2px dashed #FFD700;border-radius:15px;padding:12px;margin:15px;text-align:center;color:#fff"><p style="font-size:11px;color:#FFD700">✨ ADVERTISEMENT ✨</p><p style="font-weight:bold">🔥 YOUR SHOP HERE! 🔥</p><p style="font-size:13px">Advertise your shop to 100+ Empire Players!<br>Only 500 Naira / Week!</p><a href="https://wa.me/2340000000000?text=Hello%20Dev,%20I%20want%20to%20advertise%20in%20Empire!" style="background:#25D366;color:#fff;padding:8px 15px;border-radius:10px;text-decoration:none;font-weight:bold;display:inline-block">Chat Dev on WhatsApp 📱</a><p style="font-size:11px;margin-top:5px;color:#aaa">Your Ad Go Show Here!</p></div>'
if "ADVERTISEMENT" not in t:
    t=t.replace("</body>",ad+"</body>")
    p.write_text(t)
print("Ads Added!")
