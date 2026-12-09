"""Activities, gameplay deep-dives, launch-ready pages, the vehicle and weapon databases, and the interactive map."""
import json
from html import escape as e
from articles2 import page, BRAND
from articles import links

PREVIEW_NOTE = '<p class="note">Based on hands-on previews. Every point gets re-tested in the finished game on launch day.</p>'


def pairs(rows):
    return '<div class="cast">' + "".join(f"<div><b>{e(a)}</b><span>{b}</span></div>" for a, b in rows) + "</div>"


# ---------------- activities ----------------
ACTIVITIES = page("/activities/", "Things to do", "GTA 6 activities and mini-games",
                  "Previews list twelve side activities in GTA VI, from pool and mini-golf to scuba diving and monster truck racing.", "", PREVIEW_NOTE + """
  <h2>The twelve reported activities</h2>
  """ + pairs([
      ("Pool", "Listed in previews. Rules and locations are added at launch."),
      ("Mini-golf", "Listed in previews. Courses are added at launch."),
      ("Kayaking", "Kayaks are among the vehicles you can use on the water."),
      ("Zoo visit", "The zoo is fully explorable. See the <a href=\"/wildlife/\">wildlife guide</a>."),
      ("Scuba diving", "Dive underwater, including down to shipwrecks."),
      ("Parachuting", "Listed in previews. Jump spots are added at launch."),
      ("Off-road racing", "Listed in previews. Race locations are added at launch."),
      ("Monster truck racing", "Listed in previews. Event locations are added at launch."),
      ("Gym workouts", "Three-exercise sessions with timing inputs. See the <a href=\"/gym/\">gym guide</a>."),
      ("Hunting", "Animals can also be studied for a checklist. See <a href=\"/wildlife/\">wildlife</a>."),
      ("Fishing", "Listed in previews. Spots and catches are added at launch."),
      ("Shipwreck treasure hunt", "Search underwater wrecks for treasure."),
  ]) + """
  <p class="note">The released game's trophy list counts 9 activity types for its "try each activity once" trophy (GamesRadar+, GTABase). Which of the twelve above are in that 9 isn't confirmed yet.</p>
  <h2>What is not a full mini-game</h2>
  <p>Previews say tennis, surfing and skateboarding are not included as full activities.</p>
  <h2>More to do in Leonida</h2>
  <ul>
    <li><b>Robberies.</b> Every store can be robbed, with bigger scores at jewelry stores, small banks and gang compounds. See the <a href="/robberies/">robbery guide</a>.</li>
    <li><b>Time together.</b> Dates and shared activities improve how well Jason and Lucia work together during robberies.</li>
    <li><b>Random events.</b> Examples from previews include a stranger daring you to jump off a bridge and a suspect escaping from a police car.</li>
    <li><b>Livestream events.</b> In-game social media shows events as they happen, and you can travel to where the streamer is.</li>
    <li><b>Side secrets.</b> Cool Dog's jet ski rescue at sea and the Missing Persons case in Port Gellhorn. See <a href="/news/gta-6-cool-dog-missing-persons-simulation-npc/">how to find them</a>.</li>
    <li><b>The Vice City portal.</b> A hidden puzzle across 12 LPL power substations that ends in a trip to a PS2-style Vice City. See <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">what's known so far</a>.</li>
    <li><b>Stat boost missions.</b> Six hidden side missions, from an alien abduction to a red-lit garage at midnight, permanently raise max health, stamina or Focus. See <a href="/news/gta-6-hidden-stat-boost-missions/">how to start each one</a>.</li>
    <li><b>The Skunk Ape.</b> Leonida's Bigfoot lives in the Mariana County swamps, and a cryptid hunter called Kirk has a three-part night-time side questline to catch it, with a unique tranquilizer rifle as a reward. See <a href="/news/gta-6-bigfoot-skunk-ape-kirk-questline/">how to start it</a>.</li>
    <li><b>The four horses mystery.</b> Symbols on the Monument of Leonidan Supremacy in Manifest Canyon, three matching landmarks and two emails give a code for a locked room at Evergreen Cabin by Lake Tallaloko, after Chapter 2. Inside: the unique Tallaloko Knife and jewellery worth about $60,000. See <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">how the puzzle works</a>.</li>
    <li><b>Deep Roots Memorial Sanctuary.</b> A quiet memorial wall north of Hamlet, where Rockstar developers have said some plaques honour their own family members. See <a href="/news/gta-6-deep-roots-memorial-developer-tributes/">what we know</a>.</li>
    <li><b>Hidden hats.</b> A secret block in Lummox County drops Mario and Luigi-style caps for Jason and Lucia, and a Port Gellhorn yard sale sells an Arthur Morgan-style cowboy hat. See <a href="/news/gta-6-mario-luigi-caps-arthur-morgan-hat/">where to find them</a>.</li>
    <li><b>A storm drain with four turtles.</b> At night in East Lummox County, south of Lake Tallaloko, four turtles and a rat share pizza beside a drain of green ooze. See <a href="/news/gta-6-ninja-turtles-storm-drain-easter-egg/">where to find it</a>.</li>
    <li><b>The Scarface apartment.</b> Between 12pm and 2pm, a locked door in an East Ocean Beach apartment block starts a short scene and opens a room with the Little Friend W-10 SMG. Not for the squeamish. See <a href="/news/gta-6-scarface-little-friend-leak-jason-lucia-grayson-bat-cave/">how it works</a>.</li>
    <li><b>The Marbelle Hotel.</b> Climb to the top floor of a boarded-up hotel in Crosstown for a Silent Hill-style scare, then open the ground-floor safe for a Crowex watch. See <a href="/news/gta-6-marbelle-hotel-silent-hill-easter-egg-safe-code/">how to trigger it</a>.</li>
    <li><b>Horror on the back roads.</b> A crying ghost woman on a Lummox County road between 1am and 4am (she haunts your car afterwards), a red Stephen King-style Christine in a North Leonard County farm garage, and the unsolved Gliding Man logbooks in Mount Kalaga's fire towers. See <a href="/news/gta-6-horror-secrets-la-llorona-christine-gliding-man/">how to find them</a>.</li>
    <li><b>Three more oddities.</b> A giant crab at a swamp research outpost in Pelican Valley (two keypad codes, and a unique SMG at the end), an IT-style clown in an Ocean Beach hotel elevator at night, and a painted Road Runner-style tunnel on a solid wall in the Vice Decor District. See <a href="/news/gta-6-giant-crab-pennywise-elevator-painted-tunnel/">where to find them</a>.</li>
    <li><b>A Christmas house in the Keys.</b> A stilt house on Sunset Dr in Key Lento is covered in lights, snowmen and a rooftop sleigh. Scan it (it's one of 35 WAiNK Curiosities), the Santa-suited poodle and the Rudolph Tao boat, which you can tow away. See <a href="/news/gta-6-christmas-house-key-lento/">where it is</a>.</li>
    <li><b>A voice on the radio.</b> About 1:48 into Michael Bibi's "Rhythm of the Night" on CircoLoco Records Radio, a distorted voice describes a town past the marshes and a burning lighthouse. Nobody has found the place yet. See <a href="/news/gta-6-hidden-radio-message-rhythm-of-the-night/">what it says</a>.</li>
    <li><b>Eating out.</b> Burger Shot and Cluckin' Bell have drive-thrus, or you can walk inside.</li>
  </ul>
  <p>Tick activities off as you try them in the <a href="/tracker/">progress tracker</a>.</p>""")

GYM = page("/gym/", "Activities", "GTA 6 gym guide: how workouts work",
           "Gym workouts in GTA VI are short sessions of three exercises with timing inputs, and strength only improves if you train three days in a row.", "", PREVIEW_NOTE + """
  <h2>How a workout works</h2>
  <ul>
    <li>A session is three exercises, tracked on a circular indicator.</li>
    <li>Squats and pull-ups use rhythm or timing inputs on the controller triggers.</li>
    <li>Poor timing drains extra stamina.</li>
    <li>Gyms have changing rooms and vending machines.</li>
  </ul>
  <p class="note">Couldn't use the deadlift bar? Patch 01.002.002 (November 23) fixed it. <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">Patch notes</a>.</p>
  <h2>How to gain strength</h2>
  <p>Strength goes up after training on three consecutive in-game days. A single session is not enough.</p>
  <h2>Food and items that help</h2>
  <div class="scroll"><table>
    <tr><th>Item</th><th>Effect</th></tr>
    <tr><td><b>Protein bars</b></td><td>Boost workout gains</td></tr>
    <tr><td><b>Energy drinks</b></td><td>Boost stamina</td></tr>
    <tr><td><b>Painkillers</b></td><td>Help less each time you repeat them</td></tr>
  </table></div>
  <h2>Fighting styles</h2>
  <p>Lucia trains in kickboxing and mixed martial arts. Jason fights in a rougher street style.</p>
  <p>Gym locations get added to the <a href="/map/">interactive map</a> at launch.</p>""")

ROBBERIES = page("/robberies/", "Making money", "GTA 6 robberies: how to make money",
                 "Every store in Leonida can be robbed, and bigger scores include jewelry stores, small banks and gang compounds. How you do the job changes the payout.", "", PREVIEW_NOTE + """
  <h2>Store robberies</h2>
  <ul>
    <li><b>Get in quietly.</b> A lock-picking tool called the Snap Gun opens doors.</li>
    <li><b>Deal with the cameras.</b> You can destroy CCTV footage so it does not identify you.</li>
    <li><b>Reach the back room.</b> Clerks who run can drop the keys.</li>
    <li><b>Wear a mask</b> before you start, so witnesses and cameras cannot record your face.</li>
  </ul>
  <h2>Bigger scores</h2>
  <div class="scroll"><table>
    <tr><th>Target</th><th>What to know</th></tr>
    <tr><td><b>Jewelry stores</b></td><td>Higher value than ordinary stores</td></tr>
    <tr><td><b>Small banks</b></td><td>May pay in marked banknotes, which need a specialist fence</td></tr>
    <tr><td><b>Gang compounds</b></td><td>Listed among the high-value targets</td></tr>
  </table></div>
  <h2>Speed or greed</h2>
  <ul>
    <li><b>Blow the safe:</b> fast, but explosives lower the payout.</li>
    <li><b>Find the combination:</b> full payout, but it takes longer and police may arrive.</li>
    <li><b>Carry more bags:</b> larger bags hold more loot, and your vehicle's storage sets the limit.</li>
  </ul>
  <h2>Turning loot into cash</h2>
  <ul>
    <li>Stolen goods and stolen cars are sold to a fence. Damage lowers what a car is worth.</li>
    <li>High-end cars carry trackers that must be removed at a fence before the car can be sold or registered.</li>
    <li>Cash goes into the account Jason and Lucia share once you deposit it at an ATM. Getting arrested costs you the cash you are carrying.</li>
  </ul>
  <h2>Getting away</h2>
  <p>See the <a href="/wanted-level/">wanted level guide</a> for every reported way to lose the police.</p>""")

WILDLIFE = page("/wildlife/", "The world", "GTA 6 animals, wildlife and the zoo",
                "Every animal species in GTA VI can be studied and added to a checklist, and the zoo is fully explorable.", "", PREVIEW_NOTE + """
  <h2>The wildlife checklist</h2>
  <p>Studying an animal adds its species to a checklist, in the style of Red Dead Redemption 2. The <a href="/tracker/">progress tracker</a> gets the full species list once players have found them.</p>
  <h2>Where to see animals</h2>
  <ul>
    <li><b>The zoo</b> can be explored on foot.</li>
    <li><b>Grassrivers</b>, the wetland region, has shown alligators and flamingos in official footage.</li>
    <li><b>Hunting and fishing</b> are both listed as activities. See <a href="/activities/">all activities</a>.</li>
  </ul>
  <h2>Dogs</h2>
  <ul>
    <li>You can pet dogs, scold them, or feed them treats bought at convenience stores.</li>
    <li>You can ask an owner for permission to pet their dog. Owners and dogs may react warmly, defensively or aggressively.</li>
  </ul>
  <h2>How many animals are there?</h2>
  <p>GTABase's 100% guide counts 255 animal studies in total. You need 100 of them for 100% completion, and studying animals also counts toward the trophy list. See <a href="/collectibles/">what counts toward 100%</a>.</p>
  <p>Animal locations get added to the <a href="/map/">interactive map</a> as they are found.</p>""")

MISSIONS = page("/missions/", "The story", "GTA 6 missions list",
                "GTA VI's main story has 91 missions split across five chapters. Here is how they are spread out, with no mission names or plot details.", "", """
  <div class="facts">
    <div><span>Story missions</span><b>91</b></div>
    <div><span>Chapters</span><b>5</b></div>
    <div><span>Replay single missions</span><b>No</b></div>
  </div>
  <h2>Missions per chapter</h2>
  <div class="scroll"><table>
    <tr><th>Chapter</th><th>Missions</th></tr>
    <tr><td>Chapter 1</td><td class="n">22</td></tr>
    <tr><td>Chapter 2</td><td class="n">11</td></tr>
    <tr><td>Chapter 3</td><td class="n">26</td></tr>
    <tr><td>Chapter 4</td><td class="n">25</td></tr>
    <tr><td>Chapter 5</td><td class="n">7</td></tr>
  </table></div>
  <p class="note">Counts from the mission lists published by Dexerto and Red Bull Gaming on launch day, which agree. We leave out chapter and mission names to avoid spoilers.</p>
  <h2>What else is known</h2>
  <ul>
    <li><b>Length:</b> Red Bull Gaming puts the main story at about 65 to 70 hours, and 90 to 100 with side content. Rockstar North's studio head took about 80. See <a href="/story-length/">how long GTA 6 is</a>.</li>
    <li><b>No mission replays.</b> IGN's review notes you can't replay finished story missions one at a time, unlike GTA V. Rockstar's Scott Butchard told Kotaku replays were considered early on but felt at odds with the story (<a href="/news/gta-6-rockstar-explains-no-mission-replay-criminal-profile/">more</a>).</li>
    <li><b>Finishing the story unlocks cheats.</b> Every cheat stays locked until the last mission. See <a href="/cheats/">cheats</a>.</li>
    <li>It opens with a prologue that doubles as the tutorial, then Jason's first mission in the Leonida Keys.</li>
    <li>You switch between Jason and Lucia in free roam and during missions.</li>
  </ul>
  <h2>Coming next</h2>
  <p>The full list, with mission names, is on the <a href="/walkthrough/">walkthrough</a>, folded by chapter so you only see the chapter you're on. Tick missions off there and they show on your <a href="/tracker/">progress tracker</a>.</p>""")

