import glob
sound = """<script>
document.addEventListener('click',function(){try{let a=new (window.AudioContext||window.webkitAudioContext)();let o=a.createOscillator();o.frequency.value=600;o.connect(a.destination);o.start();o.stop(a.currentTime+0.1);}catch(e){}});
</script>
</body>"""
for f in glob.glob("*.html"):
    t=open(f).read()
    if "AudioContext" not in t:
        t=t.replace("</body>",sound)
        open(f,"w").write(t)
        print("Sound added:",f)
print("DONE ALL!")
