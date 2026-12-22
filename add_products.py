t=open('shop.html').read()
new='''<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">👕</div><h3>T-Shirt</h3><p>₦12,000</p><button onclick="add(12000,'T-Shirt')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🎒</div><h3>Bag</h3><p>₦20,000</p><button onclick="add(20000,'Bag')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🕶️</div><h3>Glasses</h3><p>₦10,000</p><button onclick="add(10000,'Glasses')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">💻</div><h3>Laptop</h3><p>₦350,000</p><button onclick="add(350000,'Laptop')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">⚽</div><h3>Football</h3><p>₦9,000</p><button onclick="add(9000,'Football')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">⌨️</div><h3>Keyboard</h3><p>₦22,000</p><button onclick="add(22000,'Keyboard')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
</div>
<br><button onclick="checkout()"'''
t=t.replace('</div>\n<br><button onclick="checkout()"', new, 1)
open('shop.html','w').write(t)
print('6 more added!')