COLLECTIBLES = page("/collectibles/", "Completion", "GTA 6 collectibles and 100% completion",
                    "GTA VI's trophy list shows what counts toward 100%: vehicle scans, animal studies, stunts, drone races, meditation spots and more. Here are the counts known so far.", "", """
  <div class="facts">
    <div><span>Trophies</span><b>55</b></div>
    <div><span>Drone race locations</span><b>14</b></div>
    <div><span>Meditation spots</span><b>18</b></div>
  </div>
  <p class="panel">The full in-game list of 35 requirements, with targets, tips and tick boxes, is on the <a href="/100-percent/"><b>100% completion checklist</b></a>.</p>
  <h2>What counts toward 100%</h2>
  <p>100% completion in GTA VI is built from scans, studies and activities around Leonida. The trophy column comes from the trophy list, as reported by GamesRadar+ and GTABase on November 18. The 100% and total columns come from GTABase's completion guide only, so treat them as early figures.</p>
  <div class="scroll"><table>
    <tr><th>Item</th><th>Trophy</th><th>100%</th><th>Total</th></tr>
    <tr><td>Activity types</td><td class="n">All 9</td><td class="n">–</td><td class="n">9</td></tr>
    <tr><td>Drone race locations</td><td class="n">All 14</td><td class="n">All</td><td class="n">14</td></tr>
    <tr><td>Meditation spots</td><td class="n">All 18</td><td class="n">15</td><td class="n">18</td></tr>
    <tr><td>Vehicles scanned</td><td class="n">100</td><td class="n">200</td><td class="n">277</td></tr>
    <tr><td>Animals studied</td><td class="n">–</td><td class="n">100</td><td class="n">255</td></tr>
    <tr><td>Stunts</td><td class="n">250</td><td class="n">300</td><td class="n">397</td></tr>
    <tr><td>Bank vaults robbed</td><td class="n">5</td><td class="n">All</td><td class="n">8</td></tr>
  </table></div>
  <p class="note">Meditation: GTABase says one spot may be missable early in the story. That isn't confirmed yet.</p>
  <h2>Other things to find</h2>
  <ul>
    <li><b>Underwater discoveries.</b> All of them count toward 100%, according to GTABase. Shipwrecks can be searched for treasure.</li>
    <li><b>Wildlife.</b> Every species can be studied for a checklist. See <a href="/wildlife/">wildlife</a>.</li>
    <li><b>Hidden areas.</b> Unexplored parts of the map stay hidden until you visit them.</li>
    <li><b>Hideouts.</b> In-game social media posts can reveal them.</li>
    <li><b>WAiNK scans.</b> Scan landmarks, curiosities and sculptures with the WAiNK phone app. Push Square counts 35 Curiosities, which count toward the "You WAiNKer" trophy, and 100 WAiNK scans count toward 100%. Example: the <a href="/news/gta-6-christmas-house-key-lento/">Christmas house in Key Lento</a>.</li>
  </ul>
  <h2>How long does 100% take?</h2>
  <p>GTABase estimates about 200 hours for the platinum trophy, which needs 100% completion. See the <a href="/news/gta-6-trophy-list-platinum-100-percent/">full trophy list news</a> and the <a href="/story-length/">story length guide</a>.</p>
  <h2>Locations</h2>
  <div class="empty"><b>Map positions coming</b>We add each location to the <a href="/map/">interactive map</a> and the <a href="/tracker/">progress tracker</a> once it has been checked in the game.</div>""")

# ---------------- databases ----------------
VEHICLE_ROWS = [
    ("'55 Vapid Stanier", "Car", "Vintage Vice City Pack, with any edition bought by launch day"),
    ("'67 Vapid Dominator Buggy", "Buggy", "Ultimate Edition, with Paradise Garage"),
    ("'95 Grotti Cheetah", "Sports car", "Ultimate Edition"),
    ("Shitzu Squalo", "Boat", "Ultimate Edition"),
    ("Vapid Ganado Retro Build", "To be confirmed", "Ultimate Edition, at Jason's safehouse"),
]
WEAPON_ROWS = [
    ("Hawk & Little Morgan Revolver", "Handgun", "Ultimate Edition"),
    ("Snap Gun", "Tool", "Lock-picking tool used in robberies"),
]


# Weapons seen in Rockstar's trailers, screenshots and artwork. Names are descriptive unless Rockstar has named the gun.
WEAPON_CARDS = [
    ("hawk-little-morgan", "Hawk & Little Morgan Revolver", "Handgun", True,
     "A long-barrel revolver with a mounted scope. It is part of the Ultimate Edition, along with personalized weapon variants."),
    ("compact-pistol", "Compact pistol", "Handgun", False,
     "A polymer-frame pistol with an extended magazine, shown lying on a table. A likely everyday sidearm."),
    ("service-pistol", "Service pistol", "Handgun", False,
     "A full-size semi-automatic with an exposed hammer, carried at the hip."),
    ("heavy-pistol", "Heavy pistol", "Handgun", False,
     "A two-tone steel pistol with a long slide, held in a gloved hand."),
    ("revolver", "Revolver", "Handgun", False,
     "A short-barrel revolver held by a character with a rose tattoo on her hand."),
    ("nipper-38", "Nipper 38", "Handgun", False,
     "A compact pistol with \"Nipper38\" engraved on the slide in Rockstar's official artwork. The in-game name may differ."),
    ("carbine-rifle", "Carbine rifle", "Rifle", False,
     "An AR-style rifle with a carry handle, aimed from a rooftop over the city at night."),
    ("short-carbine", "Short carbine", "Rifle", False,
     "A short-barrel AR-style rifle with a railed handguard, held in gloved hands."),
    ("assault-rifle", "Assault rifle", "Rifle", False,
     "An AK-style rifle carried by a masked crew under blue light."),
    ("gold-compact-rifle", "Gold compact rifle", "Rifle", False,
     "A short AK-style rifle with gold-plated metal and white grips, a sign that custom finishes exist."),
    ("rifle-wall", "Rifle wall", "Rifle", False,
     "A wall display of AK-style and AR-style rifles, suggesting a large choice of long guns."),
    ("neon-pistol", "Neon pistol", "Handgun", False,
     "A pistol finished in bright green and black, held by a character in pink gloves. Another sign that custom finishes exist."),
    ("palm-machine-pistol", "Palm-print machine pistol", "SMG", False,
     "A compact machine pistol wrapped in a blue palm-leaf print, held up by a man in tinted glasses."),
    ("camo-smg", "Camo SMG", "SMG", False,
     "A compact submachine gun in a blue camouflage finish, lying on a car seat."),
    ("smg", "Submachine gun", "SMG", False,
     "A full-size SMG with a fixed stock, held by a masked robber under red light."),
    ("double-barrel-shotgun", "Double-barrel shotgun", "Shotgun", False,
     "A long side-by-side shotgun, pointed from a boat at an alligator in the swamp."),
    ("hunting-rifle", "Hunting rifle", "Rifle", False,
     "A wood-stock rifle carried over the shoulder by a hunter in the woods."),
    ("battle-rifle", "Battle rifle", "Rifle", False,
     "A wood-and-steel semi-automatic rifle with a scope, held next to a No Trespassing sign."),
    ("bolt-action-rifle", "Bolt-action rifle", "Rifle", False,
     "A scoped bolt-action rifle with a wooden stock, held low in tall grass."),
    ("machine-gun", "Machine gun", "Heavy", False,
     "A belt-fed machine gun on a shop counter, in a store with more guns on the wall behind."),
    ("grenade-launcher", "Grenade launcher", "Heavy", False,
     "Fired out of a moving car's window during a chase, blowing a police car into the air."),
]

IMG_CREDIT = {}
_GTAV = "Image: GTA V render, for reference. Not yet seen in GTA VI"
_REF = "Reference image, not from GTA VI"
_REALCAR = "Real-world photo, not from GTA VI"
for _s in ["rocket-launcher", "micro-smg", "compact-smg", "pump-shotgun", "sniper-rifle", "grenade", "molotov", "smoke-grenade", "sticky-bomb", "stun-gun", "semi-auto-pistol"]:
    IMG_CREDIT[_s] = _GTAV
for _s in ["flashbang", "speargun", "golf-club"]:
    IMG_CREDIT[_s] = _REF
IMG_CREDIT["classic-sedan-reference"] = _REALCAR


def credit(slug):
    return IMG_CREDIT.get(slug, "Image: Rockstar Games")


WEAPON_CARDS += [
    ("unidentified-long-gun", "Unidentified long gun", "Rifle", False,
     "A woman carries a long, wooden-handled weapon through an abandoned house. It is not clear yet what it is."),
    ("stun-gun", "Stun gun", "Handgun", False,
     "Shown here as GTA V's stun gun. A stun gun has not been seen in GTA VI footage yet, though the game's non-lethal options make one likely."),
    ("semi-auto-pistol", "Semi-auto pistol", "Handgun", False,
     "Shown here as GTA V's pistol icon. Expect a basic pistol like this in GTA VI, with its own name and look."),
    ("micro-smg", "Micro SMG", "SMG", False,
     "Shown here as GTA V's micro SMG. The GTA VI version has not been seen yet."),
    ("compact-smg", "Compact SMG", "SMG", False,
     "Shown here as GTA V's compact SMG with a wooden grip. The GTA VI version has not been seen yet."),
    ("pump-shotgun", "Pump shotgun", "Shotgun", False,
     "Shown here as GTA V's pump shotgun. The GTA VI version has not been seen yet."),
    ("sniper-rifle", "Sniper rifle", "Rifle", False,
     "Shown here as GTA V's scoped sniper rifle. GTA VI's trailers do show scoped hunting rifles."),
    ("rocket-launcher", "Rocket launcher", "Heavy", False,
     "Shown here as GTA V's rocket launcher. A rocket launcher has not been seen in GTA VI footage yet."),
    ("grenade", "Grenade", "Throwable", False,
     "Shown here as GTA V's hand grenade. The GTA VI version has not been seen yet."),
    ("sticky-bomb", "Sticky bomb", "Throwable", False,
     "Shown here as GTA V's remote sticky bomb. The GTA VI version has not been seen yet."),
    ("molotov", "Molotov", "Throwable", False,
     "Shown here as GTA V's Molotov cocktail. The GTA VI version has not been seen yet."),
    ("smoke-grenade", "Smoke grenade", "Throwable", False,
     "Shown here as GTA V's smoke grenade. The GTA VI version has not been seen yet."),
    ("flashbang", "Flashbang", "Throwable", False,
     "Reference image of a stun grenade, not from the game. A flashbang has not been seen in GTA VI footage yet."),
    ("speargun", "Speargun", "Other", False,
     "Reference image of a speargun, not from the game. Scuba diving is a reported activity, so an underwater weapon is possible."),
    ("golf-club", "Golf club", "Other", False,
     "Placeholder photo of a golf ball, not from the game. A golf club as a melee weapon has not been shown in GTA VI yet."),
    ("red-briefcase", "Red briefcase", "Other", False,
     "A red briefcase carried at sunset in a trailer. Whether it is an item you can use is not known yet."),
]


SNIPERS = {"hunting-rifle", "battle-rifle", "bolt-action-rifle", "sniper-rifle"}
W_ORDER = ["Handguns", "SMGs", "Shotguns", "Rifles", "Snipers", "Heavy", "Throwables", "Other"]
W_ICONS = {
    "Handguns": '<path d="M3 8h15v3H9l-1 2v4H5l1-6H3z"/><path d="M10 11v2h3"/>',
    "SMGs": '<path d="M2 9h16v3h-6v2h-2l-1 5H6l1-5H3zM18 10h4M11 14v4"/>',
    "Shotguns": '<path d="M1 10h17v2H8l-3 4H2l2-4H1zM18 10.5h5M11 12v2h3"/>',
    "Rifles": '<path d="M1 11l5-1h14v2h-6v2h-2l-1 4H8l1-4H5l-4 1zM20 10.5h3M12 7h4v3"/>',
    "Snipers": '<path d="M1 12l5-1h17v1.5H11l-1 1H5l-4 1zM9 11V8h7v3M8 8h9M12 13v3"/>',
    "Heavy": '<path d="M2 9h18v5H2zM20 10h3v3h-3M7 14v4h3v-4M14 14v3"/><circle cx="5" cy="11.5" r="1"/>',
    "Throwables": '<circle cx="11" cy="14" r="6"/><path d="M11 8V5h3M14 5l2-2M8 12h6"/>',
    "Other": '<path d="M5 19L17 7M14 4l6 6-2 2-6-6zM4 20l2-2"/>',
}


def wclass(f, t):
    if f in SNIPERS:
        return "Snipers"
    return {"Handgun": "Handguns", "SMG": "SMGs", "Shotgun": "Shotguns", "Rifle": "Rifles"}.get(t, t if t in ("Heavy", "Other") else "Throwables")


def weapon_cards():
    from collections import Counter
    cnt = Counter(wclass(c[0], c[2]) for c in WEAPON_CARDS)
    tiles = "".join(
        f'<button class="vtile" type="button" data-class="{c}" aria-pressed="false"><svg viewBox="0 0 24 24" {_P} aria-hidden="true">{W_ICONS[c]}</svg>'
        f'<span>{c} <b>({cnt[c]})</b></span></button>' for c in W_ORDER if cnt[c])
    def src(f):
        return "Seen in GTA VI" if f not in IMG_CREDIT else "Reference image"
    cards = "".join(
        f'<a class="wcard" href="/weapons/{f}/" data-class="{wclass(f, t)}" data-status="{src(f)}"><img src="/img/weapons/{f}.webp" alt="{e(n)}" width="640" height="360" loading="lazy" decoding="async">'
        f'<div class="wbody"><span class="wtype">{wclass(f, t)}</span><h3>{e(n)}</h3><p>{e(d)}</p>'
        f'<p class="wname">{"Official name" if named else "Official name not revealed yet"} · {credit(f)}</p></div></a>'
        for f, n, t, named, d in WEAPON_CARDS)
    return f"""<div class="vfinder" data-vfinder>
  <div class="vfields">
    <label>Weapon name<input type="search" data-vq placeholder="Search by name or description" autocomplete="off"></label>
    <label>Image<select data-vstatus><option value="">All images</option><option>Seen in GTA VI</option><option>Reference image</option></select></label>
  </div>
  <div class="vtiles">{tiles}</div>
  <p class="vcount" aria-live="polite"><span data-vshown>{len(WEAPON_CARDS)}</span> of {len(WEAPON_CARDS)} weapons <button type="button" class="vreset" data-vreset hidden>Clear filters</button></p>
  <div class="wcards">{cards}</div>
  <p class="note" data-vempty hidden>No weapons match. Try another class or clear the search.</p>
  <p class="note">{len(WEAPON_CARDS)} weapons so far. Official names, stats, prices and where to buy each one are added from launch day.</p></div>"""


