import re
t=open('index.html').read()
# Find all game links
links=re.findall(r'<a[^>]*href="([^"]+\.html)"[^>]*>(.*?)</a>', t)
links=list(dict.fromkeys(links))
print(f"Found {len(links)} games")
# Build clean arranged page
cats={"👑 VS DAN":["rps","coin","tictactoe","lucky"],"🎮 ACTION":["snake","flappy","dino"],"🧩 PUZZLE":["memory"],"🎲 LUCK":["dice"]}
html=open('index.html').read()
# Just add arrange header for now - keep links sorted
for f in links:
    print(f[0])
print("Arrange ready - check list above")
