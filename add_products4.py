t=open('shop.html').read()
new='''<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">👔</div><h3>Shirt</h3><p>₦15,500</p><button onclick="add(15500,'Shirt')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🥾</div><h3>Boots</h3><p>₦38,000</p><button onclick="add(38000,'Boots')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🔊</div><h3>Speaker</h3><p>₦32,000</p><button onclick="add(32000,'Speaker')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">⌚</div><h3>Smart Watch</h3><p>₦55,000</p><button onclick="add(55000,'Smart Watch')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🎸</div><h3>Guitar</h3><p>₦72,000</p><button onclick="add(72000,'Guitar')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🧸</div><h3>Teddy Bear</h3><p>₦9,500</p><button onclick="add(9500,'Teddy Bear')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
</div>
<br><button onclick="checkout()"'''
t=t.replace('</div>\n<br><button onclick="checkout()"', new, 1)
open('shop.html','w').write(t)
print('6 more added! Total 30!')
