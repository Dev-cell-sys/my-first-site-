import pathlib
p = pathlib.Path('index.html')
h = p.read_text()
if 'car-racing' not in h:
    card = '<a href="car-racing.html" style="background:#222;color:#fff;text-decoration:none;border-radius:25px;overflow:hidden;border:1px solid #444;display:block"><img src="https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=400" style="width:100%;height:120px;object-fit:cover;display:block"><div style="padding:16px;font-size:20px;font-weight:bold">Car Racing ▶️</div></a>'
    h = h.replace('</div><div style="margin-top:30px', '</div>' + card + '<div style="margin-top:30px')
    # fallback if that no work
    if 'car-racing' not in h:
        h = h.replace('</div><div', '</div>' + card + '<div', 1)
    p.write_text(h)
    print('Added!')
else:
    print('Already there!')
