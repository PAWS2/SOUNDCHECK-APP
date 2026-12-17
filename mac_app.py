"""Double-click starter: asks the questions, then runs Sound Check."""
import sys

models = ("XR12", "XR16", "XR18", "X18", "MR12", "MR18")
ip = input("Mixer IP address (or press Return for demo): ").strip() or "demo"
model = ""
while model not in models:
    model = input(f"Mixer model {', '.join(models)}: ").strip().upper()
phone = input("Use an iPhone or iPad too? (y/n): ").strip().lower() == "y"
sys.argv = ["soundcheck", ip, model] + (["--lan"] if phone else [])
if phone: print("Your iPhone or iPad must be on the same Wi-Fi as this Mac. Open the longer address below in Safari.")
print("Keep this window open. Close it to quit.")
import soundcheck
