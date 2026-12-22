t=open('food.html').read()
new='''<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🍜</div><h3>Noodles</h3><p>₦3,000 • 15 mins</p><button onclick="add(3000,'Noodles')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🥩</div><h3>Steak</h3><p>₦12,000 • 35 mins</p><button onclick="add(12000,'Steak')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🍩</div><h3>Donut</h3><p>₦1,500 • 5 mins</p><button onclick="add(1500,'Donut')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🍦</div><h3>Ice Cream</h3><p>₦2,000 • 5 mins</p><button onclick="add(2000,'Ice Cream')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🥘</div><h3>Egusi Soup</h3><p>₦4,500 • 30 mins</p><button onclick="add(4500,'Egusi Soup')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
<div style="background:#2a2a2a;padding:15px;border-radius:20px"><div style="font-size:50px">🍟</div><h3>Fries</h3><p>₦2,800 • 12 mins</p><button onclick="add(2800,'Fries')" style="padding:10px 20px;border-radius:15px;border:none;background:#ff9500;font-weight:bold">ORDER +</button></div>
</div>
<br><button onclick="checkout()"'''
t=t.replace('</div>\n<br><button onclick="checkout()"', new, 1)
open('food.html','w').write(t)
print('6 more foods added! Total 12!')
