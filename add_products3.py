t=open('shop.html').read()
new='''<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">👖</div><h3>Jeans</h3><p>₦19,000</p><button onclick="add(19000,'Jeans')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🖥️</div><h3>Monitor</h3><p>₦85,000</p><button onclick="add(85000,'Monitor')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🔋</div><h3>Power Bank</h3><p>₦13,500</p><button onclick="add(13500,'Power Bank')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🏀</div><h3>Basketball</h3><p>₦11,000</p><button onclick="add(11000,'Basketball')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🕹️</div><h3>Joystick</h3><p>₦27,000</p><button onclick="add(27000,'Joystick')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">💍</div><h3>Ring</h3><p>₦45,000</p><button onclick="add(45000,'Ring')" style="padding:10px 20px;border-radius:15px;border:none;background:#00e5a0;font-weight:bold">ADD +</button></div>
</div>
<br><button onclick="checkout()"'''
t=t.replace('</div>\n<br><button onclick="checkout()"', new, 1)
open('shop.html','w').write(t)
print('6 more added! Total 24!')
