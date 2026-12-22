t=open('taxi.html').read()
new='''<button onclick="book('Bus',300)" style="padding:15px;border-radius:15px;border:none;background:#3498db;color:#fff;font-weight:bold">🚌 Bus<br>₦300</button>
<button onclick="book('Truck',5000)" style="padding:15px;border-radius:15px;border:none;background:#8e44ad;color:#fff;font-weight:bold">🚚 Truck<br>₦5,000</button>
<button onclick="book('Luxury',8000)" style="padding:15px;border-radius:15px;border:none;background:gold;font-weight:bold">👑 Luxury<br>₦8,000</button>
<button onclick="book('Bicycle',200)" style="padding:15px;border-radius:15px;border:none;background:#2ecc71;color:#fff;font-weight:bold">🚲 Bicycle<br>₦200</button>
</div>
<br><p id="msg"'''
t=t.replace('</div>\n<br><p id="msg"', new, 1)
open('taxi.html','w').write(t)
print('4 more rides! Total 8!')
