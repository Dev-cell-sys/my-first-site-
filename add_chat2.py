t=open('chat.html').read()
old='<div style="padding:10px;text-align:center">'
new='''<div style="padding:10px;text-align:center"><button onclick="status()" style="padding:10px 15px;border-radius:20px;border:none;background:#ffcc00;font-weight:bold">📸 STATUS</button> <button onclick="voice()" style="padding:10px 15px;border-radius:20px;border:none;background:#00bfff;color:#fff;font-weight:bold">🎤 VOICE NOTE</button> <button onclick="call()" style="padding:10px 15px;border-radius:20px;border:none;background:#00e5a0;font-weight:bold">📞 CALL DAN</button></div>
<div style="padding:10px;text-align:center">'''
t=t.replace(old, new, 1)
func='''
function status(){alert('📸 STATUS\\n\\nDan: 🔥 New game loading...\\nSarah: ❤️ Happy day!\\nAlex: ⚽ Ball today by 4pm\\nYou: 😎 Developer life');}
function voice(){let c=document.getElementById('chat');c.innerHTML+='<div style="background:#00a884;padding:10px;border-radius:15px;margin:5px 0 5px 40px;text-align:right">Me: 🎤 Voice Note (0:05) ▶️</div>';setTimeout(()=>{c.innerHTML+='<div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Dan: 🎤 Voice Note (0:03) ▶️ - Lol I hear you 😂</div>';},1000);}
function call(){alert('📞 Calling Dan...\\n\\nRinging... 📞\\nDan: Hello Dev! Wetin happen? 😎');}
</script>'''
t=t.replace('</script>', func, 1)
open('chat.html','w').write(t)
print('Status + Voice added!')
