"""All site copy lives here. Edit text, services and cities in this file, then run build.py."""

BRAND = "Hesperia Handyman"
LOGO_MARK = "HH"
LOGO_A, LOGO_B = "Hesperia", "Handyman"
PHONE = "(760) 421-5177"
PHONE_TEL = "+17604215177"
EMAIL = "admin@hesperiahandyman.com"
STREET = "15885 Main St. #175"
# Quote forms are sent by FormSubmit (formsubmit.co) to this address. The first submission sends an
# activation email; after activating, you can swap in the random alias FormSubmit provides to hide the address.
FORM_EMAIL = "admin@hesperiahandyman.com"
HOURS = "Mon–Sat 7:00am–6:00pm"
HOURS_SCHEMA = ["Mo-Sa 07:00-18:00"]
CITY, STATE, ZIP = "Hesperia", "CA", "92345"
HOME_ZIPS = "92340, 92344, 92345"
GEO = (34.4264, -117.3009)
REGION = "the Victor Valley and High Desert"
COUNTY = "San Bernardino County"

# Pexels photo IDs (free to use, hotlinked from images.pexels.com)
IMG = {
    "hero": (4792525, "Handyman hammering a nail into a wall during a home repair"),
    "ladder": (17063686, "Handyman wearing a tool belt standing on a ladder"),
    "drill": (5691663, "Handyman holding a power drill during a home renovation"),
    "window": (5691544, "Handyman drilling a window frame inside a house"),
    "paint": (31544574, "Painter working on an exterior wall"),
    "toolbox": (7640990, "Open toolbox with hand tools and a light bulb"),
    "light": (38524262, "Handyman installing an outdoor light fixture under a roof"),
    "belt": (8447885, "Close-up of a handyman tool belt"),
    "reno": (5767799, "Handyman on a ladder during an apartment renovation"),
    "repair": (5767926, "Repairman using a cordless drill inside a home"),
}