def db_table(rows, kind):
    types = sorted({r[1] for r in rows})
    chips = '<button class="chip on" type="button" data-type="">All</button>' + "".join(f'<button class="chip" type="button" data-type="{e(t)}">{e(t)}</button>' for t in types)
    body = "".join(f'<tr data-type="{e(t)}"><td><b>{e(n)}</b></td><td>{e(t)}</td><td>{e(h)}</td></tr>' for n, t, h in rows)
    return f"""<div class="db" data-db>
  <div class="dbbar"><label class="sr" for="q-{kind}">Search {kind}</label><input id="q-{kind}" type="search" placeholder="Search {kind}" autocomplete="off"><div class="chips">{chips}</div></div>
  <div class="scroll"><table><tr><th>Name</th><th>Type</th><th>How to get it</th></tr>{body}</table></div>
  <p class="note" data-empty hidden>Nothing matches that search.</p>
  <p class="note">{len(rows)} confirmed so far. Prices, stats and locations are added from launch day.</p></div>"""



# Vehicles seen in Rockstar's trailers and screenshots. Names are descriptive unless the name is official or shown on the vehicle.
# (slug, name, category, kind, name status, description)
OFFICIAL, ON_HULL, DESCRIPTIVE = "Official name", "Name shown on the vehicle", "Official name not revealed yet"
VEHICLE_CARDS = [
    ("shitzu-squalo", "Shitzu Squalo", "Boat", "Cabin cruiser", OFFICIAL, "A white cabin cruiser running past the Vice City skyline at dusk. It comes with the Ultimate Edition."),
    ("seashark", "Seashark", "Boat", "Jet ski", ON_HULL, "A lime-green and purple jet ski with its name across the side, carrying two riders."),
    ("lurepredator-l35p", "Lurepredator L35P", "Boat", "Fishing boat", ON_HULL, "A fishing boat with twin outboard motors and rods set up, with three people fishing off the back."),
    ("superyacht", "Superyacht", "Boat", "Yacht", DESCRIPTIVE, "A large multi-deck motor yacht cruising through open blue water."),
    ("harbour-yacht", "Harbour yacht", "Boat", "Yacht", DESCRIPTIVE, "A big motor yacht moored in a hazy harbour at sunset."),
    ("party-cruiser", "Party cruiser", "Boat", "Yacht", DESCRIPTIVE, "A sleek day cruiser packed with swimmers, with inflatables and jet skis alongside."),
    ("cabin-cruiser", "Cabin cruiser", "Boat", "Cabin cruiser", DESCRIPTIVE, "A white express cruiser flying an American flag, with a jet ski pulled up beside it."),
    ("power-catamaran", "Power catamaran", "Boat", "Cabin cruiser", DESCRIPTIVE, "A twin-hull cruising catamaran with a large cabin, seen from above."),
    ("abandoned-cruiser", "Abandoned cruiser", "Boat", "Cabin cruiser", DESCRIPTIVE, "An old cabin cruiser sitting on dry land in the undergrowth. Whether boats like this can be repaired and used is not known yet."),
    ("wooden-speedboat", "Wooden speedboat", "Boat", "Speedboat", DESCRIPTIVE, "A classic wood-deck speedboat at sunset, with a passenger aiming a gun off the back."),
    ("yellow-powerboat", "Yellow powerboat", "Boat", "Speedboat", DESCRIPTIVE, "A yellow-and-black powerboat cutting a hard turn in front of a container ship."),
    ("racing-catamaran", "Racing catamaran", "Boat", "Speedboat", DESCRIPTIVE, "A blue-and-white twin-hull racing boat skimming past the side of a ship."),
    ("sports-cruiser", "Sports cruiser", "Boat", "Speedboat", DESCRIPTIVE, "A long, dark sports boat with a tan deck, seen from above in clear water."),
    ("runabout", "Runabout", "Boat", "Speedboat", DESCRIPTIVE, "A small open boat crossing green water, seen from straight above."),
    ("bowrider", "Bowrider", "Boat", "Speedboat", DESCRIPTIVE, "An open bowrider shown in red light."),
    ("center-console", "Center-console boat", "Boat", "Fishing boat", DESCRIPTIVE, "A crowded center-console boat at a busy sandbar party, surrounded by jet skis."),
    ("bay-boat", "Bay boat", "Boat", "Fishing boat", DESCRIPTIVE, "A black-and-yellow boat with a shade top, with people climbing on and off it."),
    ("rib", "Rigid inflatable", "Boat", "Small boat", DESCRIPTIVE, "A grey rigid inflatable boat with a big outboard, carrying a group across green water."),
    ("black-rib", "Black inflatable", "Boat", "Small boat", DESCRIPTIVE, "A black rigid inflatable racing through shallow turquoise water."),
    ("patrol-boat", "Patrol boat", "Boat", "Small boat", DESCRIPTIVE, "A dark, enclosed rigid-hull boat moving fast across open water."),
    ("kayak", "Kayak", "Boat", "Small boat", DESCRIPTIVE, "An orange sit-on kayak, paddled across calm water at sunset."),
    ("airboat", "Airboat", "Boat", "Small boat", DESCRIPTIVE, "A fan-driven airboat in a cage, racing down a clear swamp channel."),
    ("jet-skis", "Jet skis", "Boat", "Jet ski", DESCRIPTIVE, "Orange and yellow jet skis parked together at the water's edge."),
    ("police-boat", "Police boat", "Boat", "Emergency", DESCRIPTIVE, "A marked police boat with blue trim and twin outboards, seen from above."),
    ("water-taxi", "Water taxi", "Boat", "Public transport", DESCRIPTIVE, "A yellow open-sided water taxi carrying passengers along a city waterway."),
    ("container-ship", "Container ship", "Boat", "Ship", ON_HULL, "A container ship with \"BTN Delmar\" on its hull, docked in the port under the cranes."),
    ("port-work-boat", "Port work boat", "Boat", "Ship", DESCRIPTIVE, "A boxy work boat moving through the port beneath the container cranes."),
    ("river-barge", "River barge", "Boat", "Ship", DESCRIPTIVE, "A low barge carrying cargo along the river at night."),
    ("cruise-ship", "Cruise ship", "Boat", "Ship", DESCRIPTIVE, "A huge cruise ship seen from the highway, behind an East 404 sign."),
    ("armored-truck", "Armored truck", "Commercial", "Armored", DESCRIPTIVE, "A Gruppe 6 armored security truck with its doors open, held up by masked robbers."),
    ("box-semi-truck", "Box semi-truck", "Commercial", "Semi-truck", DESCRIPTIVE, "A white semi-truck cab pulling a box trailer, stopped next to a red muscle car."),
    ("tanker-truck", "Tanker truck", "Commercial", "Semi-truck", DESCRIPTIVE, "A semi-truck hauling a rust-coloured tanker trailer along the highway."),
    ("beer-semi-truck", "Beer delivery semi", "Commercial", "Semi-truck", DESCRIPTIVE, "A semi-truck with a Patriot Beer trailer, rolling down the highway under red light."),
    ("red-box-truck", "Red box truck", "Commercial", "Truck", DESCRIPTIVE, "A red medium-duty truck with a box body, parked at the roadside."),
    ("beverage-truck", "Beverage truck", "Commercial", "Truck", DESCRIPTIVE, "A red delivery truck with a drinks advert on its body, parked by a store."),
    ("azteca-gold-truck", "Azteca Gold truck", "Commercial", "Truck", DESCRIPTIVE, "A cab-over box truck in yellow and green Azteca Gold livery."),
    ("cement-mixer", "Cement mixer", "Commercial", "Truck", DESCRIPTIVE, "A red cement mixer truck driving past shops on a city street."),
    ("stake-bed-truck", "Stake-bed truck", "Commercial", "Truck", DESCRIPTIVE, "A yellow-cab truck with a slatted cargo bed, partly hidden behind a passing car."),
]
VEHICLE_CARDS += [
    ("luxury-coupe", "Luxury coupe", "Car", "Coupe", DESCRIPTIVE, "A dark grey two-door luxury coupe parked at the kerb next to a parking meter."),
    ("takio-race-car", "Takio race car", "Car", "Coupe", DESCRIPTIVE, "A battered coupe in Takio race livery, lined up with other race cars. A hint that street or circuit racing is in the game."),
    ("green-luxury-convertible", "Luxury convertible", "Car", "Convertible", DESCRIPTIVE, "A pale green luxury convertible stopped beside a police car on a sunny street of cafes."),
    ("red-convertible", "Red convertible", "Car", "Convertible", DESCRIPTIVE, "A red two-door convertible with the roof up, driving past a row of portable toilets."),
    ("black-convertible", "Black convertible", "Car", "Convertible", DESCRIPTIVE, "A black convertible pulling away at night with its tail lights glowing through tyre smoke."),
    ("party-convertible", "Party convertible", "Car", "Convertible", DESCRIPTIVE, "An open convertible with a passenger dancing on the back as it drives under a highway."),
    ("maroon-hatchback", "Hatchback", "Car", "Compact", DESCRIPTIVE, "A maroon five-door hatchback driving through a city street."),
    ("abandoned-classic", "Abandoned classic", "Car", "Classic", DESCRIPTIVE, "A rusted 1950s-style car with tail fins, left to rot in an overgrown yard."),
]
VEHICLE_CARDS += [
    ("white-coupe", "White coupe", "Car", "Coupe", DESCRIPTIVE, "A white coupe pulling away from a street lined with flowers and palms. The shot is soft, so details are hard to make out."),
    ("highway-coupe", "Highway coupe", "Car", "Coupe", DESCRIPTIVE, "A dark coupe on the highway behind the barrier, seen at a distance."),
    ("exploding-coupe", "Exploding coupe", "Car", "Coupe", DESCRIPTIVE, "A coupe caught in an explosion, too blurred by the blast to see its details."),
    ("classic-sedan-reference", "Classic sedan", "Car", "Classic", DESCRIPTIVE, "A real-world 1960s American sedan, shown for reference only. A car like it may appear in GTA VI, but Rockstar has not shown it."),
    ("night-semi-truck", "Night semi-truck", "Commercial", "Semi-truck", DESCRIPTIVE, "A semi-truck under a highway at night, with only its lights and outline clear."),
    ("offshore-speedboat", "Offshore speedboat", "Boat", "Speedboat", DESCRIPTIVE, "A white speedboat bouncing through the waves, seen from far away."),
    ("sunset-speedboat", "Sunset speedboat", "Boat", "Speedboat", DESCRIPTIVE, "A low speedboat crossing the water in a red-tinted shot."),
    ("moored-speedboat", "Moored speedboat", "Boat", "Speedboat", DESCRIPTIVE, "A small dark speedboat tied up beside a dock, seen from above."),
    ("distant-cruiser", "Distant cruiser", "Boat", "Cabin cruiser", DESCRIPTIVE, "A cabin cruiser far out on dark water, seen from a long way off."),
    ("blue-fishing-boat", "Blue fishing boat", "Boat", "Fishing boat", DESCRIPTIVE, "A blue-and-white fishing boat moored at a dock at night."),
    ("swamp-airboat", "Swamp airboat", "Boat", "Small boat", DESCRIPTIVE, "An airboat gliding through golden morning fog among the reeds."),
]
VEHICLE_CARDS += [
    ("electric-scooter", "Electric scooter", "Cycle", "Scooter", DESCRIPTIVE, "A rental-style electric scooter ridden down a sunny street past mural-covered shops."),
    ("mountain-bike", "Mountain bike", "Cycle", "Bicycle", DESCRIPTIVE, "A blue and purple mountain bike with knobbly tyres, parked at a wavy rack by a tiled wall."),
    ("road-bike", "Road bike", "Cycle", "Bicycle", DESCRIPTIVE, "A thin-tyred bike parked at a wavy bike rack, half hidden behind a post."),
    ("beach-cruiser", "Beach cruiser", "Cycle", "Bicycle", DESCRIPTIVE, "A rusty red beach cruiser with wide handlebars, leaning on a bike rack."),
    ("bmx", "BMX", "Cycle", "Bicycle", DESCRIPTIVE, "A small BMX with a yellow seat, parked at a bike rack on the pavement."),
    ("bike-share-bikes", "Bike-share bikes", "Cycle", "Bike share", DESCRIPTIVE, "Blue bike-share bikes lined up at a docking station. Whether you can rent them is not known yet."),
]
VEHICLE_CARDS += [
    ("vice-city-police-cruiser", "Vice City police cruiser", "Emergency", "Police", DESCRIPTIVE, "A white Vice City Police sedan with blue stripes, splashing down a wet street lined with cafes."),
    ("sheriff-patrol-car", "Sheriff patrol car", "Emergency", "Sheriff", DESCRIPTIVE, "A white sheriff's car with green stripes and county markings, lights on."),
    ("sheriff-cruiser", "Sheriff cruiser", "Emergency", "Sheriff", DESCRIPTIVE, "A green-and-white sheriff's sedan with its headlights blazing."),
    ("sheriff-suv", "Sheriff SUV", "Emergency", "Sheriff", DESCRIPTIVE, "A mud-splattered white sheriff's SUV in a chase off-road at night."),
    ("police-suv", "Police SUV", "Emergency", "Police", DESCRIPTIVE, "A grey police SUV with blue lights, tearing through water and brush."),
    ("police-pickup", "Police pickup", "Emergency", "Police", DESCRIPTIVE, "A dark police pickup truck with a heavy push bar on the front."),
    ("damaged-police-sedan", "Damaged police sedan", "Emergency", "Police", DESCRIPTIVE, "A battered dark police sedan scraping along with sparks flying from a wheel."),
    ("police-muscle-car", "Police muscle car", "Emergency", "Police", DESCRIPTIVE, "A white muscle-style police car with its lights on, seen from above at night."),
    ("unmarked-police-car", "Unmarked police car", "Emergency", "Police", DESCRIPTIVE, "A black sedan with a hidden blue light, stopped with its doors open."),
    ("unmarked-police-suv", "Unmarked police SUV", "Emergency", "Police", DESCRIPTIVE, "A black SUV flashing red and blue lights in traffic."),
    ("armored-police-truck", "Armored police truck", "Emergency", "Police", DESCRIPTIVE, "A heavy armored police truck pushing through gunfire. Likely a sign of a high wanted level."),
    ("fire-truck", "Fire truck", "Emergency", "Fire", DESCRIPTIVE, "A lime-green fire engine with its lights on, crossing a bridge."),
    ("ambulance", "Ambulance", "Emergency", "Medical", DESCRIPTIVE, "An ambulance with its lights on, parked on a city street at night."),
    ("lifeguard-pickup", "Lifeguard pickup", "Emergency", "Lifeguard", DESCRIPTIVE, "A white-and-red lifeguard pickup parked on a crowded beach."),
]
VEHICLE_CARDS += [
    ("vice-city-police-helicopter", "Vice City police helicopter", "Aircraft", "Police helicopter", DESCRIPTIVE, "A Vice City police helicopter hovering low over dark water, with an officer in the open door."),
    ("coastal-police-helicopter", "Coastal police helicopter", "Aircraft", "Police helicopter", DESCRIPTIVE, "A green-and-white police helicopter chasing a wooden speedboat across the water at sunset."),
    ("gunship-helicopter", "Gunship helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "An olive helicopter with mounted guns, a gunner leaning out as it skims low over the swamp."),
    ("camera-helicopter", "Camera helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "A red-and-white helicopter with someone filming from the open door above the clouds."),
    ("executive-helicopter", "Executive helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "A sleek twin-engine helicopter flying against a purple evening sky."),
    ("gold-helicopter", "Gold helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "A man climbs out of a gold-and-silver helicopter high above the city lights at night."),
    ("dusk-helicopter", "Dusk helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "A blue-and-white helicopter at dusk with its red lights on. The shot is soft, so details are hard to make out."),
    ("float-helicopter", "Float helicopter", "Aircraft", "Helicopter", DESCRIPTIVE, "Artwork of a small bubble-cockpit helicopter on pontoons, fitted with a mounted minigun, flying over the city."),
]
IMG_CREDIT["float-helicopter"] = "Artwork, source unconfirmed"
VEHICLE_CARDS += [
    ("excavator", "Excavator", "Industrial", "Construction", DESCRIPTIVE, "A tracked excavator, its arm raised over a street in the middle of a gunfight."),
    ("dump-truck", "Dump truck", "Industrial", "Construction", DESCRIPTIVE, "A dark dump truck with a high steel body, stuck in traffic on a city street."),
    ("six-wheel-tipper", "Six-wheel tipper", "Industrial", "Construction", DESCRIPTIVE, "A tipper truck at a work site, with workers in hi-vis vests around it. The shot is blurry."),
    ("rubble-truck", "Rubble truck", "Industrial", "Construction", DESCRIPTIVE, "A dump truck seen from above. The shot is very blurry, so details are hard to make out."),
    ("bulldozer", "Bulldozer", "Industrial", "Construction", DESCRIPTIVE, "Shown here as GTA V's tracked bulldozer. A bulldozer has not been seen in GTA VI footage yet."),
    ("gta-v-cement-mixer", "Cement mixer (GTA V)", "Industrial", "Construction", DESCRIPTIVE, "GTA V's cement mixer, shown for comparison. For the GTA VI version, see the cement mixer under Commercial."),
]
IMG_CREDIT["bulldozer"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["gta-v-cement-mixer"] = "Image: GTA V screenshot, for comparison"
VEHICLE_CARDS += [
    ("tank", "Tank", "Military", "Tank", DESCRIPTIVE, "Shown here as GTA V's desert-camo battle tank. A tank has not been seen in GTA VI footage yet, but every recent GTA has had one."),
]
IMG_CREDIT["tank"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("green-superbike", "Green superbike", "Bike", "Sportbike", DESCRIPTIVE, "A green-and-white superbike with race numbers, with a man in a tank top standing beside it."),
    ("white-superbike", "White superbike", "Bike", "Sportbike", DESCRIPTIVE, "A white superbike with pink wheels, parked on a neon-lit street."),
    ("yellow-sportbike", "Yellow sportbike", "Bike", "Sportbike", DESCRIPTIVE, "A woman in a leather jacket sits on a yellow sportbike outside a liquor bar at night."),
    ("lime-sportbike", "Lime sportbike", "Bike", "Sportbike", DESCRIPTIVE, "A rider on a lime-green sportbike next to a pink one at a street meet-up."),
    ("teal-sportbike", "Sportbike", "Bike", "Sportbike", DESCRIPTIVE, "Two riders on a sportbike outside a cafe, in a teal-tinted shot."),
    ("street-bike", "Street bike", "Bike", "Sportbike", DESCRIPTIVE, "A dark naked street bike parked by a wall. The shot is blurry."),
    ("touring-cruiser", "Touring cruiser", "Bike", "Cruiser", DESCRIPTIVE, "A heavy touring motorcycle ridden by a biker in a club vest."),
    ("red-cruiser", "Red cruiser", "Bike", "Cruiser", DESCRIPTIVE, "A red cruiser with a big chrome headlight, ridden under a blue sky."),
    ("chopper", "Chopper", "Bike", "Cruiser", DESCRIPTIVE, "A long-fork chopper parked at night with bikers standing around it."),
    ("tattoo-shop-motorcycle", "Tattoo shop motorcycle", "Bike", "Cruiser", DESCRIPTIVE, "A motorcycle parked outside a neon-lit tattoo shop at night."),
    ("bobber", "Bobber", "Bike", "Cruiser", DESCRIPTIVE, "Shown here as a GTA V bobber-style bike in blue and white. Not seen in GTA VI yet."),
    ("muddy-dirt-bike", "Muddy dirt bike", "Bike", "Dirt bike", DESCRIPTIVE, "A rider on a mud-caked dirt bike, splashing through the swamp."),
    ("neon-dirt-bike", "Neon dirt bike", "Bike", "Dirt bike", DESCRIPTIVE, "A pink-and-black dirt bike carrying two riders through a smoky crowd."),
    ("scrambler", "Scrambler", "Bike", "Dirt bike", DESCRIPTIVE, "An olive-green scrambler with knobbly tyres, parked by a teal garage door."),
    ("moped", "Moped", "Bike", "Scooter", DESCRIPTIVE, "A black moped ridden along a palm-lined street."),
    ("retro-scooter", "Retro scooter", "Bike", "Scooter", DESCRIPTIVE, "A mint-green retro scooter on a dark street."),
    ("mobility-scooter", "Mobility scooter", "Bike", "Scooter", DESCRIPTIVE, "A blue three-wheel mobility scooter ridden by an older man in a bright shirt."),
    ("police-motorcycle", "Police motorcycle", "Bike", "Police", DESCRIPTIVE, "Shown here as GTA V's police motorcycle. A police bike has not been seen in GTA VI footage yet."),
]
IMG_CREDIT["bobber"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["police-motorcycle"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("vapid-ganado", "Vapid Ganado", "Car", "Muscle", OFFICIAL, "A yellow car-based pickup with a striped hood scoop, drifting along the seafront. The Ultimate Edition includes a Vapid Ganado Retro Build at Jason's safehouse."),
    ("buccaneer", "Buccaneer", "Car", "Lowrider", ON_HULL, "A green metal-flake lowrider convertible with gold trim, gold wire wheels and \"Buccaneer\" on the grille, parked by the bay."),
    ("deviant", "Deviant", "Car", "Muscle", ON_HULL, "A muscle car in a stars-and-stripes flag livery, with \"Deviant\" script on the side."),
    ("red-muscle-coupe", "Red muscle coupe", "Car", "Muscle", DESCRIPTIVE, "A 1970s-style red muscle coupe with a shaker hood, parked by a fire hydrant."),
    ("red-widebody-muscle-car", "Red modern muscle car", "Car", "Muscle", DESCRIPTIVE, "A red modern muscle coupe with a wide stance, rolling through traffic."),
    ("modern-muscle-car", "Grey modern muscle car", "Car", "Muscle", DESCRIPTIVE, "A dark grey modern muscle coupe crossing an intersection."),
    ("muscle-sedan", "Muscle sedan", "Car", "Muscle", DESCRIPTIVE, "A grey four-door muscle sedan with LED headlights, driving down a residential street."),
    ("black-muscle-car", "Black muscle car", "Car", "Muscle", DESCRIPTIVE, "A black muscle car with a gold stripe and wide tail lights. The shot is blurred."),
    ("striped-muscle-car", "Striped muscle car", "Car", "Muscle", DESCRIPTIVE, "A red muscle car with black stripes, parked in the dirt by a wooden shack. The shot is blurry."),
    ("airborne-muscle-car", "Airborne muscle car", "Car", "Muscle", DESCRIPTIVE, "A red muscle car flying through the air with its headlights blazing."),
    ("night-muscle-car", "Muscle car at night", "Car", "Muscle", DESCRIPTIVE, "A muscle car's headlights glaring through the dark. The car itself is hard to make out."),
    ("pinstriped-lowrider", "Pinstriped lowrider", "Car", "Lowrider", DESCRIPTIVE, "A blue lowrider with pinstriped paint at a busy street car meet."),
    ("blue-donk", "Blue donk", "Car", "Custom", DESCRIPTIVE, "A blue classic sedan on oversized chrome wheels, kicking up tyre smoke."),
    ("gold-front-classic", "Gold-front classic", "Car", "Classic", DESCRIPTIVE, "A classic car with a gold front end, blurred by motion as it passes."),
    ("pink-classic-convertible", "Pink classic convertible", "Car", "Classic", DESCRIPTIVE, "A faded pink 1960s-style convertible cruising past white arched buildings."),
    ("maroon-coupe", "Maroon coupe", "Car", "Classic", DESCRIPTIVE, "A maroon coupe driving along a quiet road at dusk."),
    ("patriot-race-car", "Patriot race car", "Car", "Race car", DESCRIPTIVE, "A black number 18 race car in Patriot Beer livery, racing in a pack. Along with the Takio car, a strong hint of circuit racing."),
    ("purple-hi-rider", "Purple hi-rider", "Car", "Custom", DESCRIPTIVE, "Artwork of a purple classic on lifted suspension and gold wheels, with a 305 plate."),
    ("hot-rod", "Hot rod", "Car", "Classic", DESCRIPTIVE, "Shown here as GTA V's red hot rod. Not seen in GTA VI yet."),
    ("minivan", "Minivan (GTA V)", "Car", "Van", DESCRIPTIVE, "Shown here as GTA V's two-tone minivan. Not seen in GTA VI yet."),
]
IMG_CREDIT["purple-hi-rider"] = "Artwork, source unconfirmed"
IMG_CREDIT["hot-rod"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["minivan"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("red-classic-convertible", "Red classic convertible", "Car", "Classic", DESCRIPTIVE, "Jason drives a red classic convertible along a coastal road, with Lucia beside him holding a pistol."),
    ("teal-fastback", "Teal fastback", "Car", "Muscle", DESCRIPTIVE, "A teal classic fastback with a brown side stripe and a rear wing."),
    ("red-hood-classic", "Red-hood classic", "Car", "Muscle", DESCRIPTIVE, "A grey classic with a red hood and round headlights, cruising past a roadside sign."),
    ("silver-muscle-convertible", "Silver muscle convertible", "Car", "Muscle", DESCRIPTIVE, "A modern silver muscle convertible with two people inside, parked at the roadside."),
    ("pink-donk", "Pink donk", "Car", "Custom", DESCRIPTIVE, "A hot pink classic coupe on big custom wheels at a street car meet."),
    ("cream-classic", "Cream classic", "Car", "Classic", DESCRIPTIVE, "A close-up of a cream classic car rushing past. The shot is blurred."),
    ("orange-muscle-coupe", "Orange muscle coupe", "Car", "Muscle", DESCRIPTIVE, "Shown here as GTA V's orange muscle coupe with a white stripe. Not seen in GTA VI yet."),
    ("grey-classic-coupe", "Grey classic coupe", "Car", "Muscle", DESCRIPTIVE, "Shown here as GTA V's grey classic coupe. Not seen in GTA VI yet."),
]
IMG_CREDIT["orange-muscle-coupe"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["grey-classic-coupe"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("vapid-dominator-buggy", "'67 Vapid Dominator Buggy", "Off-road", "Buggy", OFFICIAL, "A lifted classic muscle car turned mud buggy, with roof lights and racing stripes, tearing through a muddy trail. It comes with the Ultimate Edition, along with Paradise Garage."),
    ("reclaimer", "Reclaimer", "Off-road", "Pickup", ON_HULL, "A silver full-size pickup with \"Reclaimer\" across the tailgate, driving down the highway."),
    ("off-road-pickup", "Off-road pickup", "Off-road", "Pickup", DESCRIPTIVE, "A grey off-road pickup with a black hood stripe, parked next to a man in a work shirt."),
    ("grey-pickup", "Grey pickup", "Off-road", "Pickup", DESCRIPTIVE, "A big grey pickup rolling through city traffic."),
    ("silver-pickup", "Silver pickup", "Off-road", "Pickup", DESCRIPTIVE, "A silver four-door pickup crossing an intersection."),
    ("two-tone-pickup", "Two-tone pickup", "Off-road", "Pickup", DESCRIPTIVE, "A red-and-white classic pickup covered in bumper stickers, carrying two men in cowboy hats."),
    ("lifted-classic-pickup", "Lifted classic pickup", "Off-road", "Pickup", DESCRIPTIVE, "A cream lifted classic pickup with roof lights, driving down a country road."),
    ("lifted-lime-pickup", "Lifted lime pickup", "Off-road", "Pickup", DESCRIPTIVE, "A lime-green pickup on huge off-road tyres, parked under red light."),
    ("orange-pickup", "Orange pickup", "Off-road", "Pickup", DESCRIPTIVE, "An orange pickup glimpsed through a haze. The shot is very blurry."),
    ("classic-suv", "Classic SUV", "Off-road", "SUV", DESCRIPTIVE, "A dark brown boxy SUV splashing through a puddle past white arches."),
    ("white-4x4", "White 4x4", "Off-road", "SUV", DESCRIPTIVE, "A white 4x4 with people in front of it. The shot is very blurry."),
    ("military-style-4x4", "Military-style 4x4", "Off-road", "SUV", DESCRIPTIVE, "Shown here as GTA V's red military-style 4x4 with a grille guard. Not seen in GTA VI yet."),
    ("canis-4x4", "Canis 4x4", "Off-road", "SUV", DESCRIPTIVE, "A green lifted 4x4 with \"Canis\" on the grille, shown as GTA Online promo art. Not seen in GTA VI yet."),
    ("monster-truck", "Monster truck", "Off-road", "Monster truck", DESCRIPTIVE, "A monster truck in a flag livery, blurred in motion. Monster truck racing is one of the reported activities."),
    ("six-wheel-off-roader", "Six-wheel off-roader", "Off-road", "Monster truck", DESCRIPTIVE, "A large six-wheel off-road vehicle in an orange haze. The shot is very blurry."),
    ("quad-bike", "Quad bike", "Off-road", "ATV", DESCRIPTIVE, "A rider in a helmet launching a lime-green quad bike into the air."),
    ("beach-atv", "Beach ATV", "Off-road", "ATV", DESCRIPTIVE, "A red utility ATV with racks, parked on the beach."),
    ("lime-buggy", "Lime buggy", "Off-road", "Buggy", DESCRIPTIVE, "A lime-green off-road buggy kicking up dirt. The shot is blurry."),
    ("beach-bug", "Beach bug", "Off-road", "Buggy", DESCRIPTIVE, "Shown here as GTA V's orange off-road beetle with big tyres. Not seen in GTA VI yet."),
    ("beach-vehicle", "Beach vehicle", "Off-road", "Buggy", DESCRIPTIVE, "Two beachgoers walk in front of a blue vehicle on the sand. The vehicle is too blurred to identify."),
]
for _s in ["military-style-4x4", "beach-bug"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["canis-4x4"] = "Image: GTA Online artwork, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("mud-run-pickup", "Mud-run pickup", "Off-road", "Pickup", DESCRIPTIVE, "A lifted red pickup with roof lights and a snorkel, with a mud-covered couple leaning on it at an off-road meet."),
    ("green-pickup", "Green pickup", "Off-road", "Pickup", DESCRIPTIVE, "A green pickup on a street, behind a cyclist and a dog."),
]
VEHICLE_CARDS += [
    ("stunt-biplane", "Stunt biplane", "Aircraft", "Plane", DESCRIPTIVE, "A pink biplane in a crypto-coin livery, with a wing walker holding a smoke flare as it flies over the beach."),
    ("seaplane", "Seaplane", "Aircraft", "Plane", DESCRIPTIVE, "A white-and-yellow floatplane flying low over turquoise water near the coast."),
    ("crop-duster", "Crop duster", "Aircraft", "Plane", DESCRIPTIVE, "A crop-dusting plane banking low through a dusty sky."),
    ("light-plane", "Light plane", "Aircraft", "Plane", DESCRIPTIVE, "A small high-wing propeller plane in a pale sky."),
    ("twin-prop-plane", "Twin-prop plane", "Aircraft", "Plane", DESCRIPTIVE, "A small twin-propeller plane among the clouds. The shot is blurry."),
    ("business-jet", "Business jet", "Aircraft", "Jet", DESCRIPTIVE, "A twin-engine business jet climbing at sunset, seen from below."),
    ("private-jet", "Private jet", "Aircraft", "Jet", DESCRIPTIVE, "A private jet parked outside a hangar at dusk, with another behind it."),
    ("autograph-jet", "Autograph jet", "Aircraft", "Jet", DESCRIPTIVE, "A black-and-gold private jet with \"Autograph\" on the tail, seen through an airport lounge window."),
    ("jumbo-jet", "Jumbo jet", "Aircraft", "Jet", DESCRIPTIVE, "A four-engine airliner climbing past the clouds."),
    ("blimp", "Blimp", "Aircraft", "Airship", DESCRIPTIVE, "A white blimp floating over an island off the coast."),
]
VEHICLE_CARDS += [
    ("green-luxury-sedan", "Green luxury sedan", "Car", "Sedan", DESCRIPTIVE, "A metallic green full-size sedan with a big chrome grille, parked by a colourful mural."),
    ("red-luxury-sedan", "Red luxury sedan", "Car", "Sedan", DESCRIPTIVE, "A red luxury sedan on chrome wire wheels, with people dancing on it under a pink awning."),
    ("black-luxury-sedan", "Black luxury sedan", "Car", "Sedan", DESCRIPTIVE, "A black luxury sedan with a diamond badge, sliding sideways down a city street."),
    ("party-sport-sedan", "Party sport sedan", "Car", "Sedan", DESCRIPTIVE, "A dark four-ring-style sport sedan with dancers standing on it at a street party."),
    ("pink-stanier", "Pink sedan", "Car", "Sedan", DESCRIPTIVE, "A pink sedan seen from above under purple light, with people dancing on its roof."),
    ("blue-luxury-sedan", "Blue luxury sedan", "Car", "Sedan", DESCRIPTIVE, "A long blue classic luxury sedan with its door open, on a street at night with a fire behind it."),
    ("blue-sedan", "Blue sedan", "Car", "Sedan", DESCRIPTIVE, "A blue 1990s-style sedan driving past shops."),
    ("white-90s-sedan", "White 90s sedan", "Car", "Sedan", DESCRIPTIVE, "A white 1990s-style four-door sedan parked at the roadside."),
    ("white-sedan", "White sedan", "Car", "Sedan", DESCRIPTIVE, "A white mid-size sedan crossing an intersection."),
    ("silver-sedan", "Silver sedan", "Car", "Sedan", DESCRIPTIVE, "A silver modern sedan on the highway."),
    ("beige-sedan", "Beige sedan", "Car", "Sedan", DESCRIPTIVE, "A beige 1990s-style sedan pulling out by a white fence."),
    ("grey-sedan", "Grey sedan", "Car", "Sedan", DESCRIPTIVE, "A grey modern sedan turning across a street."),
    ("dark-sedan", "Dark sedan", "Car", "Sedan", DESCRIPTIVE, "A dark sedan seen from above under red light."),
    ("sedan-on-lift", "Sedan on a lift", "Car", "Sedan", DESCRIPTIVE, "A red sedan raised on a garage lift while a mechanic works below. Possibly a hint of a mod shop or repair garage."),
    ("grey-police-style-sedan", "Grey LED-light sedan", "Car", "Sedan", DESCRIPTIVE, "A grey sedan with LED headlights in traffic. The shot is blurry."),
    ("maroon-sedan", "Maroon sedan", "Car", "Sedan", DESCRIPTIVE, "A maroon sedan in traffic. The shot is blurry."),
    ("wood-panel-wagon", "Wood-panel wagon", "Car", "Wagon", DESCRIPTIVE, "A brown station wagon with wood-panel sides, in a busy street scene."),
    ("blue-wagon", "Blue wagon", "Car", "Wagon", DESCRIPTIVE, "Shown here as GTA V's blue station wagon. Not seen in GTA VI yet."),
    ("cream-wagon", "Cream wagon", "Car", "Wagon", DESCRIPTIVE, "Shown here as GTA V's cream station wagon with a roof rack. Not seen in GTA VI yet."),
    ("red-gta-iv-sedan", "Red sport sedan", "Car", "Sedan", DESCRIPTIVE, "Shown here as a red sport sedan from GTA IV. Not seen in GTA VI yet."),
]
for _s in ["blue-wagon", "cream-wagon"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["red-gta-iv-sedan"] = "Image: GTA IV screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("vapid-stanier-55", "'55 Vapid Stanier", "Car", "Classic", OFFICIAL, "A yellow-and-white 1950s sedan with chrome trim and \"Stanier\" script on the door, cruising a neon-lit street at night with Jason and Lucia inside. It comes in the Vintage Vice City Pack with any edition bought by launch day."),
    ("white-compact-sedan", "White compact sedan", "Car", "Sedan", DESCRIPTIVE, "A white compact sedan with a four-ring-style badge, driving down a city street."),
    ("bronze-sedan", "Bronze sedan", "Car", "Sedan", DESCRIPTIVE, "A bronze compact sedan with LED running lights, crossing an intersection."),
    ("night-sedan", "Sedan at night", "Car", "Sedan", DESCRIPTIVE, "A dark sedan in night traffic, with its tail lights glowing. The shot is blurry."),
    ("red-light-wagon", "Wagon in red light", "Car", "Wagon", DESCRIPTIVE, "A dark wagon sliding through a red-lit street. The shot is blurry."),
]
VEHICLE_CARDS += [
    ("sedan-taxi", "Taxi", "Service", "Taxi", DESCRIPTIVE, "An orange taxi with a Honeyz advert on the roof and doors, driving along a seafront road."),
    ("minivan-taxi", "Minivan taxi", "Service", "Taxi", DESCRIPTIVE, "An orange minivan taxi with a roof light, passing through a neon-lit street at night."),
    ("orange-suv-taxi", "Orange SUV", "Service", "Taxi", DESCRIPTIVE, "An orange SUV, possibly a taxi, in traffic behind a dark sedan. The shot is soft."),
    ("city-bus", "City bus", "Service", "Bus", DESCRIPTIVE, "A white-and-blue city bus full of passengers, seen from above."),
    ("vice-city-coach", "Vice City coach", "Service", "Bus", DESCRIPTIVE, "A green-and-blue coach with \"Vice City\" painted on the side, turning at a junction."),
    ("shuttle-bus", "Shuttle bus", "Service", "Bus", DESCRIPTIVE, "A white shuttle bus with people getting off by the roadside."),
    ("airport-bus", "Airport bus", "Service", "Bus", DESCRIPTIVE, "A white airport bus seen through a terminal window."),
    ("metrorail", "Metrorail train", "Service", "Train", DESCRIPTIVE, "An elevated metro train running along a viaduct above the streets."),
    ("metromover", "People mover", "Service", "Train", DESCRIPTIVE, "A small elevated people-mover car on a raised track. The shot is blurry."),
    ("passenger-train", "Passenger train", "Service", "Train", DESCRIPTIVE, "A long passenger train with lit windows, running past a town at night."),
    ("freight-train", "Freight train", "Service", "Train", DESCRIPTIVE, "A yellow freight locomotive crossing a steel bridge."),
    ("caged-truck", "Caged off-road truck", "Service", "Utility", DESCRIPTIVE, "Shown here as GTA V's rusty caged off-road truck. Not seen in GTA VI yet."),
]
IMG_CREDIT["caged-truck"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("buffalo", "Buffalo", "Car", "Sports", ON_HULL, "A dark sedan with \"Buffalo\" across the open boot lid, with Lucia looking into a trunk that holds a person."),
    ("street-supercars", "Street supercars", "Car", "Sports", DESCRIPTIVE, "A pink supercar in the foreground, with a lime-green and a teal sports car parked behind it on a palm-lined street."),
    ("green-sports-car", "Green sports car", "Car", "Sports", DESCRIPTIVE, "A green mid-engine sports car with a rear wing, seen from above on a sunny road."),
    ("blue-striped-roadster", "Blue striped roadster", "Car", "Sports", DESCRIPTIVE, "A blue roadster with a white racing stripe, parked at a busy kerb."),
    ("sky-blue-sports-convertible", "Sky-blue convertible", "Car", "Sports", DESCRIPTIVE, "A sky-blue rear-engine sports convertible, seen from behind in traffic."),
    ("silver-sports-coupe", "Silver sports coupe", "Car", "Sports", DESCRIPTIVE, "A silver mid-engine sports coupe parked on a busy street."),
    ("silver-classic-sports-car", "Silver classic sports car", "Car", "Sports", DESCRIPTIVE, "A silver rear-engine classic sports car seen from above."),
    ("grey-gt-coupe", "Grey GT coupe", "Car", "Sports", DESCRIPTIVE, "A dark grey four-door GT coupe on a city street."),
    ("white-sportback", "White sportback", "Car", "Sports", DESCRIPTIVE, "A white four-ring-style sportback in traffic. The shot is blurry."),
    ("red-sports-convertible", "Red sports convertible", "Car", "Sports", DESCRIPTIVE, "A red front-engine sports convertible driving past. The shot is blurry."),
    ("blurry-green-sports-car", "Green sports car (blurry)", "Car", "Sports", DESCRIPTIVE, "A green sports car seen from far away. The shot is very blurry."),
    ("vb-race-car", "VB race car", "Car", "Race car", DESCRIPTIVE, "A white race car with a big rear wing and sponsor decals, on the grid with the Takio and number 18 cars."),
    ("kemukawa-tuner", "Kemukawa tuner", "Car", "Tuner", DESCRIPTIVE, "A sticker-bombed Japanese tuner car with round pink tail lights and underglow, at a night street meet."),
    ("80s-hatchback", "80s hatchback", "Car", "Compact", DESCRIPTIVE, "A battered 1980s hatchback parked on a lawn, with a man sitting against it."),
    ("80s-coupe", "80s coupe", "Car", "Tuner", DESCRIPTIVE, "A grey 1980s coupe parked at the roadside."),
    ("camo-wrap-sports-car", "Camo-wrap sports car", "Car", "Sports", DESCRIPTIVE, "A mid-engine sports car in a pink and teal camo wrap, parked by the water in front of the skyline."),
    ("orange-speedster", "Orange speedster", "Car", "Sports", DESCRIPTIVE, "Shown here as GTA V's orange open-top speedster. Not seen in GTA VI yet."),
    ("red-gt-coupe", "Red GT coupe", "Car", "Sports", DESCRIPTIVE, "Shown here as GTA V's red grand tourer by the sea. Not seen in GTA VI yet."),
    ("red-shooting-brake", "Red shooting brake", "Car", "Sports", DESCRIPTIVE, "Shown here as GTA V's red shooting-brake sports car. Not seen in GTA VI yet."),
    ("blue-sport-sedan", "Blue sport sedan", "Car", "Sedan", DESCRIPTIVE, "Shown here as GTA V's blue sport sedan. Not seen in GTA VI yet."),
]
for _s in ["orange-speedster", "red-gt-coupe", "red-shooting-brake", "blue-sport-sedan"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
IMG_CREDIT["camo-wrap-sports-car"] = "Image: source unconfirmed"
VEHICLE_CARDS += [
    ("bronze-crossover-hatch", "Bronze sport hatch", "Car", "Sports", DESCRIPTIVE, "A bronze sporty hatchback with a raised stance and quad exhausts, seen from above on the highway."),
    ("red-gt-sedan", "Red GT sedan", "Car", "Sports", DESCRIPTIVE, "A red four-door GT sedan on custom wheels, crossing a palm-lined street with a police car behind."),
    ("teal-sports-coupe", "Teal sports coupe", "Car", "Sports", DESCRIPTIVE, "A teal sports coupe seen from above, blurred by motion."),
    ("night-livery-coupe", "Livery coupe at night", "Car", "Tuner", DESCRIPTIVE, "A coupe with red and white livery behind a fence at night. The shot is very dark and blurry."),
    ("green-sedan-above", "Green sport sedan", "Car", "Tuner", DESCRIPTIVE, "A green sport sedan seen from directly above, with its door open."),
    ("dark-sport-sedan", "Dark sport sedan", "Car", "Sports", DESCRIPTIVE, "A dark grey sport sedan driving away down a city street."),
    ("blue-electric-gt", "Blue GT", "Car", "Sports", DESCRIPTIVE, "A blue sporty GT car in traffic. The shot is blurry."),
    ("black-gt-night", "Black GT at night", "Car", "Sports", DESCRIPTIVE, "A black sports car in front of neon-lit bars at night."),
    ("pink-spotted-coupe", "Pink spotted coupe", "Car", "Sports", DESCRIPTIVE, "A pale pink coupe with paw-print style decals on the hood, seen through a windscreen."),
    ("white-electric-coupe", "White sports coupe", "Car", "Sports", DESCRIPTIVE, "A white sports coupe in a crowded scene. The shot is blurry."),
]
VEHICLE_CARDS += [
    ("white-wedge-sports-car", "White wedge sports car", "Car", "Sports classic", DESCRIPTIVE, "A white 1980s-style wedge sports car with red stripes, parked outside a curved hotel at dusk. It may be the '95 Grotti Cheetah from the Ultimate Edition, but that is not confirmed."),
    ("green-classic-roadster", "Green classic roadster", "Car", "Sports classic", DESCRIPTIVE, "A green 1960s-style roadster on the beachfront, with a couple leaning on it."),
    ("number-36-classic", "Number 36 classic", "Car", "Sports classic", DESCRIPTIVE, "A red classic racer with a white stripe and number 36 on the door, seen up close."),
    ("red-80s-convertible", "Red 80s convertible", "Car", "Sports classic", DESCRIPTIVE, "A red 1980s-style convertible cruising across a causeway with the skyline behind."),
    ("vb-wedge-supercar", "VB wedge supercar", "Car", "Sports classic", DESCRIPTIVE, "A purple wedge-shaped supercar in VB racing livery with blue underglow, at night."),
    ("gold-donk", "Gold-trim donk", "Car", "Custom", DESCRIPTIVE, "A mint-green classic coupe with a gold grille, gold bumpers and huge gold wheels, parked by the bay."),
    ("teal-50s-coupe", "Teal 50s coupe", "Car", "Sports classic", DESCRIPTIVE, "Shown here as GTA V's teal 1950s coupe. Not seen in GTA VI yet."),
]
IMG_CREDIT["teal-50s-coupe"] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("orange-hypercar", "Orange hypercar", "Car", "Supercar", DESCRIPTIVE, "An orange mid-engine hypercar with a huge rear wing and gold wheels, parked by the bay with the skyline behind."),
    ("police-supercar", "Police supercar", "Car", "Supercar", DESCRIPTIVE, "A black-and-white Vice Beach police supercar numbered #911, with a light bar and red underglow."),
    ("lime-hypercar", "Lime hypercar", "Car", "Supercar", DESCRIPTIVE, "A lime-green hypercar with a white side stripe and rear wing, on a sunny street of hotels."),
    ("orange-wedge-hypercar", "Orange wedge hypercar", "Car", "Supercar", DESCRIPTIVE, "An orange hypercar with a sharp wedge tail, on a wet neon-lit street at night."),
    ("lime-supercar", "Lime supercar", "Car", "Supercar", DESCRIPTIVE, "A lime-green supercar with gold wheels, waiting at a crossing."),
    ("red-supercar", "Red supercar", "Car", "Supercar", DESCRIPTIVE, "A red supercar with gold wheels, passing a row of shops. The shot is blurry."),
]
VEHICLE_CARDS += [
    ("blue-luxury-suv", "Blue luxury SUV", "Car", "SUV", DESCRIPTIVE, "A slate-blue luxury SUV with a panoramic roof, seen from above on the highway next to a taxi."),
    ("black-luxury-suv", "Black luxury SUV", "Car", "SUV", DESCRIPTIVE, "A black luxury SUV pulling away down a busy city street."),
    ("teal-luxury-suv", "Teal luxury SUV", "Car", "SUV", DESCRIPTIVE, "A teal luxury SUV with its boot open, parked by a mural with two men and a sportbike beside it."),
    ("silver-luxury-suv", "Silver luxury SUV", "Car", "SUV", DESCRIPTIVE, "A silver full-size luxury SUV with a big chrome grille, driving past palms."),
    ("grey-full-size-suv", "Grey full-size SUV", "Car", "SUV", DESCRIPTIVE, "A dark grey full-size luxury SUV parked behind traffic cones."),
    ("champagne-full-size-suv", "Champagne full-size SUV", "Car", "SUV", DESCRIPTIVE, "A champagne-coloured full-size SUV driving past a pedestrian crossing sign."),
    ("dark-muscle-suv", "Dark sport SUV", "Car", "SUV", DESCRIPTIVE, "A dark three-row sport SUV kicking up tyre smoke at a junction."),
    ("brown-suv", "Brown SUV", "Car", "SUV", DESCRIPTIVE, "A brown mid-size SUV in a hazy, sun-filtered shot."),
    ("green-suv", "Green SUV", "Car", "SUV", DESCRIPTIVE, "A dark green SUV seen from behind in traffic."),
    ("grey-suv", "Grey SUV", "Car", "SUV", DESCRIPTIVE, "A grey mid-size SUV crossing an intersection."),
    ("silver-90s-suv", "Silver 90s SUV", "Car", "SUV", DESCRIPTIVE, "A silver 1990s-style SUV in a busy street. The shot is blurry."),
    ("night-suv", "SUV at night", "Car", "SUV", DESCRIPTIVE, "An SUV with smoke around it on a dark street at night."),
    ("white-crossover", "White crossover", "Car", "SUV", DESCRIPTIVE, "A white crossover behind a man in a leather jacket. The shot is blurry."),
    ("white-sport-suv", "White sport SUV", "Car", "SUV", DESCRIPTIVE, "A white sport SUV at dusk. The shot is dark and blurry."),
    ("white-suv-blurry", "White SUV", "Car", "SUV", DESCRIPTIVE, "A white SUV glimpsed through traffic. The shot is very blurry."),
    ("striped-classic-4x4", "Striped classic 4x4", "Off-road", "SUV", DESCRIPTIVE, "A cream classic 4x4 with orange stripes, splashing through mud at night."),
    ("boxy-4x4", "Boxy 4x4", "Off-road", "SUV", DESCRIPTIVE, "A dark boxy 4x4 parked outside a pawn shop at night."),
    ("red-compact-4x4", "Red compact 4x4", "Off-road", "SUV", DESCRIPTIVE, "A small red 4x4 seen from above. The shot is blurry."),
    ("tan-pickup-truck", "Tan pickup", "Off-road", "Pickup", DESCRIPTIVE, "A tan crew-cab pickup crossing a junction as a woman walks past."),
    ("illustrated-suv", "Illustrated SUV", "Car", "SUV", DESCRIPTIVE, "A cream SUV in Rockstar's flat illustrated artwork style, parked outside a store."),
]
VEHICLE_CARDS += [
    ("olive-super-suv", "Olive super SUV", "Car", "SUV", DESCRIPTIVE, "An olive-green high-performance SUV with sharp LED headlights, driving through traffic."),
    ("navy-sport-suv", "Navy sport SUV", "Car", "SUV", DESCRIPTIVE, "A navy sport SUV seen from behind on a city street."),
    ("compact-crossover", "Compact crossover", "Car", "SUV", DESCRIPTIVE, "A dark compact crossover passing an orange traffic barrel."),
    ("dark-crossover", "Dark crossover", "Car", "SUV", DESCRIPTIVE, "A dark crossover crossing a junction. The shot is slightly blurred."),
    ("neon-street-suv", "SUV on a neon street", "Car", "SUV", DESCRIPTIVE, "An SUV on a busy neon-lit street at night. The shot is very blurry."),
]
VEHICLE_CARDS += [
    ("heavy-tow-truck", "Heavy tow truck", "Utility", "Tow truck", DESCRIPTIVE, "A dark blue heavy-duty tow truck with a boom, parked on a city street."),
    ("pickup-tow-truck", "Pickup tow truck", "Utility", "Tow truck", DESCRIPTIVE, "A battered old pickup fitted with a tow rig, parked in front of a flag mural."),
    ("bucket-truck", "Bucket truck", "Utility", "Utility truck", DESCRIPTIVE, "A white utility truck with an aerial bucket arm, parked at a junction."),
    ("pipe-hauler", "Pipe hauler", "Utility", "Utility truck", DESCRIPTIVE, "A semi hauling a load of large pipes along a canyon road, with motorbikes alongside."),
    ("forklift", "Forklift", "Utility", "Forklift", DESCRIPTIVE, "A small forklift seen from high above on a loading area."),
    ("blurry-forklift", "Forklift (close-up)", "Utility", "Forklift", DESCRIPTIVE, "A forklift seen through a car window. The shot is very blurry."),
    ("night-utility-vehicle", "Utility vehicle at night", "Utility", "Utility truck", DESCRIPTIVE, "A dark vehicle against city lights at night. It is too dark and blurry to identify."),
    ("red-work-pickup", "Red work pickup", "Utility", "Pickup", DESCRIPTIVE, "Shown here as GTA V's red heavy-duty work pickup. Not seen in GTA VI yet."),
    ("tractor", "Tractor", "Utility", "Farm", DESCRIPTIVE, "Shown here as GTA V's red farm tractor with yellow wheels. Not seen in GTA VI yet."),
]
for _s in ["red-work-pickup", "tractor"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("hotel-shuttle-van", "Hotel shuttle van", "Van", "Passenger van", DESCRIPTIVE, "A white high-roof passenger van with Banner Hotel &amp; Spa branding, outside a department store."),
    ("wrapped-van", "Wrapped van", "Van", "Passenger van", DESCRIPTIVE, "A silver-and-sky-blue van with a business wrap, seen from above."),
    ("dark-cargo-van", "Dark cargo van", "Van", "Cargo van", DESCRIPTIVE, "A dark modern cargo van with LED headlights, partly hidden behind palms."),
    ("work-van", "Work van", "Van", "Cargo van", DESCRIPTIVE, "A grey full-size work van with a company livery, parked at the kerb."),
    ("roof-rack-van", "Roof-rack van", "Van", "Cargo van", DESCRIPTIVE, "A dark van with a ladder rack driving down a street at night."),
    ("step-van", "Step van", "Van", "Delivery van", DESCRIPTIVE, "A white step van, like a parcel or bread truck, driving down the highway."),
    ("night-van", "Van at night", "Van", "Cargo van", DESCRIPTIVE, "A van with its headlights on at night. The shot is very blurry."),
    ("minivan-above", "Minivan", "Van", "Minivan", DESCRIPTIVE, "A dark minivan crossing an intersection, seen from high above."),
    ("motorhome-blurry", "Motorhome", "Van", "Motorhome", DESCRIPTIVE, "A cream motorhome in a parking lot. The shot is very blurry."),
    ("pickup-with-jet-ski", "Pickup with jet ski", "Van", "Pickup", DESCRIPTIVE, "A silver pickup towing a jet ski on a trailer down a residential street."),
    ("heavy-duty-pickup", "Heavy-duty pickup", "Van", "Pickup", DESCRIPTIVE, "A white heavy-duty work truck parked behind another pickup."),
    ("flatbed-pickup", "Flatbed pickup", "Van", "Pickup", DESCRIPTIVE, "A dark blue classic pickup with a slatted flatbed."),
    ("brown-classic-pickup", "Brown classic pickup", "Van", "Pickup", DESCRIPTIVE, "A brown 1980s-style pickup parked by a wooden fence."),
    ("green-classic-jeep-pickup", "Green classic 4x4 pickup", "Van", "Pickup", DESCRIPTIVE, "A green classic open-top 4x4 pickup parked by a pool, with a woman in a red outfit beside it."),
    ("tuckers-pickup", "Tuckers pickup", "Van", "Pickup", DESCRIPTIVE, "A white pickup with Tuckers branding on the tailgate, parked in a grassy yard at dusk."),
    ("delivery-pickup", "Delivery pickup", "Van", "Pickup", DESCRIPTIVE, "A white pickup loaded with boxes, seen past a store doorway."),
    ("teal-pickup-blurry", "Teal pickup", "Van", "Pickup", DESCRIPTIVE, "A teal pickup seen behind power lines. The shot is very blurry."),
    ("white-pickup-blurry", "White pickup", "Van", "Pickup", DESCRIPTIVE, "A white pickup in traffic, seen from inside a car. The shot is very blurry."),
    ("blue-minivan", "Blue minivan", "Van", "Minivan", DESCRIPTIVE, "Shown here as GTA V's blue minivan. Not seen in GTA VI yet."),
    ("motorhome", "Motorhome (GTA V)", "Van", "Motorhome", DESCRIPTIVE, "Shown here as GTA V's camper motorhome. Not seen in GTA VI yet."),
]
for _s in ["blue-minivan", "motorhome"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
VEHICLE_CARDS += [
    ("red-heavy-duty-pickup", "Red heavy-duty pickup", "Van", "Pickup", DESCRIPTIVE, "A red-and-white heavy-duty pickup with a chrome grille, on a wet street."),
    ("company-van", "Company van", "Van", "Cargo van", DESCRIPTIVE, "A white full-size van with company lettering, seen from above in a parking lot."),
    ("classic-van", "Classic van", "Van", "Cargo van", DESCRIPTIVE, "A 1970s-style van with a stripe down the side, backing into a loading dock."),
    ("white-van-red-light", "White van", "Van", "Cargo van", DESCRIPTIVE, "A white van in a red-tinted shot by a wall."),
    ("box-truck-yard", "Box truck in a yard", "Van", "Delivery van", DESCRIPTIVE, "A white box truck behind a wooden fence, with a man in sunglasses driving an old car in front."),
    ("off-road-van", "Off-road van", "Van", "Cargo van", DESCRIPTIVE, "Shown here as GTA V's lifted black van with a roof rack and lights. Not seen in GTA VI yet."),
    ("passenger-van", "Passenger van", "Van", "Passenger van", DESCRIPTIVE, "Shown here as GTA V's grey passenger van. Not seen in GTA VI yet."),
]
for _s in ["off-road-van", "passenger-van"]:
    IMG_CREDIT[_s] = "Image: GTA V screenshot, for reference. Not yet seen in GTA VI"
PLURAL = {"Van": "Vans and pickups", "Utility": "Utility", "Service": "Service", "Off-road": "Off-road", "Military": "Military", "Industrial": "Industrial", "Emergency": "Emergency", "Cycle": "Cycles", "Boat": "Boats", "Commercial": "Commercial", "Car": "Cars", "Bike": "Motorcycles", "Aircraft": "Aircraft"}
CAT_TEXT = {
    "Boat": ("Boats in Leonida", "Leonida has a long coastline, the Leonida Keys and inland swamps, so boats are a big part of getting around. Where to buy, store and dock each boat is added from launch day."),
    "Car": ("Cars in Leonida", "Cars use fuel and electric cars use charging stations. A stolen car is only yours once you register it at Pay &amp; Spray, and you start with three garage slots. See the <a href=\"/vehicles/\">vehicles guide</a> for how stealing, trackers and mod shops work."),
    "Cycle": ("Bikes and scooters", "Bicycles and electric scooters are part of Leonida's streets, and electric scooters are one of the reported vehicle types. How you rent, buy or store them is confirmed from launch day."),
    "Emergency": ("Emergency services", "Police, sheriff's deputies, firefighters, paramedics and lifeguards all work Leonida's streets and beaches. See the <a href=\"/wanted-level/\">wanted level guide</a> for how police respond and how to escape them."),
    "Aircraft": ("Helicopters and aircraft", "Helicopters and planes show up across the trailers, from police choppers to seaplanes, private jets and a stunt biplane. Which ones you can fly, buy and store is confirmed from launch day."),
    "Industrial": ("Industrial vehicles", "Construction and industrial vehicles work Leonida's building sites, docks and roads. Whether you can drive them is confirmed from launch day."),
    "Military": ("Military vehicles", "Military vehicles in past GTA games were usually found at army bases or called in at the highest wanted levels. What GTA VI has, and how to get it, is confirmed from launch day."),
    "Bike": ("Motorcycles", "Motorcycles use fuel, just like cars. Where to buy, store and modify each bike is confirmed from launch day."),
    "Off-road": ("Off-roading in Leonida", "Leonida has swamps, back roads, beaches and dirt trails. Off-roaders are among the reported vehicle types, and monster truck racing is a reported activity. Where to buy each one is confirmed from launch day."),
    "Service": ("Public transport and taxis", "Taxis, buses and trains move people around Vice City and beyond. Whether you can ride them, drive them or call a cab is confirmed from launch day."),
    "Utility": ("Utility vehicles", "Tow trucks, forklifts and work trucks keep Leonida running. Whether you can drive them, or use a tow truck to move other cars, is confirmed from launch day."),
    "Van": ("Vans and pickups", "Vans and pickups are everyday traffic in Leonida, and the trunk of a vehicle is where extra weapons and gear are stored. Which ones you can buy, register and modify is confirmed from launch day."),
    "Commercial": ("Commercial vehicles", "Trucks, vans and work vehicles fill Leonida's roads and docks. Whether you can store them in a garage, and whether any are tied to jobs or missions, is confirmed from launch day."),
}


CAR_CLASS = {"Supercar": "Super", "Sports": "Sports", "Race car": "Sports", "Tuner": "Sports", "Sports classic": "Sports classics",
             "Classic": "Classics", "Muscle": "Muscle", "Lowrider": "Muscle", "Custom": "Muscle", "Sedan": "Sedans", "Wagon": "Sedans",
             "SUV": "SUVs", "Coupe": "Coupes", "Convertible": "Coupes", "Compact": "Compacts", "Van": "Vans"}
CAT_CLASS = {"Off-road": "Off-road", "Bike": "Motorcycles", "Cycle": "Cycles", "Boat": "Boats", "Emergency": "Emergency", "Service": "Service",
             "Utility": "Utility", "Commercial": "Commercial", "Industrial": "Industrial", "Military": "Military", "Van": "Vans"}


def vclass(c, k):
    if c == "Car":
        return CAR_CLASS.get(k, "Sedans")
    if c == "Aircraft":
        return "Helicopters" if "elicopter" in k else "Planes"
    return CAT_CLASS[c]


_P = 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
_CAR = '<path d="M3 15h18M4 15v-2l2-4h9l4 4h1v2"/><circle cx="7.5" cy="16" r="1.6"/><circle cx="17" cy="16" r="1.6"/>'
ICONS = {
    "Super": '<path d="M2 15h20M3 15l2-3 7-2 5 1 4 3v1"/><circle cx="7" cy="16" r="1.6"/><circle cx="17.5" cy="16" r="1.6"/>',
    "Sports": '<path d="M2 15h20M3 15v-1l3-3h8l4 2h3v2"/><circle cx="7" cy="16" r="1.6"/><circle cx="17.5" cy="16" r="1.6"/>',
    "Muscle": '<path d="M2 15h20M2 15v-2h5l2-3h6l2 3h5v2"/><circle cx="6.5" cy="16" r="1.7"/><circle cx="17.5" cy="16" r="1.7"/>',
    "Sports classics": '<path d="M2 15h20M3 15v-2c2 0 3-3 6-3h4c2 0 3 3 5 3h3v2"/><circle cx="7" cy="16" r="1.6"/><circle cx="17" cy="16" r="1.6"/>',
    "Classics": '<path d="M2 15h20M2 15v-2h3l2-3h8l2 3h4v2"/><path d="M2 13h3M19 13h3"/><circle cx="7" cy="16" r="1.6"/><circle cx="17" cy="16" r="1.6"/>',
    "Coupes": _CAR, "Compacts": '<path d="M4 15h15M4 15v-3l3-3h7l3 3h2v3"/><circle cx="7.5" cy="16" r="1.6"/><circle cx="15.5" cy="16" r="1.6"/>',
    "Sedans": '<path d="M2 15h20M3 15v-2l3-1 2-3h8l2 3 3 1v2"/><circle cx="7" cy="16" r="1.6"/><circle cx="17" cy="16" r="1.6"/>',
    "SUVs": '<path d="M2 16h20M3 16v-4l2-4h12l3 4h1v4"/><path d="M5 12h15"/><circle cx="7" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/>',
    "Off-road": '<path d="M3 13h18M4 13V9h9l3 2h4v2M7 6h6"/><circle cx="7" cy="16.5" r="2.6"/><circle cx="17" cy="16.5" r="2.6"/>',
    "Vans": '<path d="M2 16h20M3 16V7h12l5 4h1v5"/><path d="M15 7v4h5"/><circle cx="7" cy="17" r="1.7"/><circle cx="17" cy="17" r="1.7"/>',
    "Motorcycles": '<circle cx="5.5" cy="16" r="3"/><circle cx="18.5" cy="16" r="3"/><path d="M5.5 16l4-6h5l4 6M9 10l-1-2h-2M14 10l2-3h2"/>',
    "Cycles": '<circle cx="5.5" cy="16" r="3.2"/><circle cx="18.5" cy="16" r="3.2"/><path d="M5.5 16L9 9h6l3.5 7M9 9l3 7h-6M12 9V7h-2M15 9l1-3h2"/>',
    "Emergency": '<path d="M2 16h20M3 16v-4l2-3h13l3 3v4"/><rect x="9" y="6" width="5" height="3" rx="1"/><circle cx="7" cy="17" r="1.6"/><circle cx="17" cy="17" r="1.6"/>',
    "Service": '<rect x="3" y="6" width="18" height="10" rx="2"/><path d="M3 11h18M7 6v5M12 6v5M17 6v5"/><circle cx="7" cy="17" r="1.5"/><circle cx="17" cy="17" r="1.5"/>',
    "Utility": '<path d="M5 16V8h4l3 4M5 12h7M14 4v12h6M14 10h6"/><circle cx="7" cy="17.5" r="1.5"/><circle cx="12" cy="17.5" r="1.5"/>',
    "Commercial": '<rect x="2" y="6" width="13" height="10"/><path d="M15 9h4l3 3v4h-7"/><circle cx="6" cy="17.5" r="1.6"/><circle cx="18" cy="17.5" r="1.6"/>',
    "Industrial": '<path d="M3 17h10v-4H6l-1 4M8 13l4-6 6 2 2 5M20 14l-2 2"/><circle cx="5" cy="18" r="1"/><circle cx="11" cy="18" r="1"/>',
    "Military": '<path d="M3 17h17l-2-3H5zM7 14v-3h8v3M15 12h6"/><circle cx="7" cy="18" r="1"/><circle cx="12" cy="18" r="1"/><circle cx="17" cy="18" r="1"/>',
    "Boats": '<path d="M2 14h20l-3 4H5zM6 14v-3h8l3 3M9 11V8h4"/>',
    "Helicopters": '<path d="M4 5h16M12 5v3M6 11c0-2 2-3 5-3h3c2 0 4 2 4 4v1H8c-1 0-2-1-2-2zM18 11h4M8 16h10M10 13v3M16 13v3"/>',
    "Planes": '<path d="M2 13l8-1 4-6h2l-2 6 6-1 2 2-8 2-2 5h-2l1-5-5 1-2 1z"/>',
}
CLASS_ORDER = ["Super", "Sports", "Muscle", "Sports classics", "Classics", "Coupes", "Compacts", "Sedans", "SUVs", "Off-road", "Vans",
               "Motorcycles", "Cycles", "Emergency", "Service", "Utility", "Commercial", "Industrial", "Military", "Boats", "Helicopters", "Planes"]


def vehicle_cards():
    from collections import Counter
    cnt = Counter(vclass(v[2], v[3]) for v in VEHICLE_CARDS)
    tiles = "".join(
        f'<button class="vtile" type="button" data-class="{e(c)}" aria-pressed="false"><svg viewBox="0 0 24 24" {_P} aria-hidden="true">{ICONS[c]}</svg>'
        f'<span>{e(c)} <b>({cnt[c]})</b></span></button>'
        for c in CLASS_ORDER if cnt[c])
    cards = "".join(
        f'<a class="wcard" href="/vehicles/{f}/" data-class="{e(vclass(c, k))}" data-status="{e(st)}"><img src="/img/vehicles/{f}.webp" alt="{e(n)} in GTA VI" width="640" height="360" loading="lazy" decoding="async">'
        f'<div class="wbody"><span class="wtype">{e(vclass(c, k))} · {k}</span><h3>{e(n)}</h3><p>{e(d)}</p>'
        f'<p class="wname">{st} · {credit(f)}</p></div></a>'
        for f, n, c, k, st, d in VEHICLE_CARDS)
    return f"""<div class="vfinder" data-vfinder>
  <div class="vfields">
    <label>Vehicle name<input type="search" data-vq placeholder="Search by name or description" autocomplete="off"></label>
    <label>Name<select data-vstatus><option value="">All names</option><option>{OFFICIAL}</option><option>{ON_HULL}</option><option>{DESCRIPTIVE}</option></select></label>
  </div>
  <div class="vtiles">{tiles}</div>
  <p class="vcount" aria-live="polite"><span data-vshown>{len(VEHICLE_CARDS)}</span> of {len(VEHICLE_CARDS)} vehicles <button type="button" class="vreset" data-vreset hidden>Clear filters</button></p>
  <div class="wcards">{cards}</div>
  <p class="note" data-vempty hidden>No vehicles match. Try another class or clear the search.</p>
  <p class="note">{len(VEHICLE_CARDS)} vehicles seen so far. Official names, stats and prices come from launch day.</p></div>"""


def vehicle_pages():
    out = []
    for f, n, c, k, st, d in VEHICLE_CARDS:
        same = [v for v in VEHICLE_CARDS if v[3] == k and v[0] != f][:3]
        if len(same) < 3:
            same += [v for v in VEHICLE_CARDS if v[0] != f and v not in same][:3 - len(same)]
        tiles = "".join(f'<a class="tile" href="/vehicles/{v[0]}/"><em>{v[3]}</em><h3>{e(v[1])}</h3></a>' for v in same)
        get = "Vintage Vice City Pack (buy by launch day)" if f == "vapid-stanier-55" else "Ultimate Edition" if f in ("shitzu-squalo", "vapid-ganado", "vapid-dominator-buggy") else "Revealed on launch day"
        stats = "".join(f"<tr><td><b>{x}</b></td><td>From November 19</td></tr>" for x in ["Top speed", "Acceleration", "Handling", "Seats", "Price"])
        extra = ""
        if f == "vapid-stanier-55":
            extra = '<h2>How to get it</h2><p>It is part of the Vintage Vice City Pack, which comes with any edition of GTA VI bought by launch day. See <a href="/editions/">Standard vs Ultimate</a> for the full pre-order details.</p>'
        elif f in ("shitzu-squalo", "vapid-ganado", "vapid-dominator-buggy"):
            extra = '<h2>How to get it</h2><p>It comes with the Ultimate Edition of GTA VI. See <a href="/editions/">Standard vs Ultimate</a> for the full list of what that edition adds.</p>'
        elif f == "armored-truck":
            extra = '<h2>Robberies</h2><p>Armored trucks appear in robbery scenes in the trailers. See the <a href="/robberies/">robberies guide</a> for how robberies and payouts work.</p>'
        elif st == ON_HULL:
            extra = "<h2>About the name</h2><p>The name is shown on the vehicle itself in Rockstar's footage. We will confirm it in the game on launch day.</p>"
        body = f"""
  <article class="prose">
  <span class="eyebrow">Vehicles · {PLURAL[c]} · {k}</span><h1>{e(n)}</h1>
  <p class="lede">{e(d)}</p>
  <figure class="photo"><img src="/img/vehicles/{f}.webp" alt="{e(n)}" width="640" height="360" loading="eager" decoding="async"><figcaption>{credit(f)}</figcaption></figure>
  <h2>Quick facts</h2>
  <div class="scroll"><table>
    <tr><td><b>Type</b></td><td>{c} · {k}</td></tr>
    <tr><td><b>Name</b></td><td>{st}</td></tr>
    <tr><td><b>How to get it</b></td><td>{get}</td></tr>
    <tr><td><b>Seen in</b></td><td>Rockstar's pre-launch trailers or screenshots</td></tr>
  </table></div>
  {extra}
  <h2>{CAT_TEXT[c][0]}</h2>
  <p>{CAT_TEXT[c][1]}</p>
  <h2>Stats and price</h2>
  <p>Rockstar has not published vehicle stats. We add them from the game on launch day.</p>
  <div class="scroll"><table>{stats}</table></div>
  </article>
  <div class="stack"><h2>More vehicles</h2><div class="tiles">{tiles}</div><p><a class="btn ghost" href="/vehicles/">All vehicles</a></p></div>"""
        out.append((f"/vehicles/{f}/", f"GTA 6 {n}: What We Know" + BRAND,
                    f"The {n} in GTA VI ({k.lower()}): {d} How to get it, and stats from launch day."[:300], body))
    return out


VEHICLES = page("/vehicles/", "Database", "GTA 6 vehicles list",
                "Every vehicle seen in GTA VI's trailers and screenshots so far. Tap any card for more.", "", vehicle_cards() + "<h2>Officially named so far</h2>" + db_table(VEHICLE_ROWS, "vehicles") + PREVIEW_NOTE + """
  <h2>How vehicles work</h2>
  <ul>
    <li><b>Fuel.</b> Cars and motorcycles have a fuel gauge, and electric vehicles use charging stations.</li>
    <li><b>Handling.</b> Heavier than GTA V, and you cannot steer a flipped car back onto its wheels.</li>
    <li><b>Types.</b> Supercars, off-roaders, boats, kayaks and electric scooters are all reported.</li>
  </ul>
  <h2>Owning a car</h2>
  <ul>
    <li>A stolen car is temporary until you register it. Unregistered cars eventually disappear.</li>
    <li>You start with three garage slots and can buy more garages across Leonida.</li>
    <li>The Scooter Bros app has a driver bring your personal vehicle to you.</li>
    <li>Abandoned personal vehicles are impounded. You can pay a fee to get them back.</li>
  </ul>
  <h2>Stealing a car</h2>
  <ul>
    <li>Older cars open with a slim jim or a smashed window. Modern cars need a key cloner or phone hacking tool.</li>
    <li>The WAINK phone scanner shows a car's locks, value, alarm, tracker and registration cost.</li>
    <li>High-end cars have trackers that alert police. A fence removes them.</li>
  </ul>
  <h2>Special cars you can't buy</h2>
  <p>A few one-off cars sit behind locked doors in the released game. See <a href="/news/gta-6-special-cars-spiderweb-coquette-growler-gold-cars/">where to find them and how to keep them</a>.</p>
  <ul>
    <li><b>Spiderweb Coquette.</b> A Spider-Man-style Invetero Coquette in a garage under a party house on Dolphin Drive, Key Lento. The keypad code is a date on a picture inside the house.</li>
    <li><b>Vanessa's Growler.</b> A pink Pfister Growler in a La Perle garage next to Auntie's Place. The code comes from a laptop puzzle from Chapter 3.</li>
    <li><b>Lustrous Toros, Gold Rush Tempesta and Gilded Dubsta.</b> Three gold cars on Casanova Island, in Washington Beach or Ocean Beach, and on Starfish Island. You need the key cloner from Chapter 3.</li>
    <li><b>Fast &amp; Furious-style tuner.</b> A green tuner in a Vespucci Island garage. See <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">our easter egg round-up</a>.</li>
    <li><b>Tommy Vercetti's motorbike.</b> The reward for the <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">Vice City portal puzzle</a>.</li>
  </ul>
  <h2>Shops</h2>
  <ul>
    <li><b>Pay &amp; Spray</b> repaints, repairs, values and registers cars.</li>
    <li><b>Mod Shops</b> each offer their own modifications, including nitrous.</li>
    <li>The trunk stores extra weapons, gear and spare outfits.</li>
  </ul>""")

WEAPONS = page("/weapons/", "Database", "GTA 6 weapons list",
               "Every gun seen in GTA VI's trailers, screenshots and artwork so far. You carry two handguns and two long guns, and keep the rest in your vehicle.", "", weapon_cards() + PREVIEW_NOTE + """
  <h2>What you can carry</h2>
  <ul>
    <li>Up to two concealed handguns and two visible long guns.</li>
    <li>Extra weapons are stored in your vehicle's trunk.</li>
    <li>Walking around with a long gun in view makes people nervous and draws police attention.</li>
  </ul>
  <h2>Ammu-Nation</h2>
  <ul>
    <li>Weapons you drop are not lost. Collect them from any Ammu-Nation locker or your personal vehicle.</li>
    <li>Some branches sell weapons unique to their region.</li>
  </ul>
  <h2>Unique weapons from side content</h2>
  <p>Some weapons aren't sold anywhere. You earn them from side content in the released game:</p>
  <ul>
    <li><b>Tranquilizer rifle.</b> Reward from Kirk's Skunk Ape questline. See <a href="/news/gta-6-bigfoot-skunk-ape-kirk-questline/">how to start it</a>.</li>
    <li><b>Tallaloko Knife.</b> A unique melee weapon in the hidden room at Evergreen Cabin, at the end of the four horses mystery. See <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">how the puzzle works</a>.</li>
    <li><b>Little Friend W-10.</b> A Legendary SMG in a Scarface-style apartment in East Ocean Beach, between 12pm and 2pm in-game. See <a href="/news/gta-6-scarface-little-friend-leak-jason-lucia-grayson-bat-cave/">how to trigger it</a>.</li>
    <li><b>Crabshack VF5.</b> An SMG in the boathouse at the end of the giant crab puzzle, at a swamp research outpost in Pelican Valley. See <a href="/news/gta-6-giant-crab-pennywise-elevator-painted-tunnel/">how to get in</a>.</li>
  </ul>
  <h2>Aiming and Focus</h2>
  <ul>
    <li>Aim assist is light, and you can swap shoulders instantly.</li>
    <li>Focus slows your surroundings and highlights escape routes, police and vehicle weak points.</li>
  </ul>
  <h2>Ending a fight without killing</h2>
  <div class="scroll"><table>
    <tr><th>Crosshair</th><th>Meaning</th></tr>
    <tr><td><b>White</b></td><td>A standard hit</td></tr>
    <tr><td><b>Yellow</b></td><td>The shot will incapacitate</td></tr>
    <tr><td><b>Red</b></td><td>The shot will kill</td></tr>
  </table></div>
  <ul>
    <li>Shots to the knees or arms can stop someone without killing them.</li>
    <li>You can shoot a weapon out of someone's hands, or intimidate them into running.</li>
    <li>Firing near people frightens and disorients them.</li>
  </ul>""")

# ---------------- interactive map ----------------
def map_page():
    """Full-width React Leaflet map (map-app/) only; credits live in the map's attribution line. Everything before <!--map--> renders under the header."""
    return f"""<div class="maptitle"><div class="wrap"><span class="eyebrow">Interactive map</span><h1>GTA VI map of Leonida</h1></div></div>
<div id="leonida-map" data-src="/data/locations.json" data-tiles="/tiles/v18/{{z}}/{{z}},{{y}},{{x}}.jpg" data-official="/img/official-map.webp"><noscript><p class="wrap note">The interactive map needs JavaScript.</p></noscript></div>
<script src="/assets/map-app.js" defer></script>
<!--map-->"""



CARRY = {
    "Handgun": "Handguns are the concealed slot. You can carry up to two, hidden on your body, so they do not alarm people around you.",
    "Rifle": "Rifles count as long guns. You can carry two, and they are visible, so walking around with one in view makes people nervous and draws police attention.",
    "Shotgun": "Shotguns count as long guns. You can carry two, and they are visible, so carrying one openly draws attention.",
    "SMG": "It has not been confirmed whether SMGs take a handgun slot or a long-gun slot. Smaller ones may fit the concealed slot. We will confirm this on launch day.",
    "Throwable": "It has not been confirmed how throwables fit the carry limit, or how many you can hold. We will confirm this on launch day.",
    "Other": "It is not confirmed yet how this fits the carry limit. We will confirm this on launch day.",
    "Heavy": "It has not been confirmed how heavy weapons fit the carry limit. Expect them to count as long guns or stay in your vehicle's trunk. We will confirm this on launch day.",
}
EXTRA_NOTE = {
    "hawk-little-morgan": '<h2>How to get it</h2><p>It comes with the Ultimate Edition of GTA VI. See <a href="/editions/">Standard vs Ultimate</a> for everything else that edition adds.</p>',
    "nipper-38": "<h2>About the name</h2><p>\"Nipper38\" is engraved on the gun in Rockstar's official artwork. Artwork names do not always match the game, so we will confirm it in the weapon menu on launch day.</p>",
    "gold-compact-rifle": "<h2>Custom finishes</h2><p>The gold plating and white grips point to weapon finishes you can apply or buy. Whether this is a separate gun or a skin for a standard rifle will be clear on launch day.</p>",
    "neon-pistol": "<h2>Custom finishes</h2><p>The bright green finish points to weapon colours you can choose. Whether it is its own gun or a skin will be clear on launch day.</p>",
    "rifle-wall": "<h2>Where to buy guns</h2><p>Ammu-Nation sells weapons, and some branches stock guns unique to their region. Dropped weapons can be collected again from any Ammu-Nation locker.</p>",
}


def weapon_pages():
    out = []
    for f, n, t, named, d in WEAPON_CARDS:
        same = [c for c in WEAPON_CARDS if c[2] == t and c[0] != f][:3] or [c for c in WEAPON_CARDS if c[0] != f][:3]
        tiles = "".join(f'<a class="tile" href="/weapons/{c[0]}/"><em>{c[2]}</em><h3>{e(c[1])}</h3></a>' for c in same)
        get = "Ultimate Edition" if f == "hawk-little-morgan" else "Revealed on launch day"
        stats = "".join(f"<tr><td><b>{k}</b></td><td>From November 19</td></tr>" for k in ["Damage", "Fire rate", "Range", "Accuracy", "Magazine", "Price"])
        body = f"""
  <article class="prose">
  <span class="eyebrow">Weapons · {t}</span><h1>{e(n)}</h1>
  <p class="lede">{e(d)}</p>
  <figure class="photo"><img src="/img/weapons/{f}.webp" alt="{e(n)}" width="640" height="360" loading="eager" decoding="async"><figcaption>{credit(f)}</figcaption></figure>
  <h2>Quick facts</h2>
  <div class="scroll"><table>
    <tr><td><b>Type</b></td><td>{t}</td></tr>
    <tr><td><b>Name</b></td><td>{"Official" if named else "Descriptive. Rockstar has not revealed the in-game name yet"}</td></tr>
    <tr><td><b>How to get it</b></td><td>{get}</td></tr>
    <tr><td><b>Seen in</b></td><td>Rockstar's pre-launch trailers, screenshots or artwork</td></tr>
  </table></div>
  {EXTRA_NOTE.get(f, "")}
  <h2>Carrying it</h2>
  <p>{CARRY[t]} Anything you cannot carry goes in your vehicle's trunk.</p>
  <h2>Stats and price</h2>
  <p>Rockstar has not published weapon stats. We add them from the in-game weapon screen on launch day.</p>
  <div class="scroll"><table>{stats}</table></div>
  </article>
  <div class="stack"><h2>More weapons</h2><div class="tiles">{tiles}</div><p><a class="btn ghost" href="/weapons/">All weapons</a></p></div>"""
        title = f"GTA 6 {n}: What We Know" + BRAND
        desc = f"The {n.lower()} in GTA VI: {d} Carry rules, how to get it, and stats from launch day."[:300]
        out.append((f"/weapons/{f}/", title, desc, body))
    return out

EXTRA = [
    ("/map/", "GTA 6 Interactive Map of Leonida" + BRAND, "Interactive GTA VI map of Leonida with 900+ landmarks, stores and activities you can filter, search and tick off. Pre-launch community map, verified locations from launch day.", map_page()),
    ("/activities/", "GTA 6 Activities and Mini-Games: Full List" + BRAND, "The twelve side activities reported for GTA VI, from pool and mini-golf to scuba diving, plus robberies, dates and random events.", ACTIVITIES),
    ("/gym/", "GTA 6 Gym Guide: Workouts and How to Gain Strength" + BRAND, "How gym workouts work in GTA VI: three-exercise sessions, timing inputs, the three-day rule for strength and items that help.", GYM),
    ("/robberies/", "GTA 6 Robberies: How to Make Money" + BRAND, "How store robberies and bigger scores work in GTA VI: the Snap Gun, cameras, safes, marked banknotes, fences and payouts.", ROBBERIES),
    ("/wildlife/", "GTA 6 Animals, Wildlife Checklist and Zoo" + BRAND, "Every animal in GTA VI can be studied for a checklist. What is known about wildlife, the zoo, dogs, hunting and fishing.", WILDLIFE),
    ("/missions/", "GTA 6 Missions: How Many Story Missions and Chapters" + BRAND, "GTA VI has 91 story missions in five chapters. Missions per chapter, story length and replay rules, without spoilers.", MISSIONS),
    ("/collectibles/", "GTA 6 Collectibles and Hidden Items" + BRAND, "What counts toward 100% in GTA VI: vehicle scans, animal studies, stunts, drone races and meditation spots, with the counts from the trophy list.", COLLECTIBLES),
    ("/vehicles/", "GTA 6 Vehicles List: All Cars, Boats and Bikes" + BRAND, "Every GTA VI vehicle confirmed so far and how to get it, plus how fuel, garages, registration, trackers and mod shops work.", VEHICLES),
    ("/weapons/", "GTA 6 Weapons List and How Combat Works" + BRAND, "GTA VI weapons confirmed so far, the two-handgun and two-long-gun carry limit, Ammu-Nation lockers, Focus and non-lethal options.", WEAPONS),
]
EXTRA += weapon_pages()
EXTRA += vehicle_pages()
