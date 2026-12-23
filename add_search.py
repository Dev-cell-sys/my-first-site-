import pathlib, glob
# Add search to homepage
p = pathlib.Path("index.html")
if p.exists():
    t = p.read_text()
    if 'id="appSearch"' not in t:
        search_box = '<div style="text-align:center;margin:15px"><input id="appSearch" onkeyup="searchApps()" placeholder="🔍 Search 101 Games... e.g. game, bank, quran" style="width:90%;max-width:500px;padding:15px;border-radius:25px;border:2px solid #ff6b00;font-size:16px;box-sizing:border-box"><br><br></div><script>function searchApps(){let q=document.getElementById("appSearch").value.toLowerCase();document.querySelectorAll("a").forEach(a=>{let txt=a.innerText.toLowerCase();if(a.href.includes(".html")){a.style.display=txt.includes(q)?"":"none";}});}</script>'
        # Put after body
        if "<body" in t:
            parts = t.split(">",1)
            t = parts[0]+">"+search_box+parts[1] if len(parts)>1 else search_box+t
        else:
            t = search_box+t
        p.write_text(t)
        print("Search added to homepage!")
    else:
        print("Search already there!")