SERVICES = [
    {
        "slug": "drywall-repair",
        "name": "Drywall Repair",
        "short": "Holes, cracks, water stains and door-knob dents patched and textured to match.",
        "kw": "drywall repair in Hesperia, CA",
        "title": "Drywall Repair Hesperia CA | Holes, Cracks & Texture Matching",
        "meta": "Holes, cracks or water-damaged drywall? Hesperia Handyman patches, textures and paints drywall so the repair disappears. Call (760) 421-5177 for a free quote.",
        "img": "repair",
        "intro": [
            "A hole from a door knob, a crack over a doorway or a stain from an old leak makes a whole room look neglected. We cut out damaged drywall, patch or replace the section, tape and mud the seams, and match your existing texture so the repair blends in.",
            "High Desert homes see big temperature swings and the occasional settling crack. We fix the damage and let you know if a crack looks like a sign of something bigger, so you're not patching the same spot every year.",
        ],
        "signs": ["Holes from door knobs, furniture or wall anchors", "Cracks above doors and windows", "Water stains or soft spots after a leak", "Nail pops and loose tape seams", "Damaged corners and corner bead", "Old patches that don't match the texture"],
        "includes": ["Small and large hole patching", "Drywall section replacement", "Tape, mud and sanding", "Orange peel, knockdown and smooth texture matching", "Primer and touch-up paint", "Clean-up and debris removal"],
        "faqs": [
            ("Can you match my wall texture?", "Yes. We match the common textures used in Hesperia homes, including orange peel, knockdown and smooth finishes."),
            ("Will I see where the patch was?", "Our goal is a repair you can't find. We feather the mud, match the texture and prime it so it takes paint evenly."),
            ("Do you fix the leak too?", "We can handle many small plumbing fixes. If the leak needs a licensed plumber, we'll tell you before we patch the wall."),
        ],
    },
    {
        "slug": "interior-exterior-painting",
        "name": "Interior & Exterior Painting",
        "short": "Rooms, trim, doors, fences and touch-ups with careful prep and clean lines.",
        "kw": "handyman painting in Hesperia, CA",
        "title": "Handyman Painting Hesperia CA | Interior & Exterior Painting",
        "meta": "Need a room, trim, doors or a fence painted? Hesperia Handyman handles interior and exterior painting with careful prep. Call (760) 421-5177 for a quote.",
        "img": "paint",
        "intro": [
            "Fresh paint is one of the fastest ways to make a home feel new again. We paint single rooms, accent walls, ceilings, trim, doors and cabinets, and we handle exterior touch-ups, fences, gates and eaves.",
            "The High Desert sun is hard on exterior paint. We prep properly, scraping, patching and priming where needed, and use paint made for strong UV and dry heat so the finish lasts longer.",
        ],
        "signs": ["Faded or chalky exterior paint", "Scuffed walls and marked-up trim", "Peeling paint on doors, eaves or fascia", "Getting a home ready to sell or rent", "Moving into a new place", "Patched walls that need finishing"],
        "includes": ["Wall and ceiling painting", "Trim, baseboard and door painting", "Cabinet painting", "Fence, gate and eave painting", "Surface prep, patching and priming", "Furniture and floor protection"],
        "faqs": [
            ("Do you paint whole houses?", "We focus on rooms, touch-ups, trim, doors, fences and smaller exterior areas. For full-house repaints we'll give you an honest recommendation."),
            ("Do I need to buy the paint?", "We can supply the paint or use colors you've already picked out. Either way, we'll confirm quantities before we start."),
            ("How long does it take to paint a room?", "Most standard bedrooms take about a day including prep, depending on repairs and the number of coats."),
        ],
    },
    {
        "slug": "door-window-repair",
        "name": "Door & Window Repair",
        "short": "Sticking doors, broken hardware, screens and weatherstripping fixed fast.",
        "kw": "door and window repair in Hesperia, CA",
        "title": "Door & Window Repair Hesperia CA | Handyman Service",
        "meta": "Sticking doors, broken locks, torn screens or drafty windows? Hesperia Handyman repairs and adjusts doors and windows. Call (760) 421-5177.",
        "img": "window",
        "intro": [
            "Doors that stick, rub or won't latch are more than annoying; they let in dust, heat and cold. We adjust and rehang doors, replace hinges, locks and handles, and install new interior and exterior doors.",
            "High Desert wind and dust are tough on windows and screens. We replace weatherstripping, repair or replace screens, fix sliding door tracks and rollers, and seal gaps so your home stays more comfortable and easier to cool.",
        ],
        "signs": ["Doors that stick, drag or won't latch", "Loose or broken knobs, locks and hinges", "Sliding doors that are hard to open", "Torn or bent window screens", "Drafts and dust around doors and windows", "Damaged door jambs or trim"],
        "includes": ["Door adjustment and rehanging", "Lock, deadbolt and handle installation", "Interior and exterior door installation", "Sliding door roller and track repair", "Screen repair and replacement", "Weatherstripping and caulking"],
        "faqs": [
            ("Can you install a door I already bought?", "Yes. We install pre-hung and slab doors you've purchased, plus the hardware."),
            ("My sliding door is hard to open. Can that be fixed?", "Usually. Worn rollers and dirty tracks are the most common cause, and both can be fixed in one visit."),
            ("Do you replace whole windows?", "We handle screens, weatherstripping, hardware and many window repairs. For full window replacements, we'll point you in the right direction."),
        ],
    },
    {
        "slug": "fixture-installation",
        "name": "Fixture & Ceiling Fan Installation",
        "short": "Light fixtures, ceiling fans, faucets, towel bars and more installed right.",
        "kw": "fixture installation in Hesperia, CA",
        "title": "Fixture & Ceiling Fan Installation Hesperia CA | Handyman",
        "meta": "Ceiling fans, light fixtures, faucets and bathroom hardware installed by Hesperia Handyman. Fast, clean and done right. Call (760) 421-5177.",
        "img": "light",
        "intro": [
            "Swapping out an old fixture is one of the easiest ways to update a room, but it's not always a simple DIY job. We install ceiling fans, light fixtures, faucets, shower heads, towel bars, mirrors and other hardware using the right mounts and supports.",
            "With hot Hesperia summers, a properly installed ceiling fan helps your AC work less. We make sure fans are balanced, securely braced and wired to the existing box.",
        ],
        "signs": ["Old or broken light fixtures", "Wobbly or noisy ceiling fans", "Dripping or outdated faucets", "Loose towel bars and bathroom hardware", "New fixtures sitting in the box", "Updating a kitchen or bath on a budget"],
        "includes": ["Ceiling fan installation and replacement", "Light fixture swaps", "Faucet and shower head replacement", "Towel bars, mirrors and bath hardware", "Smoke and CO detector installation", "Haul-away of old fixtures"],
        "faqs": [
            ("Can you install a fan where there's only a light?", "Often, yes, if the ceiling box is rated for a fan or can be upgraded. We'll check before we start."),
            ("Do you do new electrical circuits?", "No. We replace fixtures on existing wiring. New circuits and panel work need a licensed electrician, and we'll tell you if your job needs one."),
            ("Can I supply my own fixtures?", "Absolutely. Most customers buy their own fixtures and we handle the installation."),
        ],
    },
    {
        "slug": "tv-mounting-furniture-assembly",
        "name": "TV Mounting & Furniture Assembly",
        "short": "TVs, shelves, mirrors and flat-pack furniture mounted and assembled.",
        "kw": "TV mounting and furniture assembly in Hesperia, CA",
        "title": "TV Mounting & Furniture Assembly Hesperia CA | Handyman",
        "meta": "TV mounting, shelf and mirror hanging and furniture assembly in Hesperia, CA. Secure, level and clean. Call Hesperia Handyman at (760) 421-5177.",
        "img": "drill",
        "intro": [
            "A TV or heavy mirror needs to go into studs or the right anchors, not just drywall. We mount TVs, shelves, mirrors, artwork and curtain rods securely and level, and we can hide cords for a cleaner look.",
            "We also assemble beds, desks, dressers, bookcases, outdoor furniture and playsets, so you skip the frustration and the leftover screws.",
        ],
        "signs": ["New TV that needs to go on the wall", "Shelves, mirrors or art to hang", "Furniture boxes piling up", "Curtain rods and blinds to install", "Childproofing and anchoring furniture", "Garage storage and shelving"],
        "includes": ["TV wall mounting on drywall and studs", "Cord concealment options", "Shelf, mirror and art hanging", "Furniture and playset assembly", "Furniture anchoring for safety", "Blinds and curtain rod installation"],
        "faqs": [
            ("Do you bring the TV mount?", "You can buy the mount or we can recommend one for your TV size and wall type."),
            ("Can you mount a TV over a fireplace?", "In most cases, yes. We'll check the wall structure and viewing height first."),
            ("How long does furniture assembly take?", "It depends on the piece. Most dressers, desks and beds take one to three hours."),
        ],
    },
    {
        "slug": "minor-plumbing-repairs",
        "name": "Minor Plumbing Repairs",
        "short": "Leaky faucets, running toilets, slow drains and garbage disposals.",
        "kw": "minor plumbing repairs in Hesperia, CA",
        "title": "Minor Plumbing Repairs Hesperia CA | Handyman Service",
        "meta": "Leaky faucet, running toilet or broken garbage disposal? Hesperia Handyman handles minor plumbing repairs fast. Call (760) 421-5177.",
        "img": "toolbox",
        "intro": [
            "Small plumbing problems waste water and get worse over time. We fix dripping faucets, running toilets, loose fixtures and slow sink drains, and we replace garbage disposals, supply lines and shut-off valves.",
            "Hard water is common in the High Desert and wears out faucet cartridges and toilet parts faster. We replace worn parts and let you know if a bigger problem needs a licensed plumber.",
        ],
        "signs": ["Dripping or leaking faucets", "Toilets that run or rock", "Slow sink or tub drains", "Broken or noisy garbage disposal", "Leaking supply lines or shut-off valves", "Loose or cracked caulk around tubs and sinks"],
        "includes": ["Faucet repair and replacement", "Toilet repair and replacement", "Garbage disposal installation", "Supply line and shut-off valve replacement", "Sink drain and P-trap repair", "Tub and shower caulking"],
        "faqs": [
            ("Do you handle major plumbing like water heaters or sewer lines?", "No. We focus on minor repairs and fixture swaps. For water heaters, slab leaks or sewer lines, we'll recommend a licensed plumber."),
            ("Can you replace a toilet?", "Yes. We remove the old toilet, install the new one with a fresh wax ring and supply line, and haul the old one away."),
            ("Why does my faucet keep dripping?", "Worn cartridges, washers or O-rings are the usual cause, and hard water speeds that up. Most faucets can be repaired in one visit."),
        ],
    },
    {
        "slug": "fence-gate-repair",
        "name": "Fence & Gate Repair",
        "short": "Leaning fences, sagging gates, broken boards and latches repaired.",
        "kw": "fence and gate repair in Hesperia, CA",
        "title": "Fence & Gate Repair Hesperia CA | Handyman Service",
        "meta": "Leaning fence or sagging gate? Hesperia Handyman repairs wood fences, gates, posts and latches across the High Desert. Call (760) 421-5177.",
        "img": "belt",
        "intro": [
            "High Desert wind storms are tough on fences. We replace broken boards and pickets, reset leaning posts, fix sagging gates and install new hinges and latches so your yard stays secure.",
            "We can also stain or paint fences to protect the wood from sun and dry heat, and build small sections of new fence or gates.",
        ],
        "signs": ["Fence leaning after wind", "Gate that drags or won't latch", "Broken or missing boards", "Loose or rotted posts", "Faded, dried-out wood", "Pets getting out of the yard"],
        "includes": ["Board and picket replacement", "Post repair and resetting", "Gate rehanging and anti-sag kits", "Hinge and latch replacement", "Fence staining and painting", "Small fence section builds"],
        "faqs": [
            ("Can you fix a fence that blew over in the wind?", "Yes. We reset or replace posts and reattach panels, and we can add bracing to help it stand up to the next storm."),
            ("Do you build entire new fences?", "We handle repairs, gates and smaller sections. For long new fence runs, we'll give you an honest recommendation."),
            ("How do I stop my gate from sagging?", "Stronger hinges, an anti-sag kit and a solid post usually solve it. We'll find the cause and fix it."),
        ],
    },
    {
        "slug": "home-maintenance-repairs",
        "name": "Home Maintenance & Repairs",
        "short": "Honey-do lists, rental turnovers and small repairs handled in one visit.",
        "kw": "home maintenance and repairs in Hesperia, CA",
        "title": "Home Maintenance & Repairs Hesperia CA | Handyman Service",
        "meta": "Got a to-do list? Hesperia Handyman handles home maintenance, small repairs and rental turnovers across the High Desert. Call (760) 421-5177.",
        "img": "ladder",
        "intro": [
            "Most homes have a list of small jobs that never seem to get done. Send us the list. We'll knock out repairs, adjustments and installs in one visit so you can stop thinking about them.",
            "We also help landlords and property managers with rental turnovers and move-out repairs, and help sellers get homes ready for listing and inspection.",
        ],
        "signs": ["A growing list of small repairs", "Preparing a home to sell", "Rental turnover or move-out repairs", "Inspection repair requests", "Seasonal maintenance", "Help for older homeowners"],
        "includes": ["Honey-do list repairs", "Caulking and weatherproofing", "Cabinet and drawer repairs", "Baseboard and trim repairs", "Rental turnover repairs", "Pre-listing and inspection fixes"],
        "faqs": [
            ("Can you do several small jobs in one visit?", "Yes. That's what most of our customers book. Send the list and we'll estimate the time and cost."),
            ("Do you work for landlords and property managers?", "Yes. We handle turnovers, tenant repair requests and routine maintenance."),
            ("Do you charge by the hour or by the job?", "It depends on the work. We'll explain the pricing and give you a quote before we start."),
        ],
    },
]

