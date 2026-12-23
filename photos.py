import pathlib
p=pathlib.Path("index.html")
t=p.read_text()

# Add photos at top of each game - using free images
photos = {
  "EMPIRE WAR": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=600",
  "EMPIRE LOVE": "https://images.unsplash.com/photo-1516589178581-6cd7833ae3b2?w=600",
  "EMPIRE SPACE": "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=600",
  "EMPIRE PETS": "https://images.unsplash.com/photo-1543466835-00a7907e9de1?w=600",
  "EMPIRE MOVIES": "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=600",
  "EMPIRE WORLD": "https://images.unsplash.com/photo-1521295121783-8a321d551ad2?w=600",
  "EMPIRE 3D": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600",
  "EMPIRE AI": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=600",
  "EMPIRE UNIVERSE": "https://images.unsplash.com/photo-1462331940025-496dfbfc7564?w=600",
  "EMPIRE BANK": "https://images.unsplash.com/photo-1501167786227-4cba60f6d58f?w=600",
  "EMPIRE SPORTS": "https://images.unsplash.com/photo-1579952363873-27f3bade9f55?w=600",
  "EMPIRE MUSIC": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600",
  "EMPIRE SPY": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=600",
  "EMPIRE SCHOOL": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=600",
  "EMPIRE ISLAND": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=600",
  "EMPIRE ALIENS": "https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=600",
  "EMPIRE FOOD": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=600",
}

for title, img in photos.items():
    if title in t:
        # Add image after the title, if not already there
        marker = f'<img src="{img}"'
        if marker not in t:
            # Find the <h3> with title and add image after it
            t = t.replace(f">{title}", f">{title}", 1)
            # Simpler: insert image before the div's h3
            t = t.replace(f"<h3>{title}", f'<img src="{img}" style="width:100%;height:150px;object-fit:cover;border-radius:12px;margin-bottom:10px"><h3>{title}', 1)
            # Also try h2 / h3 variations
            t = t.replace(f"<h3>🎬 {title}", f'<img src="{img}" style="width:100%;height:150px;object-fit:cover;border-radius:12px;margin-bottom:10px"><h3>🎬 {title}', 1)

p.write_text(t)
print("Photos Added for all games!")
