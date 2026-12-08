# -*- coding: utf-8 -*-
"""English pages. Professional hospitality terminology; no claims of foreign offices or completed overseas projects."""

INTL_NOTE = ("<div class=\"note\"><strong>Working outside Türkiye.</strong> KADRAN is based in Istanbul and has no branch offices abroad. "
             "For projects in the GCC and other markets we supply design, manufacturing and materials from Türkiye; on-site installation is "
             "delivered with licensed local partners wherever local licensing, work permits or contractor registration require it. "
             "These arrangements are confirmed project by project before contract.</div>")

EN = []
def add(**k): EN.append(k)

add(slug="en/hotel-renovation", tr="otel-renovasyonu", name="Hotel Renovation", img="resort",
    title="Hotel Renovation Company in Türkiye | Design to Handover — KADRAN",
    desc="Integrated hotel renovation and refurbishment: architecture, interior design, custom joinery, procurement and turnkey delivery for hotels and resorts in Türkiye.",
    h1="Hotel Renovation & Refurbishment",
    lead="We renovate hotels and resorts as a single integrated team: design, bespoke manufacturing, procurement and site delivery under one programme — planned around your operation and your season opening.",
    scope=["Condition survey, measured survey and quantities", "Concept and technical design (architecture & interiors)", "Guestroom and suite refurbishment",
           "Bathroom and wet-area renewal", "Lobby, reception and public areas", "Restaurants and bars", "Bespoke FF&E and fixed joinery",
           "Pool decks, pergolas and outdoor areas", "Facade upgrades and timber cladding", "Procurement and logistics", "Phased programme and site management", "Handover and O&M documentation"],
    sections=[
        ("Renovation, refurbishment or restoration?",
         "<p><strong>Refurbishment</strong> typically renews finishes, furniture and fittings. <strong>Renovation</strong> goes deeper, often including services and layout changes. <strong>Restoration</strong> of listed or historic buildings in Türkiye is governed by heritage legislation (Law No. 2863) and requires approval from the regional conservation council; it is delivered with qualified restoration specialists.</p>"),
        ("Working while the hotel stays open",
         "<p>We phase works by floor or block, separate guest and construction routes, schedule noisy activities and control dust. Long-lead items — bespoke furniture, imported finishes, light fittings — are ordered at the start, and a mock-up room is approved before series production.</p>"),
        ("One contract, one point of responsibility",
         "<p>When designers, joinery manufacturers, suppliers and contractors work under separate contracts, interface risk falls on the owner. Our integrated model keeps design, production, procurement and installation under one project management structure, with transparent change control.</p>"),
    ],
    faq=[("How long does a hotel renovation take?", "It depends on room count, depth of scope, phasing and the lead time of bespoke items. After the survey we issue a week-by-week programme working back from your opening date."),
         ("Can you work with our own designer?", "Yes. We can deliver technical design, shop drawings, manufacturing and installation based on your design team's concept, with design responsibility clearly split in the contract."),
         ("Do you work outside Türkiye?", "We supply design, FF&E and timber products for projects abroad. Installation is delivered with licensed local partners where required.")],
    related=["en/hotel-fit-out", "en/hotel-furniture", "en/iroko-decking"])

add(slug="en/hotel-fit-out", tr="otel-ic-mimari", name="Hotel Fit-Out", img="lobby",
    title="Hotel Fit-Out & Hospitality Interior Design | Türkiye — KADRAN",
    desc="Hotel fit-out and hospitality interior design: concept, FF&E specification, bespoke joinery, mock-up rooms and installation for hotels, resorts and restaurants.",
    h1="Hotel Fit-Out & Hospitality Interiors",
    lead="From concept to the last fitting, we deliver hospitality interiors that look right on day one and still perform after years of intensive use — durable materials, maintainable details and joinery engineered for production.",
    scope=["Concept and mood boards", "Typical room layouts", "FF&E schedules and specifications", "Shop drawings and joinery engineering", "Mock-up room",
           "Bespoke fixed and loose furniture", "Lighting and acoustic coordination", "Installation, snagging and handover"],
    sections=[
        ("FF&E and OS&E",
         "<p>FF&E (furniture, fixtures and equipment) covers loose and fixed furniture, light fittings, window treatments and fixed equipment. OS&E (operating supplies and equipment) covers linen, tableware and amenities. We design, specify and manufacture FF&E; OS&E sourcing can be added on request.</p>"),
        ("Designed for operation",
         "<p>Housekeeping time, cleaning chemicals, impact zones, fire classification of finishes and spare-part availability all shape our specifications. Where brand standards apply, we work to the operator's design and technical guidelines and approval process.</p>"),
    ],
    faq=[("Do you follow hotel brand standards?", "Yes. Where an operator's brand standards and technical specifications apply, design and materials are developed to them and submitted through the brand's approval process."),
         ("Why is a mock-up room important?", "It validates materials, dimensions, lighting and installation details before series production, so an error is fixed once instead of in every room."),
         ("Can you deliver only the joinery package?", "Yes. Fixed joinery and loose furniture can be contracted as a separate package.")],
    related=["en/hotel-renovation", "en/hotel-furniture", "en/iroko-decking"])

