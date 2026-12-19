print("=== PHISHING DETECTOR ===")
print("Hackers dey send fake link like faceb00k.com to steal password")
link = input("\nPaste link to check (e.g facebook.com): ").lower()
bad_words = ["faceb00k", "g00gle", "free", "win", "verify", "login-secure", "bit.ly", "gift"]
danger = False
if "https" not in link and "http" not in link:
    print("⚠️ No https - e fit be fake")
for word in bad_words:
    if word in link:
        print(f"⚠️ DANGER WORD FOUND: {word}")
        danger = True
if "0" in link or "1" in link.replace("http", ""):
    print("⚠️ Numbers inside name like faceb00k - na fake trick!")
    danger = True
if not danger:
    print("✔ Looks clean, but still shine your eye!")
else:
    print("\n❌ DON'T CLICK! NA PHISHING!")
    print("Real site na facebook.com, no be faceb00k.com")
