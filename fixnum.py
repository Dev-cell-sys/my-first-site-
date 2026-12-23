import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
t=t.replace("2340000000000","2348132036986")
p.write_text(t)
print("Number Updated to 08132036986!")