add(slug="en/hotel-furniture", tr="otel-mobilyalari", name="Hotel Furniture & FF&E", img="workshop",
    title="Hotel Furniture Manufacturer in Türkiye | Bespoke FF&E — KADRAN",
    desc="Bespoke hotel furniture manufactured in Türkiye: guestroom, lobby, restaurant and outdoor FF&E, prototypes, quality control, export packing and installation.",
    h1="Hotel Furniture & FF&E Manufacturing",
    lead="We manufacture bespoke hotel furniture to project drawings and FF&E schedules — from headboard walls and wardrobes to lobby seating and restaurant tables — with prototype approval before series production.",
    scope=["FF&E schedule review", "Shop drawings", "Prototype / sample approval", "Guestroom casegoods: headboards, wardrobes, nightstands, TV and desk units",
           "Lobby and restaurant furniture", "Upholstered items", "Quality control and packing", "Delivery and installation"],
    sections=[
        ("Built for hospitality use",
         "<ul><li>Moisture-appropriate boards and solid-timber frames with reinforced joints</li><li>Abrasion- and scratch-resistant finishes; protected impact edges</li>"
         "<li>Heavy-duty hinges, runners and fixings</li><li>Contract-grade upholstery fabrics meeting fire requirements</li></ul>"),
        ("Supplying projects abroad",
         "<p>For hotel projects outside Türkiye, including Saudi Arabia, the UAE and Qatar, we can manufacture and supply FF&E with export packing and documentation. Customs, logistics and local installation are planned project by project, with licensed local partners where required.</p>"),
    ],
    faq=[("Is there a minimum order quantity?", "No fixed minimum; unit cost falls as quantities per model increase. We also work with boutique hotels."),
         ("What do you need to quote?", "Room types and quantities, item list per room type, drawings or reference images, finish preferences, delivery location and target date. Our quote form accepts drawings and specifications."),
         ("Do you provide samples?", "Yes. Prototype cost and whether it is credited against the order are agreed at quotation stage.")],
    related=["en/hotel-fit-out", "en/hotel-renovation", "en/iroko-decking"])

add(slug="en/iroko-decking", tr="iroko-decking", name="Iroko Decking", img="pooldeck",
    title="Iroko Decking Supply & Installation | Hotels, Pools, Marinas — KADRAN",
    desc="Iroko hardwood decking for hotel pools, terraces and marinas: timber supply, substructure, hidden or screwed fixing, oiling and maintenance programmes.",
    h1="Iroko Decking Supply & Installation",
    lead="Iroko (Milicia excelsa) is a durable West and Central African hardwood widely used for pool decks, terraces, boardwalks and marinas. We supply, detail and install iroko decking, and plan its maintenance.",
    scope=["Survey and quantity take-off", "Board selection (thickness, width, profile)", "Timber, aluminium or adjustable-pedestal substructure",
           "Hidden clip or countersunk A4 stainless screw fixing", "Pool edge and step details", "Protective oiling", "Maintenance programmes"],
    sections=[
        ("Details that decide service life",
         "<table class=\"tbl\"><thead><tr><th>Detail</th><th>Why it matters</th></tr></thead><tbody>"
         "<tr><td>5–8 mm board gaps</td><td>Drainage, movement and cleaning</td></tr><tr><td>Joist spacing matched to board thickness</td><td>Limits deflection and bounce</td></tr>"
         "<tr><td>Ventilated void</td><td>Allows drying, prevents cupping and decay</td></tr><tr><td>A4 (316) stainless fixings near the sea</td><td>Corrosion resistance and no tannin staining</td></tr>"
         "<tr><td>Sealed end grain</td><td>Reduces end checking</td></tr></tbody></table>"),
        ("Legal and traceable timber",
         "<p>We source from suppliers able to document legal origin; certificates such as FSC or PEFC chain of custody are provided where available and requested.</p>"),
    ],
    faq=[("Does iroko turn grey?", "Yes. Untreated iroko weathers to silver-grey; regular oiling maintains its warm tone. Greying does not in itself reduce structural durability."),
         ("Hidden or screwed fixing?", "Hidden clips give a clean surface; screwed fixing makes maintenance and board replacement easier. Around pools, screw heads must be countersunk."),
         ("Can you supply iroko for projects in the Gulf?", "Supply for export projects can be assessed case by case; installation abroad is delivered with licensed local partners where required.")],
    related=["en/hotel-renovation", "en/hotel-furniture", "en/hotel-fit-out"])

EN_PAGES = {e["slug"]: e for e in EN}
