t=open('index.html').read()
a=t.find('Password Generator')
b=t.find('Password Generator',a+1)
start=t.rfind('<div',0,b)
end=t.find('</div>',b)+6
t=t[:start]+t[end:]
open('index.html','w').write(t)
print("FIXED")
