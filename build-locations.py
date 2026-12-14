import json
from pathlib import Path
from html import escape

root = Path(".")
data = json.loads((root / "data/india-states-districts.json").read_text(encoding="utf-8"))
photos = sorted((root / "images").glob("photo-*"))

if len(photos) != 23:
    raise SystemExit(f"23 photos expected, found {len(photos)}. No changes made.")

phone = "917042739754"
photo_html = []

for i, photo in enumerate(photos, 1):
    name = escape(photo.name)
    message = f"Namaste MH BRAND, mujhe Angoori Atta ke baare mein jankari chahiye. Photo {i}"
    wa = f"https://wa.me/{phone}?text=" + __import__("urllib.parse").parse.quote(message)
    photo_html.append(f"""
      <article class="photo-card">
        <img src="images/{name}" alt="MH BRAND Angoori Atta product photo {i}" loading="lazy">
        <div class="photo-actions">
          <a class="call" href="tel:+{phone}">Call Now</a>
          <a class="wa" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
        </div>
      </article>""")

state_html = []
total = 0

for state in data:
    state_name = escape(state["name"])
    districts = state.get("districts", [])
    total += len(districts)
    cards = []

    for district in districts:
        district_name = escape(district["name"])
        search_text = escape((state["name"] + " " + district["name"]).lower())
        cards.append(f"""
          <article class="place-card" data-search="{search_text}">
            <h4>{district_name}</h4>
            <p>MH BRAND Angoori Atta, Samnak Atta aur Doda Barfi ke liye wholesale enquiry. {district_name}, {state_name}, India mein transport availability aur delivery details phone ya WhatsApp par confirm karein.</p>
            <a href="tel:+{phone}">Call</a>
            <a href="https://wa.me/{phone}?text=Namaste%20MH%20BRAND%2C%20mujhe%20{__import__('urllib.parse').parse.quote(district['name'])}%2C%20{__import__('urllib.parse').parse.quote(state['name'])}%20mein%20Angoori%20Atta%20chahiye." target="_blank" rel="noopener">WhatsApp</a>
          </article>""")

    state_html.append(f"""
      <section class="state-block" data-state="{state_name.lower()}">
        <h3>{state_name} <small>({len(districts)} districts)</small></h3>
        <div class="place-grid">
          {''.join(cards)}
        </div>
      </section>""")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>All India Angoori Atta Supplier | MH BRAND Samnak Atta Wholesale</title>
