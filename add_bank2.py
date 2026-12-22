t=open('bank.html').read()
old='<button onclick="save()"'
new='''<button onclick="card()" style="padding:15px;border-radius:20px;border:none;background:#111;color:#fff;border:2px solid #00e5a0;font-weight:bold;font-size:16px">💳 MY CARD</button>
<button onclick="interest()" style="padding:15px;border-radius:20px;border:none;background:#00bfff;font-weight:bold;font-size:16px">📈 INTEREST</button>
<button onclick="save()"'''
t=t.replace(old, new, 1)
func='''
function card(){alert('💳 DEV BANK CARD\\n\\nNumber: 5399 1234 5678 9010\\nName: DEV\\nExpiry: 12/30\\nCVV: 123\\n\\nYour card dey active ✅');}
function interest(){let gain=Math.floor(bal*0.05);bal+=gain;hist.unshift('📈 Interest +₦'+gain.toLocaleString());show();alert('Interest! You gain ₦'+gain.toLocaleString()+' (5%) 📈\\nNew Balance: ₦'+bal.toLocaleString());}
</script>'''
t=t.replace('</script>', func, 1)
open('bank.html','w').write(t)
print('More bank features added!')
