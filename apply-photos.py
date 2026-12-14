from pathlib import Path
import shutil
import re

root = Path(".")
img_dir = root / "images"

# Original photos, excluding generated aliases
photos = sorted(
    p for p in img_dir.iterdir()
    if p.is_file()
    and p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    and not re.fullmatch(r"photo-\d+\.\w+", p.name, re.I)
)

if len(photos) != 23:
    raise SystemExit(f"Expected 23 original photos, found {len(photos)}. No changes made.")

# Create web-friendly copies
aliases = []
for i, photo in enumerate(photos, 1):
    name = f"photo-{i:02d}{photo.suffix.lower()}"
    shutil.copy2(photo, img_dir / name)
    aliases.append(name)

# Replace old stock image references in all HTML and CSS
old_names = [
    "bread.jpg", "flour-bowl.jpg", "flour2.jpg",
    "grains1.jpg", "indian-sweets.jpg", "mill.jpg",
    "sweets.jpg", "wheat-field.jpg", "wheat-grains.jpg",
    "wheat1.jpg", "wheat2.jpg"
]

files = list(root.glob("*.html")) + list((root / "css").rglob("*.css"))

for file in files:
    content = file.read_text(encoding="utf-8")
    for i, old in enumerate(old_names):
        new = aliases[i % len(aliases)]
        content = content.replace(old, new)
    file.write_text(content, encoding="utf-8")

# Build Gallery with all 23 original photos
gallery = root / "gallery.html"
content = gallery.read_text(encoding="utf-8")

start = content.find('<div class="gallery-grid">')
if start == -1:
    raise SystemExit("Gallery grid not found. Other changes may have been applied.")

end_marker = '</div>\n    </div>\n  </section>'
end = content.find(end_marker, start)

if end == -1:
    raise SystemExit("Gallery ending not found. Check gallery.html manually.")

cards = []
for i, name in enumerate(aliases, 1):
    cards.append(f'''        <div class="gallery-item">
          <img src="images/{name}" alt="MH BRAND Angoori Atta product photo {i}" loading="lazy">
          <div class="gallery-overlay"><span>MH BRAND Angoori Atta {i:02d}</span></div>
        </div>''')

content = content[:start] + '<div class="gallery-grid">\n' + '\n'.join(cards) + '\n      ' + content[end:]
content = content.replace(
    "Replace these stock images with your own product, packaging and facility photos for the final version.",
    "Real product photographs of MH BRAND Angoori Atta."
)

gallery.write_text(content, encoding="utf-8")

print("SUCCESS: 23 original photos prepared.")
print("Gallery updated with all 23 photos.")
print("Old stock-image references replaced in HTML and CSS.")