<meta name="description" content="MH BRAND supplies premium Angoori Atta, Samnak Atta and Doda Barfi Atta across India. Wholesale enquiries from all states and districts. Call or WhatsApp 7042739754.">
<meta name="keywords" content="Angoori Atta supplier India, Samnak Atta wholesale, Doda Barfi Atta, Angoori Atta near me, Angoori Atta Delhi, Angoori Atta Chandigarh, wholesale atta supplier">
<link rel="canonical" href="https://mh-brand-website.netlify.app/locations.html">
<meta name="robots" content="index,follow">
<link rel="stylesheet" href="css/style.css">
<style>
.location-intro{{max-width:1100px;margin:30px auto;padding:0 16px;text-align:center}}
.photo-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:14px}}
.photo-card{{background:#171717;border:1px solid #b28a42;border-radius:12px;overflow:hidden}}
.photo-card img{{width:100%;height:155px;object-fit:cover;display:block}}
.photo-actions{{display:flex;gap:6px;padding:9px}}
.photo-actions a,.place-card a{{flex:1;text-align:center;padding:9px 5px;border-radius:7px;text-decoration:none;font-weight:bold;font-size:13px}}
.call{{background:#b58a3b;color:#111}} .wa{{background:#168c4b;color:white}}
.search-wrap{{max-width:700px;margin:25px auto;padding:0 16px}}
#locationSearch{{width:100%;padding:15px;border:2px solid #b58a3b;border-radius:10px;font-size:16px}}
.state-block{{max-width:1150px;margin:25px auto;padding:0 16px}}
.state-block h3{{color:#d4ad62;border-bottom:1px solid #98743b;padding-bottom:10px}}
.state-block h3 small{{font-size:13px;color:#aaa}}
.place-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}}
.place-card{{background:#191919;color:#eee;border:1px solid #494034;border-radius:10px;padding:14px}}
.place-card h4{{margin:0 0 8px;color:#e0bd78}}
.place-card p{{font-size:13px;line-height:1.6;color:#ccc}}
.place-card a{{display:inline-block;background:#b58a3b;color:#111;margin:3px 2px 0 0;padding:8px 12px}}
#resultCount{{text-align:center;color:#d7b66e}}
.faq{{max-width:950px;margin:35px auto;padding:20px;line-height:1.7}}
@media(max-width:500px){{.photo-grid{{grid-template-columns:repeat(2,1fr)}}.photo-card img{{height:135px}}}}
</style>
<script type="application/ld+json">
{{
 "@context":"https://schema.org",
 "@type":"Organization",
 "name":"MH BRAND Angoori Atta Supplier",
 "url":"https://mh-brand-website.netlify.app/",
 "telephone":"+91-7042739754",
 "areaServed":{{"@type":"Country","name":"India"}},
 "description":"Wholesale supplier of Angoori Atta and Samnak Atta with transport enquiries across India."
}}
</script>
</head>
<body>
<header class="site-header">
 <div class="header-inner">
  <a href="index.html" class="logo"><div class="logo-icon">MH</div><div class="logo-text"><strong>MH BRAND</strong><span>Angoori Atta</span></div></a>
  <button class="nav-toggle" aria-label="Menu">☰</button>
  <nav class="main-nav"><ul>
   <li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li>
   <li><a href="products.html">Products</a></li><li><a href="order.html">Order</a></li>
   <li><a href="bulk-order.html">Bulk</a></li><li><a href="gallery.html">Gallery</a></li>
   <li><a href="locations.html" class="active">Areas</a></li><li><a href="contact.html">Contact</a></li>
   <li><a href="quick-order.html" class="nav-cta">Quick Order</a></li>
  </ul></nav>
 </div>
</header>

<section class="page-hero">
 <div class="breadcrumb"><a href="index.html">Home</a> / India Supply Locations</div>
 <h1>MH BRAND Angoori Atta – All India Supply</h1>
 <p>Premium Angoori Atta and Samnak Atta for halwais, sweet shops and bulk buyers across India.</p>
</section>

<main>
<section class="location-intro">
 <h2>Our Real Product Photos</h2>
 <p>Product photographs of MH BRAND Angoori Atta. Call or WhatsApp for wholesale rates, samples and transport details.</p>
 <div class="photo-grid">{''.join(photo_html)}</div>
</section>

<section class="location-intro">
 <h2>Find Angoori Atta Supply in Your State or District</h2>
 <p>We accept enquiries from all Indian states and union territories. Delivery is arranged through transport; availability, freight and delivery time are confirmed for each order.</p>
</section>

<div class="search-wrap">
 <input id="locationSearch" type="search" placeholder="Search state or district – e.g. Chandigarh, Hisar, Jaipur..." aria-label="Search state or district">
 <p id="resultCount">Showing {total} district locations across {len(data)} states and union territories.</p>
</div>

<div id="statesDirectory">
 {''.join(state_html)}
</div>

<section class="faq">
 <h2>Frequently Asked Questions</h2>
 <h3>Do you supply Angoori Atta across India?</h3>
 <p>Yes. MH BRAND accepts wholesale enquiries from across India. Transport options, freight and delivery timelines are confirmed according to the destination and order quantity.</p>
 <h3>How can I order Samnak Atta or Doda Barfi Atta?</h3>
 <p>Call 7042739754 or WhatsApp your city, required quantity and delivery pin code for a quotation.</p>
 <h3>Can sweet shops and halwais order in bulk?</h3>
 <p>Yes. Sweet shops, halwais, food manufacturers and wholesalers can contact MH BRAND for bulk order enquiries.</p>
 <p><a href="tel:+{phone}">Call MH BRAND: 7042739754</a></p>
</section>
</main>

<footer class="site-footer">
 <div class="footer-grid">
  <div class="footer-brand"><div class="logo"><div class="logo-icon">MH</div><div class="logo-text"><strong>MH BRAND</strong><span>Angoori Atta</span></div></div></div>
  <div class="footer-col footer-contact"><h4>Contact</h4><p>📞 +91 70427 39754</p><p>All India transport enquiries</p></div>
 </div>
 <div class="footer-bottom"><p>© 2026 MH BRAND</p></div>
</footer>
<a href="https://wa.me/{phone}" class="whatsapp-float" target="_blank" rel="noopener">💬</a>
<script src="js/main.js"></script>
<script>
const search = document.getElementById('locationSearch');
const cards = [...document.querySelectorAll('.place-card')];
const sections = [...document.querySelectorAll('.state-block')];
const count = document.getElementById('resultCount');
search.addEventListener('input', () => {{
 const q = search.value.trim().toLowerCase();
 let visible = 0;
 sections.forEach(section => {{
   let sectionVisible = 0;
   section.querySelectorAll('.place-card').forEach(card => {{
     const show = card.dataset.search.includes(q);
     card.hidden = !show;
     if(show) {{ visible++; sectionVisible++; }}
   }});
   section.hidden = sectionVisible === 0;
 }});
 count.textContent = 'Found ' + visible + ' district locations.';
}});
</script>
</body>
</html>
"""

(root / "locations.html").write_text(html, encoding="utf-8")
print("SUCCESS: locations.html created.")
print("Photos with Call + WhatsApp:", len(photos))
print("States and Union Territories:", len(data))
print("District directory entries:", total)
print("Backup preserved: locations-backup.html")
