"""Out-of-office auto-reply: Greg is covering. Terrible mistake."""
import os

LINE = "Away until Monday. Greg is covering for me. I booked this leave to avoid Greg. One of us has made a terrible mistake."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
