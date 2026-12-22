t=open('bank.html').read()
old='<button onclick="save()"'
new='''<button onclick="statement()" style="padding:15px;border-radius:20px;border:none;background:#fff;font-weight:bold;font-size:16px">🧾 STATEMENT</button>
<button onclick="pin()" style="padding:15px;border-radius:20px;border:none;background:#ff2222;color:#fff;font-weight:bold;font-size:16px">🔒 CHANGE PIN</button>
<button onclick="save()"'''
t=t.replace(old, new, 1)
func='''
function statement(){let s='🧾 DEV BANK STATEMENT\\n\\nBalance: ₦'+bal.toLocaleString()+'\\n\\n'+hist.join('\\n');alert(s);}
function pin(){let p=prompt('Enter new 4-digit PIN:');if(!p||p.length!==4){alert('PIN must be 4 digits! 😤');return;}alert('PIN changed to '+p+' ✅\\nNo tell anybody your PIN o! 🔒');}
</script>'''
t=t.replace('</script>', func, 1)
open('bank.html','w').write(t)
print('PIN + Statement added!')
