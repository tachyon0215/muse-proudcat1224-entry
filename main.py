import os, shutil
os.makedirs("/output", exist_ok=True)
shutil.copy(os.path.join(os.path.dirname(__file__), "entry.jpg"), "/output/entry.png")
print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")
