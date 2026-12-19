import time
print("=== BRUTE FORCE DEMO - Your Own PIN ===")
pin = input("Set a 2-digit PIN (e.g 47): ")
print("Hacker phone dey try all PIN from 00 to 99...")
start = time.time()
tries = 0
for guess in range(100):
    tries += 1
    if f"{guess:02d}" == pin:
        print(f"\nHACKED! Your PIN na {pin}")
        print(f"Hacker try only {tries} times in {time.time()-start:.2f} seconds!")
        break
print("\nNa why 2-digit PIN no safe. Use 6-digit + 2FA like you don do!")
