t=open('shop.html').read()
new='''<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🧥</div><h3>Hoodie</h3><p>₦18,000</p><button onclick="add(18000,'Hoodie')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🎧</div><h3>Earbuds</h3><p>₦14,000</p><button onclick="add(14000,'Earbuds')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🖱️</div><h3>Mouse</h3><p>₦7,500</p><button onclick="add(7500,'Mouse')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">📷</div><h3>Camera</h3><p>₦180,000</p><button onclick="add(180000,'Camera')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🚲</div><h3>Bicycle</h3><p>₦95,000</p><button onclick="add(95000,'Bicycle')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🧴</div><h3>Perfume</h3><p>₦16,000</p><button onclick="add(16000,'Perfume')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
</div>
<br><button onclick="checkout()"'''
t=t.replace('</div>\n<br><button onclick="checkout()"', new, 1)
open('shop.html','w').write(t)
print('6 more added! Total 18!')