CITIES = [
    {
        "slug": "victorville-ca", "name": "Victorville", "zips": "92392, 92394, 92395", "dir": "just north of Hesperia along I-15",
        "roads": "I-15, Bear Valley Rd and Palmdale Rd",
        "spots": "the Mall of Victor Valley, Old Town Victorville and the neighborhoods around Mojave Narrows Regional Park",
        "img": "reno",
        "local": "Victorville has everything from older homes near Old Town to newer tract neighborhoods off Bear Valley Rd and Palmdale Rd. Many of the calls we get are for drywall cracks, sticking doors, worn fixtures and rental turnovers.",
    },
    {
        "slug": "apple-valley-ca", "name": "Apple Valley", "zips": "92307, 92308", "dir": "east of Hesperia across the Mojave River",
        "roads": "Bear Valley Rd, Highway 18 and Apple Valley Rd",
        "spots": "Jess Ranch, Apple Valley Village and the homes near the Apple Valley Golf Course",
        "img": "paint",
        "local": "Apple Valley's ranch-style homes and larger lots mean plenty of fences, gates, exterior paint and patio projects. We also handle indoor upgrades like fixtures, ceiling fans and TV mounting.",
    },
    {
        "slug": "adelanto-ca", "name": "Adelanto", "zips": "92301", "dir": "northwest of Hesperia off US-395",
        "roads": "US-395, Air Expressway and Mojave Dr",
        "spots": "the newer subdivisions on the west side of town and the neighborhoods along US-395",
        "img": "drill",
        "local": "Many Adelanto homes are newer builds with builder-grade finishes. Homeowners often call us to upgrade fixtures, mount TVs, add shelving and fix the small issues that show up after a few years.",
    },
    {
        "slug": "oak-hills-ca", "name": "Oak Hills", "zips": "92344", "dir": "west of Hesperia near the Cajon Pass",
        "roads": "I-15, Ranchero Rd and Oak Hill Rd",
        "spots": "the custom homes and larger lots in the hills above the Cajon Pass",
        "img": "belt",
        "local": "Oak Hills homes often sit on bigger lots exposed to strong wind coming through the Cajon Pass. Fence and gate repairs, weatherstripping and exterior touch-ups are common jobs here.",
    },
    {
        "slug": "phelan-ca", "name": "Phelan", "zips": "92371", "dir": "southwest of Hesperia along Highway 138",
        "roads": "Highway 138, Phelan Rd and Sheep Creek Rd",
        "spots": "rural homes, ranch properties and the neighborhoods along Phelan Rd",
        "img": "ladder",
        "local": "Phelan's rural properties come with a lot to maintain, from fences and gates to sheds, doors and fixtures. We're happy to make the drive for a full list of repairs.",
    },
    {
        "slug": "spring-valley-lake-ca", "name": "Spring Valley Lake", "zips": "92395", "dir": "between Hesperia, Victorville and Apple Valley",
        "roads": "Bear Valley Rd and Spring Valley Pkwy",
        "spots": "homes around the lake and the Spring Valley Lake golf course",
        "img": "light",
        "local": "Spring Valley Lake homeowners often call us for updates like light fixtures, ceiling fans, painting and trim work, plus repairs to keep homes looking their best within community guidelines.",
    },
    {
        "slug": "pinon-hills-ca", "name": "Pinon Hills", "zips": "92372", "dir": "west of Phelan along Highway 138",
        "roads": "Highway 138 and Mountain Rd",
        "spots": "foothill homes near the Angeles National Forest",
        "img": "toolbox",
        "local": "Pinon Hills homes deal with wind, cold winter nights and hot summers. Weatherstripping, door adjustments, fence repairs and minor plumbing fixes are common calls in the area.",
    },
    {
        "slug": "wrightwood-ca", "name": "Wrightwood", "zips": "92397", "dir": "in the San Gabriel Mountains southwest of Hesperia",
        "roads": "Highway 138 and Highway 2",
        "spots": "mountain cabins, full-time homes and vacation rentals around town",
        "img": "window",
        "local": "Wrightwood cabins and vacation homes need regular upkeep between seasons. We handle door and window repairs, decks and railings touch-ups, fixture swaps and turnover repairs for rentals.",
    },
    {
        "slug": "helendale-ca", "name": "Helendale", "zips": "92342", "dir": "north of Victorville along National Trails Hwy",
        "roads": "National Trails Highway (Route 66) and Helendale Rd",
        "spots": "Silver Lakes and the surrounding neighborhoods",
        "img": "repair",
        "local": "Helendale and Silver Lakes homeowners call us for painting, drywall repair, fixture upgrades and the small repairs that keep a home in good shape.",
    },
]
