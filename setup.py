import os
import subprocess
import sys

base_dir = r"C:\Users\SHRUTI\.gemini\antigravity\scratch\uk_music_analytics"
dirs = ["data", "src", "views"]

for d in dirs:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)

subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=base_dir)

# Now download using gdown
import gdown
url = "https://drive.google.com/uc?id=1_kNohtiTO1GtqHgw6skDgsAtfn_A8uyW"
output = os.path.join(base_dir, "data", "uk_top50_playlist.csv")
gdown.download(url, output, quiet=False)
