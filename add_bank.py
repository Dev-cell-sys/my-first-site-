t=open('bank.html').read()
# Add new buttons after SAVE button
old='<button onclick="save()"'
new='''<button onclick="loan()" style="padding:15px;border-radius:20px;border:none;background:#00e5a0;font-weight:bold;font-size:16px">💰 LOAN</button>
<button onclick="bill()" style="padding:15px;border-radius:20px;border:none;background:#ff9500;font-weight:bold;font-size:16px">💡 PAY BILL</button>
<button onclick="save()"'''
t=t.replace(old, new, 1)
# Add functions before </script>
func='''
function loan(){let amt=prompt('How much loan you want? (max ₦100,000)');amt=parseInt(amt);if(!amt||amt>100000){alert('Max loan is ₦100,000 😤');return;}bal+=amt;hist.unshift('💰 Loan taken ₦'+amt.toLocaleString());show();alert('Loan ₦'+amt.toLocaleString()+' approved! ✅ Pay back later o! 😂');}
function bill(){let type=prompt('Which bill? NEPA, DSTV, Water');let amt=prompt('How much?');amt=parseInt(amt);if(!amt||amt>bal){alert('Not enough money!');return;}bal-=amt;hist.unshift('💡 Paid '+type+' Bill ₦'+amt.toLocaleString());show();alert('Paid '+type+' Bill ₦'+amt.toLocaleString()+' ✅');}
</script>'''
t=t.replace('</script>', func, 1)
open('bank.html','w').write(t)
print('Bank features added!')
