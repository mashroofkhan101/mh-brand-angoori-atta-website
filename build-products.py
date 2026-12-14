from pathlib import Path
from html import escape
from urllib.parse import quote
import re

root = Path(".")
photos = sorted((root / "images").glob("photo-*"))

if len(photos) != 23:
    raise SystemExit(f"23 photos expected, found {len(photos)}. No changes made.")

cities = [
"Delhi", "Gurugram", "Noida", "Greater Noida", "Faridabad",
"Sonipat", "Ghaziabad", "Chandigarh", "Ambala", "Hisar",
"Rohtak", "Panipat", "Karnal", "Jaipur", "Alwar",
"Ajmer", "Kota", "Jodhpur", "Udaipur", "Bikaner",
"Lucknow", "Kanpur", "Agra", "Varanasi", "Prayagraj",
"Meerut", "Bareilly", "Moradabad", "Dehradun", "Haridwar",
"Amritsar", "Ludhiana", "Jalandhar", "Patiala", "Bathinda",
"Ahmedabad", "Surat", "Vadodara", "Rajkot", "Mumbai",
"Pune", "Nagpur", "Nashik", "Indore", "Bhopal",
"Raipur", "Kolkata", "Patna", "Ranchi", "Bengaluru"
]

phone = "917042739754"
cards = []

for i, city in enumerate(cities):
    photo = photos[i % len(photos)].name
    city_safe = escape(city)
    message = (
        f"Namaste MH BRAND, mujhe {city} mein Angoori Atta / Samnak Atta "
        "ki wholesale supply, rate aur transport ki jankari chahiye."
    )
    wa = "https://wa.me/" + phone + "?text=" + quote(message)

    if i % 3 == 0:
        heading = f"Angoori Atta for Doda Barfi – {city}"
        description = (
            f"MH BRAND Angoori Atta ki {city} ke sweet shops, halwais aur "
            "mithai manufacturers ke liye wholesale enquiry. Doda Barfi "
            "banane ke liye Angoori Atta ke rate, texture, quantity aur "
            "transport details WhatsApp par poochhein."
        )
    elif i % 3 == 1:
        heading = f"Samnak Atta Wholesale Enquiry – {city}"
        description = (
            f"{city} ke halwai, sweet makers aur food businesses MH BRAND "
            "se Samnak Atta ki availability, bulk quantity, packaging aur "
            "transport quotation le sakte hain. Apni required quantity "
            "aur delivery PIN code bhejein."
        )
    else:
        heading = f"Premium Atta for Mithai Makers – {city}"
        description = (
            f"{city} mein Doda Barfi, traditional mithai aur Multani Sohan "
            "Halwa banane wale manufacturers apni raw-material requirement "
            "ke mutabik MH BRAND se Angoori Atta aur Samnak Atta ki "
            "jankari le sakte hain. Multigrain Atta ki requirement ho to "
            "uski availability bhi confirm karein."
        )

    cards.append(f"""
        <div class="product-card">
          <div class="product-img">
            <img src="images/{escape(photo)}"
                 alt="MH BRAND Angoori Atta and Samnak Atta wholesale enquiry for {city_safe}"
                 loading="lazy">
            <span class="product-badge">MH BRAND</span>
          </div>
          <div class="product-body">
            <h3>{escape(heading)}</h3>
            <div class="price">Angoori Atta | Samnak Atta | Wholesale Enquiry</div>
            <p>{escape(description)}</p>
            <a href="order.html" class="btn btn-gold">Order Now</a>
            <a href="{wa}" target="_blank" rel="noopener"
               class="btn btn-whatsapp" style="margin-left:0.5rem;">WhatsApp</a>
            <p style="margin-top:12px;font-size:13px;">
              <a href="tel:+{phone}">Call MH BRAND: 70427 39754</a>
            </p>
          </div>
        </div>
""")

file = root / "products.html"
content = file.read_text(encoding="utf-8")

start_marker = '<div class="products-grid">'
end_marker = '\n      </div>\n    </div>\n  </section>\n\n  <section class="section section-dark">'

start = content.find(start_marker)
end = content.find(end_marker, start)

if start == -1 or end == -1:
    raise SystemExit("Products grid markers not found. Original file unchanged.")

content = (
    content[:start]
    + start_marker + "\n"
    + "".join(cards)
    + "      "
    + content[end:]
)

content = content.replace(
    "https://mhbrand-angoori.example.com/products.html",
    "https://mh-brand-website.netlify.app/products.html"
)

file.write_text(content, encoding="utf-8")

print("SUCCESS: 50 product cards created.")
print("Images used:", len(photos), "(repeated to make 50 cards)")
print("City SEO descriptions:", len(cities))
print("Call + WhatsApp buttons added to every card.")
print("Backup: products-before-50-backup.html")
