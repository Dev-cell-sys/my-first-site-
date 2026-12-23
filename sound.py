import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
s='<script>document.addEventListener("click",()=>{let a=new AudioContext();let o=a.createOscillator();o.type="sine";o.frequency.value=800;o.connect(a.destination);o.start();o.stop(a.currentTime+0.08)});</script>'
if "AudioContext" not in t:
    t=t.replace("</body>",s+"</body>")
    p.write_text(t)
print("Sound Added!")
