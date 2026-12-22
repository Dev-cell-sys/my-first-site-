t=open('chat.html').read()
old='<div style="position:fixed;bottom:0;'
new='''<div style="padding:10px;text-align:center">
<button onclick="switchChat('Dan')" style="padding:10px 15px;border-radius:20px;border:none;background:#00a884;color:#fff;font-weight:bold">Dan 💬</button>
<button onclick="switchChat('Group')" style="padding:10px 15px;border-radius:20px;border:none;background:#9b59b6;color:#fff;font-weight:bold">Group 👥</button>
<button onclick="switchChat('Mum')" style="padding:10px 15px;border-radius:20px;border:none;background:#ff9500;font-weight:bold">Mum ❤️</button>
</div>
<div style="text-align:center;padding:5px">
<button onclick="emoji('😂')" style="font-size:22px;background:none;border:none">😂</button>
<button onclick="emoji('🔥')" style="font-size:22px;background:none;border:none">🔥</button>
<button onclick="emoji('❤️')" style="font-size:22px;background:none;border:none">❤️</button>
<button onclick="emoji('😎')" style="font-size:22px;background:none;border:none">😎</button>
<button onclick="emoji('⚽')" style="font-size:22px;background:none;border:none">⚽</button>
<button onclick="emoji('🎮')" style="font-size:22px;background:none;border:none">🎮</button>
</div>
<div style="position:fixed;bottom:0;'''
t=t.replace(old, new, 1)
func='''
function emoji(e){document.getElementById('msg').value+=e;}
function switchChat(who){let c=document.getElementById('chat');if(who==='Group'){c.innerHTML='<div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Alex: Who go play ball today? ⚽</div><div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Sarah: Me! Me! 🙋‍♀️</div><div style="background:#00a884;padding:10px;border-radius:15px;margin:5px 0 5px 40px;text-align:right">Me: I dey come!</div>';}else if(who==='Mum'){c.innerHTML='<div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Mum: Dev, have you eaten? ❤️</div><div style="background:#00a884;padding:10px;border-radius:15px;margin:5px 0 5px 40px;text-align:right">Me: Yes Mum ❤️</div><div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Mum: Good boy 😊</div>';}else{c.innerHTML='<div style="background:#222;padding:10px;border-radius:15px;margin:5px 40px 5px 0">Dan: Yo Dev! Your website mad o 🔥</div><div style="background:#00a884;padding:10px;border-radius:15px;margin:5px 0 5px 40px;text-align:right">Me: I know 😎</div>';}alert('Switched to '+who+' chat ✅');}
</script>'''
t=t.replace('</script>', func, 1)
open('chat.html','w').write(t)
print('Chat features added!')
