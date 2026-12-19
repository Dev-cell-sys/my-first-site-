msg = input("Paste the suspicious message: ").lower()
scam_words = ["win", "lottery", "urgent", "account go block", "verify now", "click link", "free money", "send money", "new number", "otp", "pin"]
found = []
for w in scam_words:
    if w in msg:
        found.append(w)
print("\n--- RESULT ---")
if found:
    print(f"❌ SCAM ALERT! Found danger words: {found}")
    print("DO NOT click link, DO NOT send OTP / PIN to anybody!")
    print("Real bank / WhatsApp NEVER go ask for your OTP!")
else:
    print("✔ Looks clean, but still shine eye!")
    print("If person ask for money / OTP, call them for old number to confirm.")
