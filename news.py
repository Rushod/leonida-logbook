"""News posts. Newest first. Each post: slug, date (YYYY-MM-DD), title, description, figure, body, sources.
build.py turns these into /news/<slug>/ pages, the /news/ listing, the home page block and /news/feed.xml."""
from html import escape as e
import art

AUTHOR = "Adrian R"
AUTHOR_BIO = "Adrian R writes the news for Leonida Logbook and has been playing Grand Theft Auto since the PlayStation 2 days."

POSTS = [
    dict(
        slug="gta-6-wins-game-of-the-year-game-awards-2026",
        date="2026-12-11",
        title="GTA 6 wins Game of the Year at The Game Awards, one of eight trophies on the night",
        desc="GTA VI won eight awards at The Game Awards 2026, including Game of the Year and Best Performance for Manni L. Perez as Lucia. Its only loss was Best Art Direction, which went to the Ocarina of Time remake. It's Rockstar's first Game of the Year at the show.",
        fig=art.tga_wins,
        body="""
  <p>Three weeks after launch, GTA VI is The Game Awards' Game of the Year. At the show in Los Angeles on Thursday, December 10, Rockstar's game won seven of the eight categories it was <a href="/news/gta-6-game-awards-2026-eight-nominations/">nominated in</a>, plus the fan-voted Players' Voice award, for eight trophies in total.</p>
  <h2>What GTA VI won</h2>
  <ul>
    <li><b>Game of the Year</b>, ahead of 007 First Light, Control Resonant, Phantom Blade Zero, Resident Evil Requiem and The Legend of Zelda: Ocarina of Time</li>
    <li><b>Best Game Direction</b></li>
    <li><b>Best Narrative</b></li>
    <li><b>Best Score &amp; Music</b></li>
    <li><b>Best Audio Design</b></li>
    <li><b>Best Performance</b> for <b>Manni L. Perez</b> as Lucia</li>
    <li><b>Best Action/Adventure</b></li>
    <li><b>Players' Voice</b>, the award decided by fans alone</li>
  </ul>
  <p>The one category it lost was <b>Best Art Direction</b>, which went to Nintendo's Ocarina of Time remake (Gematsu, Parade). That's the same game that has been trading places with GTA VI at the <a href="/news/gta-6-guinness-world-record-metacritic-ocarina-of-time/">top of Metacritic's all-time list</a>.</p>
  <h2>How big a night was it?</h2>
  <ul>
    <li><b>Eight wins is one short of the record.</b> Parade says it's the second-biggest haul a game has taken home in one night at the show.</li>
    <li><b>It's Rockstar's first Game of the Year at The Game Awards.</b> Red Dead Redemption 2 lost to God of War in 2018, Outputlag points out.</li>
    <li><b>It no longer wins Most Anticipated.</b> GTA VI took that award in 2024 and 2025. This year it went to The Witcher IV.</li>
  </ul>
  <h2>The speeches</h2>
  <p>Manni L. Perez thanked the more than 5,000 people at Rockstar who made the game and said its success came from real artists working together: "Not just systems, not just AI, but people," as GameSpot and PC Gamer quote her. GameSpot read it as a dig at the use of AI in games.</p>
  <p>Rob Nelson, Rockstar North's co-studio head and the game's development lead, accepted Best Game Direction and praised the team for getting through the hard parts of development (The Business Standard). According to Outputlag, the Game of the Year speech thanked the team for sticking together through a long development, thanked Dylan and Manni for playing Jason and Lucia, asked the industry to give teams time to make single-player games, and thanked fans for waiting "mostly patiently".</p>
  <p class="note">Rockstar still hasn't published a cast list of its own. Dylan Rourke confirmed on launch day that he plays Jason, but he wasn't nominated. Our <a href="/characters/">characters page</a> has who plays whom.</p>
  <h2>The music performance</h2>
  <p>The show's "Music of Grand Theft Auto VI" segment was performed by <b>The Weeknd and Michael McDonald</b>, not Justice as several sites had guessed. Beebom reports that The Weeknd sang "My Only Vice", McDonald sang "Starting From Zero", and the two closed together. Every song from the game's stations is on our <a href="/radio-stations/">radio guide</a>.</p>
  <h2>No announcements</h2>
  <p>Rockstar didn't use the show to announce anything. There was no news on the <a href="/news/gta-6-online-mode-summer-2027-kotaku-report/">online mode</a> or a PC version. GTA VI's next big awards date is BAFTA, which announces its nominations on March 11 (<a href="/news/gta-6-bafta-games-awards-2027-longlist-12/">GTA VI's 12 BAFTA entries</a>).</p>""",
        sources=[("Gematsu: The Game Awards 2026 winners announced", "https://www.gematsu.com/2026/12/the-game-awards-2026-winners-announced"),
                 ("Parade: GTA VI Wins 8 Game Awards After $3.79 Billion Debut", "https://parade.com/news/gta-6-3-billion-sales-game-awards-2026-record"),
                 ("GameSpot: GTA 6 Star Takes Shot At AI During The Game Awards Acceptance Speech", "https://www.gamespot.com/articles/gta-6-star-takes-shot-at-ai-during-game-awards-acceptance-speech/"),
                 ("PC Gamer: Lucia actor Manni L Perez wins Best Performance at The Game Awards", "https://www.pcgamer.com/games/grand-theft-auto/lucia-actor-manni-l-perez-wins-best-performance-at-the-game-awards-says-gta-6-is-a-testament-to-the-work-of-actual-artists-real-people-real-creatives/"),
                 ("Outputlag: GTA 6 Wins Game of the Year at The Game Awards 2026, Its Eighth Award of the Night", "https://outputlag.com/news/gta-6-wins-game-of-the-year-at-the-game-awards-2026-its-eighth-award-of-the-night/"),
                 ("The Business Standard: GTA VI sweeps Game Awards, wins Game of the Year", "https://www.tbsnews.net/game/gta-vi-sweeps-game-awards-wins-game-year-1629961"),
                 ("Beebom: GTA 6 Performance Kicks off TGA 2026 with The Weeknd and Michael McDonald", "https://beebom.com/gta-6-performance-kicks-off-tga-2026-with-the-weeknd-and-michael-mcdonald/")],
    ),
    dict(
        slug="gta-6-new-stash-bag-glitch-hand-over-cover",
        date="2026-12-10",
        title="GTA 6 has a new stash bag money glitch, two days after Rockstar patched the old one",
        desc="The drop-and-pick-up trick died in update 01.003.001, but players have found another way to double a stash bag's value: start handing it to your partner, dive into cover, and hand it over again. GamesRadar+ says it works, but the timing is awkward.",
        fig=art.stash_handover,
        body="""
  <p>Rockstar <a href="/news/gta-6-stash-bag-glitch-patched-01-003-001/">closed the original stash bag glitch</a> in update 01.003.001 on December 8. Two days later there's already a replacement. GamesRadar+ reported on December 10 that a new version, shown by YouTuber Leonida Mojo, doubles what's in a stash bag by interrupting the hand-over between Jason and Lucia. GamesRadar's writer tried it and says it works, though "the timing is a little awkward".</p>
  <h2>How it works</h2>
  <ul>
    <li><b>You need both characters together</b>, a stash bag with loot in it, and a wall or other cover right next to you.</li>
    <li><b>Start the hand-over</b> to your partner (D-pad Right, then Circle on PS5 or B on Xbox).</li>
    <li><b>Go into cover straight away</b> with R1/RB.</li>
    <li><b>Start the hand-over again</b> before the first one finishes. When you switch to your partner, the bag's value should have doubled.</li>
  </ul>
  <p class="note">Steps as described by GamesRadar+. It doesn't name the game version, but the report comes after the December 8 update, so it should work on 01.003.001. We haven't seen a second outlet test it yet.</p>
  <h2>How it differs from the old glitch</h2>
  <p>The first glitch only needed one character: crouch, drop the bag and pick it up again. This one needs Jason and Lucia in the same place and a tight button sequence, so it's slower to repeat. GamesRadar says the easy version is gone, and it expects Rockstar to patch this one too.</p>
  <h2>Should you use it?</h2>
  <p>That's up to you. GTA VI is single-player, and nobody has reported money being taken back after the last fix. Make a <a href="/how-to-save/">manual save</a> first in case something goes wrong, and expect the trick to stop working after the next patch. If you'd rather not glitch, our <a href="/make-money/">money guide</a> covers the reliable ways to earn.</p>""",
        sources=[("GamesRadar+: GTA 6 fans discover new stash bag money glitch just 2 days after Rockstar killed the last one", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-fans-discover-new-stash-bag-money-glitch-just-2-days-after-rockstar-killed-the-last-one-ive-tried-it-but-its-harder-to-pull-off/")],
    ),
    dict(
        slug="gta-6-rob-nelson-early-twist-doubts",
        date="2026-12-10",
        title="Rockstar was asked again and again to change GTA 6's big early twist, says Rob Nelson",
        desc="Rockstar North co-studio head Rob Nelson told Eurogamer that people inside the studio kept asking whether the game's first big story reveal could be changed. Rockstar kept it and softened it instead. Spoilers are hidden.",
        fig=art.twist_kept,
        body="""
  <p>GTA VI's first big story reveal arrives early, and it changes how you see Jason and Lucia's whole trip through Leonida. Rob Nelson, the game's development lead and co-head of Rockstar North, told Eurogamer that it was argued over during development. GamesRadar+ highlighted the interview again on December 10. The basics are below without spoilers. The details are behind the spoiler tag.</p>
  <h2>What Nelson said, without spoilers</h2>
  <ul>
    <li><b>The reveal was questioned repeatedly.</b> People at Rockstar kept asking whether it could be something different, because it makes the couple's fun in Vice City harder to enjoy.</li>
    <li><b>Rockstar kept it anyway.</b> Nelson's view was that the story wouldn't hit as hard without it.</li>
    <li><b>The game softens it instead.</b> Soon after, the story tells you the situation is better than it first seems, which leaves you free to enjoy Leonida.</li>
  </ul>
  <details class="spoiler"><summary>The twist and how Rockstar handled it (Chapter 1 spoilers)</summary>
  <p>Jason and Lucia have a son, <b>Tomás</b>. Lucia wants him back and Jason wants to meet him. According to Nelson, colleagues kept asking whether the child could be someone else, such as Lucia's little sister, and he summed up their worry as "I really feel bad having a good time in Vice City!"</p>
  <p>Rockstar's answer was to show soon afterwards that Tomás is safe with Lucia's aunt, who has a stable life and keeps Lucia updated on how he's doing. In Chapter 1, Jason asks to video-call his son and Lucia says they should wait until their own lives are stable. Nelson also points to Jason's line about meeting his father through a prison glass divider: Jason wants to break that cycle, which explains why the pair are building a future in Vice City first.</p>
  <p>Critical Hits adds that Lucia didn't tell Jason about the pregnancy because she didn't know about it when they separated. That detail comes from the game, not from Nelson. Our <a href="/walkthrough/">walkthrough</a> covers the missions where Tomás appears.</p>
  </details>
  <h2>Why it matters</h2>
  <p>Rockstar rarely talks about its stories after release. Nelson has now covered the scrapped <a href="/news/gta-6-rob-nelson-three-protagonists-love-story-money/">third protagonist</a>, the <a href="/criminal-profile/">Criminal Profile</a> and now this, so it's one of the most detailed looks yet at how GTA VI's story was built.</p>""",
        sources=[("GamesRadar+: Rockstar had doubts over GTA 6's big early twist, lead reveals", "https://www.gamesradar.com/games/grand-theft-auto/rockstar-had-doubts-over-gta-6s-big-early-twist-lead-reveals-i-really-feel-bad-having-a-good-time-in-vice-city/"),
                 ("Critical Hits: Rockstar quase mudou a história do filho de Jason e Lucia em GTA 6", "https://criticalhits.com.br/games/rockstar-quase-mudou-a-historia-do-filho-de-jason-e-lucia-em-gta-6/")],
    ),
    dict(
        slug="gta-6-online-mode-summer-2027-kotaku-report",
        date="2026-12-10",
        title="GTA 6's online mode is at least six months away, Kotaku reports",
        desc="Kotaku's sources say Rockstar's next online mode isn't ready and summer 2027 is the earliest realistic window, possibly as a beta. Some sources think even that could slip. Rockstar still hasn't announced it.",
        fig=art.online_wait,
        body="""
  <p>If you've been waiting for GTA VI's version of GTA Online, settle in. Kotaku reported on December 9 that the mode is still <b>at least six months away</b>, citing several people familiar with its development. GamesRadar+, Gamereactor and others have since picked up the report. Rockstar hasn't commented, and it still hasn't officially announced an online mode at all.</p>
  <h2>What the report says</h2>
  <ul>
    <li><b>Summer 2027 at the earliest.</b> Rockstar reportedly planned to release online about six months after the story game, which came out on November 19.</li>
    <li><b>Possibly as a beta first</b>, the way Red Dead Online started after Red Dead Redemption 2.</li>
    <li><b>Sources disagree on the date.</b> Some worry it will slip past summer 2027; others still think summer is likely.</li>
    <li><b>It isn't ready.</b> Gamereactor's summary says one source described a lot of work still left as of September, and that Rockstar doesn't feel pressure to rush while the story mode gives players plenty to do.</li>
  </ul>
  <h2>How that compares</h2>
  <p>GTA Online launched 14 days after GTA V in 2013. Red Dead Online arrived as a beta about a month after Red Dead Redemption 2 in 2018, and dropped the beta label about six months later. GTA VI is already three weeks past launch with nothing announced, so a wait into mid-2027 would be the longest gap yet.</p>
  <h2>It fits what we'd already heard</h2>
  <p>This lines up with earlier reporting: Twitch chief executive Dan Clancy's comments in September pointed to 2027, and Bloomberg's Jason Schreier said in November he expects an online component <a href="/news/gta-6-sideways-expansion-schreier-no-eight-year-wait/">"probably next year"</a>. It also rules out the rumours of a December 2026 launch. All of this is still reporting, not an announcement, and we'll treat it that way until Rockstar says something. In the meantime, the current GTA Online on GTA V is still running. Our <a href="/online/">online explainer</a> has the full picture.</p>""",
        sources=[("GamesRadar+: GTA 6 Online reportedly at least 6 months away", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-online-reportedly-at-least-6-months-away/"),
                 ("Gamereactor: GTA 6 Online reportedly months away as Rockstar feels no need to rush", "https://www.gamereactor.eu/gta-6-online-summer-2027-rumor/")],
    ),
    dict(
        slug="gta-6-wyman-classic-cars-all-five-wreck-locations",
        date="2026-12-10",
        title="GTA 6's Wyman classic car collection: all five cars, every wreck, and what it costs",
        desc="Ultimate Edition owners can rebuild five classic cars with Wyman: the '67 Transgressor, '70 Riata, '64 Mamba GT, Reynolds Kit Car and '72 Deviant. You scan 15 wrecks in total and pay a fee for each car.",
        fig=art.wyman_cars,
        body="""
  <p>One of the Ultimate Edition's extras is a <b>Classic Car Collection</b>, and it turns out to be a scavenger hunt rather than five cars in a garage. Wyman, the mud-racing mechanic you meet in Chapter 2, rebuilds classics if you find and scan old wrecks of the same model around Leonida. Here's how it works, based on guides from Push Square, GamesRadar+ and Stealthy Gaming.</p>
  <h2>How to start it</h2>
  <ul>
    <li><b>You need the Ultimate Edition.</b> Standard Edition players can still do Wyman's mud race, but he won't start the collection.</li>
    <li><b>Chapter 2.</b> After the Thrillbillies mud race, collect the '67 Vapid Dominator Buggy from the Paradise garage in Watson Bay, Mariana County. Wyman then texts you about the first car.</li>
    <li>The job is tracked in your progress menu under <b>Exploration</b>, and either Jason or Lucia can do it.</li>
  </ul>
  <h2>The five cars</h2>
  <div class="scroll"><table>
    <tr><th>Car</th><th>Wrecks</th><th>Where the wrecks are</th></tr>
    <tr><td><b>'67 Transgressor</b></td><td class="n">3</td><td>All in Port Gellhorn: a trailer park on Tanglewood Ln, a garage on Gellhorn Ave, and the southern tip below Dirt Merchants</td></tr>
    <tr><td><b>'70 Riata</b></td><td class="n">3</td><td>Key Lento (Sunset Dr), Southwind and Shoreless Keys</td></tr>
    <tr><td><b>'64 Mamba GT</b></td><td class="n">4</td><td>Eastern Gellhorn north of the state prison, a pond by the Dirt Track Races, an alley in Ambrosia, and a broken bridge in northern Moreau</td></tr>
    <tr><td><b>Reynolds Kit Car</b></td><td class="n">5</td><td>Salton in Vice City, Casanova Island, a container on Wild Hog Point west of Port Gellhorn, Watson Bay, and a garage in northwest Capri</td></tr>
    <tr><td><b>'72 Deviant</b></td><td class="n">0</td><td>No wrecks. Wyman calls once the other four are done</td></tr>
  </table></div>
  <p class="note">Wreck locations from Push Square's guide. A small reward for each scan is reported, but guides disagree on the amount.</p>
  <h2>What it costs</h2>
  <ul>
    <li><b>$1,500</b> each for the first four cars, paid to Wyman through the BuckMe app.</li>
    <li><b>The Deviant</b> is $1,000 according to Push Square; GamesRadar+ lists $1,500.</li>
    <li>Pick the cars up at Wyman's Auto Salvage on the edge of Capri. To keep one, park it in your garage or register it at a Pay 'n' Spray ($100). An unregistered car goes back to Wyman's yard, and you can fetch it again from the Vehicles menu, so you can't lose them for good.</li>
  </ul>
  <p>There's no trophy tied to the collection, according to GTABase via Stealthy Gaming. For everything else in the edition, see our <a href="/editions/">Standard vs Ultimate guide</a>, and for other rare rides, <a href="/news/gta-6-special-cars-spiderweb-coquette-growler-gold-cars/">the special cars behind locked doors</a>.</p>""",
        sources=[("Push Square: GTA 6 Wyman's Classic Car Locations", "https://pushsquare.com/guides/gta-6-wymans-classic-car-locations"),
                 ("GamesRadar+: GTA 6 Wyman's cars", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-wymans-cars/"),
                 ("Stealthy Gaming: GTA 6 Wyman cars", "https://stealthygaming.com/gta-6-wyman-cars/")],
    ),
    dict(
        slug="gta-6-banned-in-iraq",
        date="2026-12-10",
        title="Iraq bans GTA 6, with fines of 30 million dinars for anyone who keeps selling it",
        desc="Iraq's Communications and Media Commission banned GTA VI on December 9, citing violence and content against public morals. Sellers and distributors face a fine of 30 million dinars, about $20,000, per violation.",
        fig=art.iraq_ban,
        body="""
  <p>GTA VI is now officially banned in Iraq. The country's media regulator, the <b>Communications and Media Commission</b> (CMC), announced the ban on December 9 through the state news agency INA, AFP reports. As far as we can find, it's the first government to ban GTA VI by name since launch. AFP notes Tajikistan already bans the Grand Theft Auto series as a whole.</p>
  <h2>What the ban covers</h2>
  <ul>
    <li><b>No selling or distributing the game in Iraq.</b> The CMC's regulation covers producing, importing, publishing or circulating games with excessive or unjustified violence, or that encourage criminal behaviour (Iraq Business News, 964media).</li>
    <li><b>Fines of 30 million Iraqi dinars</b>, about $20,000 at the official rate, for each recorded violation, plus possible court referral for licensed businesses.</li>
    <li><b>Stores and platforms.</b> The CMC says it will write to the developer, the publisher and the online stores to stop sales in Iraq. Rockstar, Sony and Microsoft haven't commented as of December 10.</li>
    <li><b>Kurdistan Region.</b> 964media reports the region's communications ministry will tell internet providers to block the game once it gets the official letter from Baghdad, starting with its optional family internet packages.</li>
  </ul>
  <h2>Why</h2>
  <p>The commission says the game shows crimes, assaults and violence, and material that goes against public morals, and that the ban is meant to protect children in particular. It also asked parents to check age ratings. Iraq Business News says the CMC called blocking a last resort after looking at other options.</p>
  <h2>Context</h2>
  <p>Iraq has banned games before: AFP notes it blocked Roblox in 2025 over child safety concerns. 964media reports that a union of Islamic scholars in the Kurdistan Region had already declared the game forbidden on launch day, November 19. What we can't say yet is how the ban will work in practice for people who already own the game, since nothing reported so far mentions playing it. Elsewhere, the only regional difference we know of is Japan's <a href="/news/gta-6-japan-version-censored-cero-z/">censored CERO Z version</a>. More on where the game is sold is on our <a href="/platforms/">platforms page</a>.</p>""",
        sources=[("Dawn (AFP): Iraq bans smash hit Grand Theft Auto VI over 'harmful' content", "https://www.dawn.com/news/2050111/iraq-bans-smash-hit-grand-theft-auto-vi-over-harmful-content"),
                 ("964media: GTA VI banned in Iraq as sellers threatened with $19K fine", "https://en.964media.com/57052/"),
                 ("Iraq Business News: GTA VI Banned in Iraq", "https://www.iraq-businessnews.com/2026/12/09/gta-vi-banned-in-iraq/"),
                 ("The Jerusalem Post: Iraq's media regulator bans Grand Theft Auto VI", "https://www.jpost.com/business-and-innovation/article-917622")],
    ),
    dict(
        slug="gta-6-carly-rae-jepsen-run-away-with-me-hot-100",
        date="2026-12-10",
        title="GTA 6 puts Carly Rae Jepsen's Run Away With Me on the Billboard Hot 100 for the first time, 11 years late",
        desc="Run Away With Me debuted at No. 89 on the Hot 100 dated December 12, after 3.4 million US streams in a week. Grand Theft Auto VI: The Album spent a second week at No. 1 on the Billboard 200.",
        fig=art.hot100_debut,
        body="""
  <p>The song everyone remembers from GTA VI's first chapter has finally made the main US singles chart. <b>Carly Rae Jepsen's "Run Away With Me"</b>, a 2015 single from her album <i>E•MO•TION</i>, debuted at <b>No. 89 on the Billboard Hot 100</b> dated December 12. It never charted there when it came out. Pitchfork, Yahoo Entertainment and Dork all reported the debut on December 8 and 9.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>3.4 million official US streams</b> in the week of November 27 to December 3, up 89% on the week before, according to Luminate data reported by Inquisitr.</li>
    <li><b>Jepsen's first Hot 100 entry since 2015,</b> when "I Really Like You" peaked at No. 39. "Call Me Maybe" spent nine weeks at No. 1 in 2012.</li>
    <li><b>It had already gone further in the UK,</b> reaching No. 28 there in November, its highest UK position ever (<a href="/news/gta-6-the-album-number-one-billboard-200/">our earlier chart post</a>).</li>
  </ul>
  <h2>The Album: a second week at No. 1</h2>
  <p><b>Grand Theft Auto VI: The Album</b>, the 34-song soundtrack album from Atlantic Records, was still No. 1 on the Billboard 200 in its second week, Yahoo Entertainment and Inquisitr report. We haven't found the week-two unit figure yet. In the game, "Run Away With Me" also plays on <b>Flash FM</b>, the pop station (Inquisitr).</p>
  <details class="spoiler"><summary>Where the song plays in the story (Chapter 1 spoiler)</summary>
  <p>It's the soundtrack to a scripted sequence in the Chapter 1 mission <b>"Day Release"</b>. Jason and Lucia share a jet ski in a race, go to a yacht party and then drive through Vice City in a sports car as a remix of the song plays.</p>
  </details>
  <h2>What Jepsen said</h2>
  <p>Jepsen bought a PS5 after the song went viral, played the mission and posted that it was "AMAZING" (Yahoo Entertainment, Dork). She told the BBC in November she was glad to see the song getting the attention it never had in 2015. Justice's <a href="/news/gta-6-justice-original-score-december-11/">Original Score</a> is out on December 11, so next week's charts could have more GTA VI music in them. Every station is on our <a href="/radio-stations/">radio guide</a>.</p>""",
        sources=[("Pitchfork via Yahoo: Carly Rae Jepsen's 'Run Away With Me' Makes Hot 100 Debut Thanks to GTA VI", "https://www.yahoo.com/entertainment/music/articles/carly-rae-jepsen-run-away-141201739.html"),
                 ("Yahoo Entertainment: How 'GTA 6' helped catapult Carly Rae Jepsen's 'Run Away With Me' into the Billboard Hot 100", "https://www.yahoo.com/entertainment/music/article/how-gta-6-helped-catapult-carly-rae-jepsens-bubblegum-pop-song-run-away-with-me-into-the-billboard-hot-100-170053361.html"),
                 ("Inquisitr: Carly Rae Jepsen's 'Run Away With Me' debuts at No. 89 on Hot 100 after GTA VI", "https://www.inquisitr.com/carly-rae-jepsen-hot-100-gta-vi/"),
                 ("Dork: Carly Rae Jepsen's 'Run Away With Me' has made the Hot 100, courtesy of a GTA VI yacht party", "https://readdork.com/news/carly-rae-jepsens-run-away-me-made")],
    ),
    dict(
        slug="gta-6-hidden-radio-message-rhythm-of-the-night",
        date="2026-12-09",
        title="GTA 6's radio hides a creepy voice: the Rhythm of the Night message about 'a town you should not see'",
        desc="About 1:48 into Michael Bibi's Rhythm of the Night on CircoLoco Records Radio, a distorted voice describes a road and a town past the marshes, a burning lighthouse and a city under the grass. Nobody has found the place yet.",
        fig=art.radio_message,
        body="""
  <p>GTA VI's newest mystery isn't on the map. It's on the radio. Players have found a distorted voice buried in one of the songs on <b>CircoLoco Records Radio</b>, the house and techno station that's <a href="/news/gta-6-vice-city-dreamin-circoloco-records-album-march-2027/">getting its own album in March</a>. GamesRadar+, GamingBible, NME and Entertainment Weekly have all covered it, and as of December 9 it's unsolved.</p>
  <h2>Where to hear it</h2>
  <ul>
    <li><b>Song:</b> "Rhythm of the Night" by Michael Bibi.</li>
    <li><b>Station:</b> CircoLoco Records Radio. There's no way to pick a song, so drive around with the station on until it comes up.</li>
    <li><b>When:</b> about <b>1 minute 48 seconds</b> into the track. GamesRadar+ and GamingBible give the same time.</li>
    <li><b>Turn the music up and listen closely.</b> The voice is quiet under the beat. Most people heard it first in a clip where YouTuber P0LTERGEIST separated the vocals from the music.</li>
  </ul>
  <h2>What the voice says</h2>
  <p>Going by the reports, it sounds like directions. The voice talks about broken road signs on the edge of Leonida, a stretch where the radio signal fades out, and a road past the marshes to a town that shouldn't exist. It also mentions a lighthouse burning offshore and a city under the grass, and it seems to speak to the player directly. GamingBible picked out the line about "a town you should not see". Some of it can't be made out, and the recording ends with laughter.</p>
  <h2>Where players are looking</h2>
  <ul>
    <li><b>The marshes around Grassrivers</b> are the most common starting point, because the voice mentions marshes.</li>
    <li><b>The road from Vice City to the Keys</b> and a lighthouse southeast of Key Lento, because of the burning lighthouse.</li>
    <li><b>Not the road near Grayson.</b> Middle East Gamer drove a sign-lined road there, and the radio kept playing.</li>
  </ul>
  <p>GamesRadar+ says the account Vice &amp; Cinema marked out an area on the map and found nothing, and that it hadn't seen any player make real progress. Some fans link the message to other unsolved mysteries, like <a href="/news/gta-6-horror-secrets-la-llorona-christine-gliding-man/">the Gliding Man logbooks</a>. That's a theory for now, not a lead.</p>
  <h2>Is it a real puzzle?</h2>
  <p>We don't know yet. Rockstar and Michael Bibi haven't commented. Nobody has shown the voice leading to a mission, a place or an item, so it could be a puzzle, a tease for later content or just atmosphere. It wouldn't be the first time a GTA VI secret took a while to crack, though: the <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">four horses puzzle</a> and the <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">Vice City portal</a> both started as strange clues. We'll update this post if someone finds the town. More secrets are on our <a href="/activities/">activities page</a>.</p>""",
        sources=[("GamesRadar+: GTA 6 is a horror game now that its spookiest unsolved mystery is beaming through car radios", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-is-a-horror-game-now-that-its-spookiest-unsolved-mystery-is-beaming-through-car-radios/"),
                 ("GamingBible: GTA 6's radio is hiding a creepy message about 'a town you should not see'", "https://www.gamingbible.com/news/gta-6-hidden-radio-message-mysterious-town-easter-egg-918850-20261208"),
                 ("NME: 'GTA 6' fan discovers creepy hidden message on radio", "https://www.nme.com/news/gaming-news/gta-grand-theft-auto-6-mystery-radio-circoloco-michael-bibi-rhythm-night-3978091"),
                 ("Entertainment Weekly via AOL: GTA VI players discover a creepy hidden message on the radio", "https://aol.com/articles/gta-vi-players-discover-creepy-180945000.html"),
                 ("Dexerto: Hidden radio message in GTA 6: Rhythm of the Night Easter egg explained", "https://www.dexerto.com/wikis/gta-6/easter-eggs/hidden-radio-message-rhythm-of-the-night/")],
    ),
    dict(
        slug="gta-6-weather-still-stuck-after-01-003-001",
        date="2026-12-09",
        title="GTA 6's weather is still stuck on sunny for many players after update 01.003.001",
        desc="Two patches fixed weather that stayed the same too long, but the December 8 update doesn't mention weather, and players on PS5 and Xbox still report days of clear sky. Here's what's known and what isn't.",
        fig=art.weather_stuck,
        body="""
  <p>The December 8 update, <a href="/news/gta-6-update-01-003-001-patch-notes/">01.003.001</a>, fixed three stuck story missions and had another go at autosave. One thing it didn't touch is the weather. VICE, ComicBook and Tech Times all report players saying Leonida is still stuck in sunshine.</p>
  <h2>What players are reporting</h2>
  <ul>
    <li><b>Long runs of clear sky.</b> ComicBook quotes a Series X player who gets a couple of minutes of light rain before the sky clears for good, and others who say they've seen almost nothing but sun in 100+ hours.</li>
    <li><b>Rain you can hear but not see.</b> One player told VICE they could hear rain but not see it, and got to Chapter 5 without seeing any rain.</li>
    <li><b>Storms in missions.</b> Some players say the only bad weather they've seen was scripted, during story moments.</li>
    <li><b>Not everyone has it.</b> VICE also quotes players whose weather is working fine after the patch, so it doesn't seem to affect every save.</li>
  </ul>
  <h2>What Rockstar has fixed so far</h2>
  <ul>
    <li><b>01.002.002 (November 23):</b> fixed weather that didn't change for long stretches. See <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">the notes</a>.</li>
    <li><b>01.003.000 (November 30):</b> another fix for weather that got stuck or changed too quickly. See <a href="/news/gta-6-update-01-003-000-patch-notes/">the notes</a>.</li>
    <li><b>01.003.001 (December 8):</b> no weather entry. The only related fix is for heat haze, which is a visual effect, not weather.</li>
  </ul>
  <p>That first fix made skies cloudier more often, and some players mistook that for a <a href="/news/gta-6-no-graphics-downgrade-digital-foundry-weather/">graphics downgrade</a>.</p>
  <h2>Is it a bug or just Leonida?</h2>
  <p>Not everyone agrees. Tech Times notes that Kotaku has argued GTA VI's storms are local, so you can drive out of the rain or miss it entirely. If that's true, some players may just be in the wrong place. But two patches with weather fixes show Rockstar treats at least part of it as a bug, and Rockstar hasn't commented on the latest reports.</p>
  <h2>What you can do</h2>
  <p>No fix or workaround is confirmed, so treat "weather fix" videos with care. If storms really are local, driving around more gives you more chances to run into one. Make sure you're on 01.003.001, and if the sky still never changes, you can report it to Rockstar Support. We'll update this post when a patch mentions weather. For everything else that's broken or fixed, see the <a href="/reviews/">reviews page</a>.</p>""",
        sources=[("VICE: GTA 6 Update 1.003.001 Is Live, but Players Are Still Complaining About One Major Issue", "https://vice.com/en/article/gta-6-update-1-003-001-is-live-but-players-are-still-complaining-about-one-major-issue"),
                 ("ComicBook: GTA 6 Fans Can't Believe the Game's New Update Still Hasn't Fixed Its Biggest Issue", "https://comicbook.com/gaming/news/gta-6-update-december-8-weather-system-reaction/"),
                 ("Tech Times: GTA 6 Update Fixes Three Missions While Outfit and Weather Bugs Go Unlisted", "https://www.techtimes.com/articles/332363/20261208/gta-6-update-fixes-three-missions-while-outfit-weather-bugs-go-unlisted.htm"),
                 ("PC Gamer: GTA 6 players swore the weather system was broken and the latest patch has confirmed those suspicions", "https://www.pcgamer.com/uk/games/grand-theft-auto/gta-6-players-swore-the-weather-system-was-broken-and-the-latest-patch-has-confirmed-those-suspicions/")],
    ),
    dict(
        slug="gta-6-bafta-games-awards-2027-longlist-12",
        date="2026-12-09",
        title="GTA 6 leads the 2027 BAFTA Games Awards longlist with 12 entries, including Best Game and British Game",
        desc="BAFTA's longlist for its 2027 Games Awards puts GTA VI in nine categories plus three performer slots for Dylan Rourke, Manni L. Perez and Bobby Moynihan. Nominations follow on March 11, and the winners are named in London on April 14.",
        fig=art.bafta_longlist,
        body="""
  <p>Two days before The Game Awards, GTA VI has picked up its first big British awards recognition. BAFTA published the longlist for the <b>2027 BAFTA Games Awards</b> on December 8, and Rockstar's game has more entries than anything else: <b>12</b>. VGC, Variety and GameRant all report the same count.</p>
  <h2>GTA VI's 12 entries</h2>
  <ul>
    <li><b>Best Game</b></li>
    <li><b>British Game</b></li>
    <li><b>Animation</b></li>
    <li><b>Artistic Achievement</b></li>
    <li><b>Audio Achievement</b></li>
    <li><b>Game Design</b></li>
    <li><b>Music</b></li>
    <li><b>Narrative</b></li>
    <li><b>Technical Achievement</b></li>
    <li><b>Performer in a Leading Role</b>: <b>Dylan Rourke</b> (Jason) and <b>Manni L. Perez</b> (Lucia), two separate entries</li>
    <li><b>Performer in a Supporting Role</b>: <b>Bobby Moynihan</b></li>
  </ul>
  <p>That's the first time an awards body has named Jason's actor. At The Game Awards, only Manni L. Perez is nominated. Rourke had already confirmed the role himself in a launch-day Instagram post with Perez. BAFTA's list doesn't say which character Moynihan plays, and Rockstar hasn't said either, so we're leaving that out.</p>
  <h2>Who else is on it</h2>
  <p>Counting from VGC's lists, the games with the most entries after GTA VI are <b>007 First Light</b> (11), <b>Star Wars: Galactic Racer</b> (10), <b>Control Resonant</b> (9) and <b>Resident Evil Requiem</b> (8). VGC also points out that <b>The Legend of Zelda: Ocarina of Time</b>, one of GTA VI's Game of the Year rivals at The Game Awards, isn't in BAFTA's Best Game list, because BAFTA doesn't allow remakes and remasters in its biggest categories.</p>
  <h2>A longlist, not the nominations</h2>
  <p>Some headlines call these "nominations", but BAFTA's own timetable calls this stage the longlist. The games still have to make the shortlist:</p>
  <ul>
    <li><b>Eligibility:</b> games released in the UK between November 15, 2025 and November 19, 2026, so GTA VI qualified on its launch day.</li>
    <li><b>Voting:</b> VGC says BAFTA members vote on Best Game and British Game from February. Juries decide the other categories.</li>
    <li><b>Nominations:</b> Thursday, March 11, 2027.</li>
    <li><b>Ceremony:</b> Wednesday, April 14, 2027, in London.</li>
  </ul>
  <h2>Before then: The Game Awards</h2>
  <p>GTA VI's next awards night is much sooner. <a href="/news/gta-6-game-awards-2026-eight-nominations/">The Game Awards</a> is on Thursday, December 10, where it has eight nominations, including Game of the Year, and is one of five Players' Voice finalists. Fan voting closes at 6pm PT on December 9. Critics' scores are on the <a href="/reviews/">reviews page</a>.</p>""",
        sources=[("VGC: GTA 6 leads BAFTA Games Awards 2027 longlist with 12 nominations", "https://www.videogameschronicle.com/news/gta-6-leads-bafta-games-awards-2027-longlist-with-12-nominations/"),
                 ("Variety: 'GTA 6' Tops 2027 BAFTA Game Awards Nominations With 12 Nods", "https://variety.com/2026/awards/news/gta-6-nominations-2027-bafta-game-awards-1236968840/"),
                 ("GameRant: BAFTA Announces 2027 Games Awards Longlist, GTA 6 Gets 12 Nominations", "https://gamerant.com/bafta-2027-games-awards-longlist-gta-6-nominations/"),
                 ("BAFTA: 2027 BAFTA Games Awards now open for entries (key dates)", "https://www.bafta.org/media-centre/press-releases/2027-bafta-games-awards-entries-open/"),
                 ("BAFTA: BAFTA announces 2027 BAFTA Games Awards Longlist", "https://www.bafta.org/media-centre/press-releases/2027-games-awards-longlist/"),
                 ("GGRecon: Dylan Rourke finally confirms he plays Jason in GTA 6", "https://www.ggrecon.com/articles/gta-6-jason-actor-dylan-rourke-confirmed/")],
    ),
    dict(
        slug="gta-6-stash-bag-glitch-patched-01-003-001",
        date="2026-12-09",
        title="Rockstar has quietly patched GTA 6's stash bag money glitch in update 01.003.001",
        desc="The stash bag duplication trick survived GTA VI's second patch but not the third. GamesRadar tested it on PS5 after the December 8 update and it no longer works, even though Rockstar's patch notes don't mention it.",
        fig=art.stash_patched,
        body="""
  <p>When <a href="/news/gta-6-update-01-003-001-patch-notes/">update 01.003.001</a> came out on December 8, its notes said nothing about the <a href="/news/gta-6-stash-bag-duplication-money-glitch/">stash bag duplication glitch</a>, and nobody had tested it yet. Now they have. The glitch is gone.</p>
  <h2>What the tests show</h2>
  <ul>
    <li><b>GamesRadar+</b> tried it on PS5 after updating and says it no longer works: dropping a stash bag and picking it up again doesn't add anything to it. Its verdict: "Rest in peace, GTA 6 money glitch".</li>
    <li><b>ComicBook</b>, <b>GTABoom</b> and <b>VGTimes</b> report the same thing from player tests. VGTimes says it has been confirmed on both PS5 and Xbox Series X.</li>
    <li>The fix isn't in Rockstar's patch notes. The update only lists mission, autosave and graphics fixes. That's the same thing that happened with the first-person phone glitch, which 01.003.000 removed without mentioning it.</li>
  </ul>
  <p>The trick lasted 19 days: players found it at the end of launch week, and it <a href="/news/gta-6-update-01-003-000-first-person-glitch-removed-stash-glitch-survives/">survived 01.003.000</a> on November 30.</p>
  <h2>Do you lose the money you made?</h2>
  <p>No outlet reports that money is being taken back. GamesRadar, ComicBook and VGTimes don't mention anything being removed from BuckMe or from players' cash, and Rockstar hasn't commented. GTA VI is a single-player game, so there's no online economy for the glitch to affect.</p>
  <h2>Is there another money glitch?</h2>
  <p>Not one that's confirmed. ComicBook says players are already hunting for a replacement, but nobody has reported a working one on 01.003.001. GTABoom adds that the Apollo Aggregates loot loop stopped respawning loot after 01.003.000. Be careful with "new money glitch" videos for now. If you want to try one, make a <a href="/how-to-save/">manual save</a> first.</p>
  <p>The honest ways to make money still work, and robberies, fences and BuckMe interest are all covered in our <a href="/make-money/">money guide</a>.</p>""",
        sources=[("GamesRadar+: It took 19 days, but Rockstar has finally killed GTA 6's stash bag money exploit", "https://www.gamesradar.com/games/grand-theft-auto/it-took-19-days-but-rockstar-has-finally-killed-gta-6s-stash-bag-money-exploit/"),
                 ("ComicBook: New GTA 6 Update Just Removed the Game's Infinite Money Glitch", "https://comicbook.com/gaming/news/new-gta-6-update-just-removed-the-games-infinite-money-glitch-but-players-are-already-scrambling-to-find-another/"),
                 ("GTABoom: Update 1.003.001: Rockstar finally fixed the GTA 6 stash bag money glitch", "https://www.gtaboom.com/update-1003001-rockstar-finally-fixed-the-gta-6-stash-bag-money-glitch-2640"),
                 ("VGTimes: Rockstar quietly patches out infinite money glitch in GTA 6", "https://vgtimes.com/gaming-news/177231-rockstar-quietly-patches-out-infinite-money-glitch-in-gta-6.html")],
    ),
    dict(
        slug="gta-6-update-01-003-001-patch-notes",
        date="2026-12-08",
        title="GTA 6 update 01.003.001 is out: three stuck story missions fixed, and another go at autosave",
        desc="GTA VI's third post-launch update is small: about 612 MB on PS5 and 1.77 GB on Xbox. Rockstar's notes fix Fully Catered, Power Play and The Cartel Heist, improve autosave again and clear up invisible player models, the Joey's Mod Shop trap and wanted levels.",
        fig=art.patch_four,
        body="""
  <p>Eight days after <a href="/news/gta-6-update-01-003-000-patch-notes/">the 100-plus fixes in 01.003.000</a>, Rockstar released GTA VI's third update today, December 8. It's version <b>01.003.001</b> on PS5 and <b>1.0.3.1</b> on Xbox Series X|S. The notes are on Rockstar's support site, and VGC, VICE, GameRant and PlayStation LifeStyle all list the same fixes. It's a short list this time, aimed mostly at missions that wouldn't finish.</p>
  <h2>Size and rollout</h2>
  <ul>
    <li><b>PS5:</b> about 612 MB (RockstarINTEL; VICE and VGC say about 600 MB). It goes out in stages again. RockstarINTEL reports a third of players at 10am GMT, another third at 1pm and everyone else at 4pm, the same pattern as last time. If it hasn't arrived, press Options on GTA VI's tile and choose Check for Update.</li>
    <li><b>Xbox Series X|S:</b> about 1.77 GB, available to everyone at once, per RockstarINTEL and VICE.</li>
    <li>Earlier patches came out on Mondays. This one came on a Tuesday, a day later than some sites had predicted.</li>
  </ul>
  <h2>Three story missions fixed</h2>
  <ul>
    <li><b>Fully Catered:</b> it could appear twice in your mission list and crash the game when you finished it. Both are fixed. On 01.003.000 the advice was to restart the game to clear the duplicate. Now the patch handles it.</li>
    <li><b>Power Play:</b> some players couldn't photograph the items the mission asks for, or flip the whiteboard, so they couldn't finish it. Fixed.</li>
    <li><b><a href="/walkthrough/the-cartel-heist/">The Cartel Heist</a>:</b> if you died during the mission, the explosive bags could vanish from the van and leave you stuck. Fixed.</li>
  </ul>
  <p>If you've been stuck on one of these, update, then load your last save before the mission and start it again.</p>
  <h2>Everything else</h2>
  <ul>
    <li><b>Autosave:</b> "improved", in Rockstar's word. This is the third patch in a row to touch autosave, and VGC notes players have reported losing early progress. The notes don't say every save problem is gone, so keep making manual saves (<a href="/how-to-save/">how to save</a>).</li>
    <li><b>Player models</b> that appeared merged together or turned invisible.</li>
    <li>Getting <b>stuck in Joey's Mod Shop</b>.</li>
    <li>Falling <b>through the map while using the phone</b>.</li>
    <li><b>Wanted levels</b> not being applied correctly.</li>
    <li>A <b>heat haze</b> graphics glitch, <b>LOD pop-in</b> (objects swapping detail as you get closer), wrong links on Store page tiles, and text errors in some languages.</li>
  </ul>
  <h2>What isn't in it</h2>
  <ul>
    <li><b>No performance changes.</b> There's still no 60 fps mode on any console. See <a href="/frame-rate/">our frame rate page</a>.</li>
    <li><b>Nothing on the <a href="/news/gta-6-stash-bag-duplication-money-glitch/">stash bag glitch</a></b> in the notes. <i>Update, December 9:</i> it's been fixed anyway. GamesRadar tested it on PS5 after updating and it no longer works. <a href="/news/gta-6-stash-bag-glitch-patched-01-003-001/">The stash bag glitch is patched</a>.</li>
    <li><b>No new content.</b> No holiday event, no new vehicles or missions, and still no word on PC or an online mode.</li>
    <li><b>No weather fix.</b> <i>Update, December 9:</i> players on both consoles still report days of clear sky. <a href="/news/gta-6-weather-still-stuck-after-01-003-001/">The weather complaints</a>.</li>
  </ul>
  <p class="note">RockstarINTEL reports, citing a community dataminer, that this build was made on December 4. That's a detail about when the build was made, not about what's in it. We haven't used anything from the game files.</p>
  <p>Earlier patches: <a href="/news/gta-6-update-01-003-000-patch-notes/">01.003.000</a> (November 30) and <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">01.002.002</a> (November 23).</p>""",
        sources=[("Rockstar Support: GTA VI title update notes (PS5, Xbox Series X|S)", "https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s"),
                 ("VGC: GTA 6 has a new update which fixes more autosave issues and other mission bugs", "https://videogameschronicle.com/news/gta-6-has-a-new-update-which-fixes-more-autosave-issues-and-other-mission-bugs"),
                 ("VICE: GTA 6 Update 1.003.001 Is Live Today", "https://vice.com/en/article/gta-6-update-1-003-001-patch-notes"),
                 ("RockstarINTEL: New GTA VI Update Released, 1.0.3.1 Rollout Details", "https://rockstarintel.com/new-gta-vi-update-released-1-0-3-1-rollout-details/"),
                 ("GameRant: GTA 6 Issues Official Patch Notes for December 8 Update", "https://gamerant.com/gta-6-update-patch-notes-december-8-2026/"),
                 ("PlayStation LifeStyle: GTA 6 PS5 Update 1.003.001 Rolling Out, Patch Notes Released", "https://www.playstationlifestyle.net/2026/12/08/gta-6-ps5-update-december-8-2026-patch-notes"),
                 ("PlayStationInfo: GTA 6 gets a new update and Rockstar once again tackles a particularly annoying issue", "https://www.playstationinfo.de/en/2026/12/08/gta-6-gets-a-new-update-and-rockstar-once-again-tackles-a-particularly-annoying-issue/")],
    ),
    dict(
        slug="gta-6-vice-city-dreamin-circoloco-records-album-march-2027",
        date="2026-12-08",
        title="GTA 6's third album: Vice City Dreamin' collects the CircoLoco Records Radio station, out in March 2027",
        desc="Rockstar and CircoLoco Records are releasing Vice City Dreamin', the full set of tracks from GTA VI's CircoLoco Records Radio, in March 2027. The first single, Larry Latenight's \"Addicted\", is streaming now.",
        fig=art.three_albums,
        body="""
  <p>GTA VI is getting a third official album. Rockstar announced on its Newswire that <b>CircoLoco Records</b> will release <b>Vice City Dreamin'</b> in <b>March 2027</b>. The album has the full set of tracks you hear on <b>CircoLoco Records Radio</b>, the game's underground house and techno station.</p>
  <h2>What we know</h2>
  <ul>
    <li><b>What's on it:</b> Rockstar calls it "the complete collection" of tracks from CircoLoco Records Radio. Gamers Heroes names Skream, Prospa, ANOTR, Jimi Jules, PAWSA and Jamback among the artists.</li>
    <li><b>First single:</b> "Addicted" by <b>Larry Latenight</b> is already on the big streaming services. The label calls it the track's official debut.</li>
    <li><b>The station:</b> in the game it's hosted by Antonio and DJ Seth, who play music from the label's past, present and future (Gamers Heroes).</li>
    <li><b>Not announced yet:</b> an exact date, the track list, and whether there'll be vinyl or CD as well as digital.</li>
  </ul>
  <h2>How it fits with the other two albums</h2>
  <ul>
    <li><b>GTA VI: The Album</b> (November 20): 34 licensed songs made with Atlantic Records. It went to <a href="/news/gta-6-the-album-number-one-billboard-200/">No. 1 on the Billboard 200</a>.</li>
    <li><b>Original Score by Justice</b> (December 11): the music Justice composed for the game itself, not radio songs. <a href="/news/gta-6-justice-original-score-december-11/">Formats and prices</a>.</li>
    <li><b>Vice City Dreamin'</b> (March 2027): the first album to cover a whole in-game station. Rockstar hasn't said whether albums of other stations will follow.</li>
  </ul>
  <p>The CircoLoco album was announced on December 4, the same day Geoff Keighley confirmed a <a href="/news/gta-6-game-awards-2026-eight-nominations/">live "Music of Grand Theft Auto VI" performance</a> for The Game Awards on December 10. For every station and host, see our <a href="/radio-stations/">radio stations guide</a>.</p>""",
        sources=[("Rockstar Newswire: CircoLoco Records Presents Vice City Dreamin'", "https://www.rockstargames.com/newswire/article/o3953831k8932o/circoloco-records-presents-vice-city-dreamin"),
                 ("Gamers Heroes: Vice City Dreamin' album from CircoLoco Records launching in March", "https://www.gamersheroes.com/gaming-news/vice-city-dreamin-album-from-circoloco-records-launching-in-march/"),
                 ("SavePoint: GTA 6: Vice City Dreamin', the CircoLoco Records Radio album, arrives in March 2027", "https://savepointmag.com/2026/12/06/gta-6-vice-city-dreamin-circoloco-records-album-march-2027/")],
    ),
    dict(
        slug="gta-6-paper-map-rockstar-store-99-cents",
        date="2026-12-08",
        title="GTA 6's paper map is on the Rockstar Store: 99 cents, or free with any physical order",
        desc="Rockstar now sells a printed, double-sided Leonida map and cover art poster for $0.99 / £0.99, and puts one free in physical store orders while supplies last. What it costs to ship, the free print-at-home files, and the new merch that arrived with it.",
        fig=art.paper_map,
        body="""
  <p>Every Grand Theft Auto from GTA III to GTA V came with a fold-out map in the box. GTA VI's boxed edition doesn't have one, and GamesRadar+ pointed that out when Rockstar first described its plans before launch. The printed map Rockstar promised then is now on sale. RockstarINTEL and TechRadar reported it on December 3 and 4.</p>
  <h2>What you get</h2>
  <ul>
    <li><b>The item:</b> the "Double-Sided Leonida Map and Cover Art Poster": Rockstar's map of Leonida on one side and the GTA VI cover art on the other.</li>
    <li><b>Size and paper:</b> 18½ × 25<sup>15</sup>⁄<sub>16</sub> inches on gloss paper. RockstarINTEL says it ships <b>folded</b>, not rolled, so it will have creases, like the old in-box maps.</li>
    <li><b>Price:</b> $0.99 in the US, £0.99 in the UK, or the local equivalent. You can buy up to four at a time.</li>
  </ul>
  <h2>How to get it for free</h2>
  <p>For a limited time, the Rockstar Store adds <b>one free map to any order with a physical item</b> in it, while supplies last. RockstarINTEL's tip: don't put the map in your basket yourself if you're already buying something physical, or you'll pay for it.</p>
  <p>If you only want the map, shipping is the catch. TechRadar found UK delivery at £6.91 (Royal Mail Tracked 48), so about £7.90 in total, and US delivery at around $10. Readers on Reddit reported much more elsewhere: about $32 to Canada and about AU$29 to Australia. TechRadar's headline sums up how many fans feel: "what a joke, we used to get them for free".</p>
  <h2>Or print it yourself</h2>
  <p>Rockstar has offered the same map and cover art as free high-resolution files since launch day. TechRadar says they're on the official GTA VI site under <b>Media</b>, then <b>Artwork</b>. Our <a href="/map/">interactive map</a> also uses Rockstar's official map file as its base layer, with every location we've checked marked on top.</p>
  <h2>Christmas timing and new merch</h2>
  <p>RockstarINTEL says Rockstar advises ordering by <b>December 17</b> if you want items before Christmas. The store's GTA VI collection was also restocked on December 3. GameLeap lists a Golden Bear varsity jacket, a Winmau dartboard set, Vice City Manatees sports gear (a cap, jerseys, a football and a manatee plush), "I Heart VC" souvenirs, and new tees and hoodies.</p>
  <p class="note">The map is official Rockstar merchandise, but supplies of the free one are limited and Rockstar hasn't said how many there are. Prices and shipping costs above are the ones the outlets saw on December 3 and 4, and they vary by country.</p>
  <p>For what's on the map, see <a href="/map-size/">Leonida's five counties and size</a>.</p>""",
        sources=[("RockstarINTEL: Physical GTA VI paper map is now available from Rockstar as a free gift", "https://rockstarintel.com/official-gta-vi-paper-map-is-finally-available-to-buy-from-rockstar/"),
                 ("TechRadar: Rockstar's official GTA 6 map is now on sale, but shipping is ridiculous", "https://www.techradar.com/gaming/what-a-joke-we-used-to-get-them-for-free-rockstars-official-gta-6-map-is-now-on-sale-but-shipping-is-ridiculous-although-some-gamers-have-workarounds"),
                 ("GamesRadar+: The Grand Theft Auto bonus that used to be free with every physical game is now a separate $1 purchase", "https://gamesradar.com/games/grand-theft-auto/the-grand-theft-auto-bonus-that-used-to-be-free-with-every-physical-game-is-now-a-separate-usd1-purchase-for-gta-6"),
                 ("BGR: You can get your own physical GTA 6 map for $1", "https://www.bgr.com/2322430/how-to-get-physical-gta-6-map/"),
                 ("GameLeap: New Rockstar Store merch adds Manatees gear and varsity jacket", "https://www.gameleap.com/articles/gta-6-new-rockstar-store-merch-adds-manatees-gear-and-varsity-jacket")],
    ),
    dict(
        slug="gta-6-christmas-house-key-lento",
        date="2026-12-08",
        title="GTA 6's Christmas house: where to find Key Lento's festive stilt house, its Santa poodle and the Rudolph Tao",
        desc="Leonida has no snow and no holiday event, but one house in Key Lento is decorated for Christmas all year. Where it is, the three things to scan there, and how to take the boat.",
        fig=art.christmas_house,
        body="""
  <p>Rockstar hasn't announced any holiday content for GTA VI, and it doesn't snow in Leonida. If you want some Christmas spirit this month, though, there's one house in the Keys that never takes its decorations down. Gfinity, Push Square and Critical Hits all describe it the same way.</p>
  <h2>Where it is</h2>
  <ul>
    <li><b>Key Lento</b>, in the Leonida Keys. Push Square puts it on <b>Sunset Dr</b>.</li>
    <li>Gfinity says it's southwest of the <b>Badger R&amp;D Tower</b>, near Key Lento's Fleeca branch. Critical Hits puts it on Key Lento's north coast, about 800 metres southwest of Jason's first house.</li>
    <li>It's a house on stilts with a deck all the way round, covered in string lights, candy canes, snowmen and Santa figures, with a sleigh and reindeer on the roof. Go at night to see the lights on. You can climb up and stand on the sleigh.</li>
  </ul>
  <p>It's in the starting area, so you can visit early in the story.</p>
  <h2>Three things to scan</h2>
  <ul>
    <li><b>The house.</b> Scan it with the WAiNK app and it's added to your Curiosities. Push Square counts 35 Curiosities in total, and scanning them counts toward the "You WAiNKer" trophy. WAiNK scans also count toward <a href="/100-percent/">100% completion</a>.</li>
    <li><b>The festive poodle.</b> A dog in a Santa outfit wanders outside. Pet it and scan it for your animal log.</li>
    <li><b>The boat.</b> The green boat out front is called the <b>Rudolph Tao</b>. Scan it for your vehicle log.</li>
  </ul>
  <h2>Taking the boat</h2>
  <p>The Rudolph Tao sits out of the water in front of the house. Gfinity and Critical Hits say you can tow it away with any vehicle that has a tow hitch and launch it. It's locked and has an alarm, but no tracker.</p>
  <p class="note">This is a permanent part of the map, not a seasonal event: it's been there since launch. The only seasonal change players have spotted so far is a <a href="/news/gta-6-thanksgiving-radio-ad-holiday-content/">Thanksgiving radio ad</a>. If a Christmas ad or anything else festive turns up in December, we'll report it.</p>
  <p>More things to find are on <a href="/activities/">things to do in Leonida</a> and the <a href="/collectibles/">collectibles page</a>.</p>""",
        sources=[("Gfinity: GTA 6 Christmas House location and all collectibles", "https://www.gfinityesports.com/article/gta-6-christmas-house-location-all-collectibles"),
                 ("Push Square: GTA 6 WAiNK Curiosities locations", "https://pushsquare.com/guides/gta-6-waink-curiosities-locations"),
                 ("Critical Hits: GTA 6, como encontrar a Casa de Natal em Key Lento", "https://criticalhits.com.br/dicas/gta-6-como-encontrar-a-casa-de-natal-em-key-lento/")],
    ),
    dict(
        slug="gta-6-giant-crab-pennywise-elevator-painted-tunnel",
        date="2026-12-07",
        title="Three GTA 6 secrets we hadn't covered: a giant crab with a unique SMG, a killer clown in an elevator and a fake tunnel",
        desc="A swamp research outpost in Pelican Valley hides a giant crab, two keypad codes and the Crabshack VF5 SMG. Plus the IT-style clown in an Ocean Beach hotel elevator and the Road Runner-style painted tunnel in Vice City.",
        fig=art.crab_clown_tunnel,
        body="""
  <p>Players found these three in GTA VI's first week, and guides have since agreed on how they work. None of them touches the main story.</p>
  <h2>The giant crab (Pelican Valley)</h2>
  <p>This is the one worth your time, because it ends with a weapon you can't buy. Gfinity and KeenGamer describe the same steps.</p>
  <ul>
    <li><b>Where:</b> an abandoned research outpost on a small island in the swamps southwest of the Pelican Valley label on the map, north of the Keys. KeenGamer calls it Pelican Valley Outpost in Gullet Marsh, Mariana County. Take a boat, because the water is full of alligators.</li>
    <li><b>Power first:</b> the shack is dark. Turn on the breaker box on the outside wall near the blue crab cages.</li>
    <li><b>The puzzle:</b> a password carved into the bedroom floorboards gets you into the researcher's computer, and a note there tells you how to work out the safe code from the lab's records. The safe holds some cash and a second code for the boathouse at the end of the walkway.</li>
    <li><b>The crab:</b> on your way out, a giant crab attacks in a short scene. You can't kill her. Break free with the on-screen prompts and she disappears into the swamp.</li>
  </ul>
  <details class="spoiler"><summary>Puzzle solution: the codes and the reward</summary>
  <p>The computer password is <b>CLEAVES</b>. The note says the safe code is "double success", and the lab's records show only experiment 36 worked, so the safe code is <b>0072</b>. The note in the safe gives the boathouse code, <b>0212</b>. Inside the boathouse, next to a body, are the <b>Crabshack VF5</b> SMG and a bag of marked bills. KeenGamer puts the safe cash at about $1,100 and the marked bills at up to about $10,000, depending on where you sell them, and says there's a jet ski in the boathouse too.</p>
  </details>
  <h2>The clown in the elevator (Ocean Beach)</h2>
  <p>Dread Central, VICE and NoobFeed all describe a nod to Stephen King's <i>IT</i> in a hotel on the bay side of Ocean Beach. VICE and Dread Central name it as the <b>Haymarket</b> building.</p>
  <ul>
    <li>Go into the lobby at night and find the elevator with an "out of order" sign and a red balloon.</li>
    <li>Call the elevator next to it and ride it up. Balloons fill the car, the lights flicker, and a clown with a blade lunges at you before everything goes dark.</li>
    <li>When the doors open you're in an ordinary hallway. VICE says a Carnival Ticket on the floor is a coupon for free underpants. That's the whole reward.</li>
  </ul>
  <p class="note">The guides disagree on the time window: VICE says 10pm to 2am, NoobFeed says 2am to 4am. If the out-of-order sign isn't there, come back at a different hour.</p>
  <h2>The fake tunnel (Vice City)</h2>
  <p>A mural in the <b>Vice Decor District</b> shows a road running under a bridge, painted to line up with the real street. Players compared it to Wile E. Coyote's painted tunnel in the Road Runner cartoons as soon as clips spread on November 23. Dexerto's directions: start at the Fufu clothing store and head about 160 metres southeast, towards a gas station.</p>
  <p>It's a solid wall. Drive into it fast and you'll wreck your car and hurt Jason or Lucia. There's no reward and no hidden passage, so this one is only a joke (and a good way to fool a friend).</p>
  <p class="note">Rockstar hasn't commented on any of these three, and it hasn't said which films or cartoons it was thinking of. The links to <i>IT</i> and the Road Runner cartoons are what players and the outlets above saw in them.</p>
  <p>For more, see our <a href="/news/gta-6-horror-secrets-la-llorona-christine-gliding-man/">horror secrets</a>, the <a href="/weapons/">weapons guide</a> for other unique weapons, and <a href="/activities/">things to do in Leonida</a>.</p>""",
        sources=[("Gfinity: GTA 6, how to find the giant mutant crab", "https://www.gfinityesports.com/article/gta-6-how-to-find-the-giant-mutant-crab"),
                 ("KeenGamer: GTA 6 giant crab location and safe code", "https://www.keengamer.com/articles/guides/gta-6-giant-crab-location-and-safe-code/"),
                 ("Dread Central: GTA 6 pays homage to IT with a creepy clown elevator encounter", "https://www.dreadcentral.com/gaming/598700/gta-6-pennywise-clown-elevator/"),
                 ("VICE: GTA 6 Pennywise IT easter egg", "https://www.vice.com/en/article/gta-6-pennywise-it-easter-egg/"),
                 ("NoobFeed: How to find the Pennywise easter egg in GTA 6", "https://www.noobfeed.com/articles/gta-6-pennywise-easter-egg"),
                 ("Dexerto: GTA 6 Looney Tunes easter egg, where to find the fake tunnel wall", "https://www.dexerto.com/wikis/gta-6/easter-eggs/looney-tunes-easter-egg/"),
                 ("Analytics Insight: GTA 6's funniest easter egg can be its most unexpected road hazard", "https://www.analyticsinsight.net/news/gta-6s-funniest-easter-egg-can-be-its-most-unexpected-road-hazard")],
    ),
    dict(
        slug="gta-6-horror-secrets-la-llorona-christine-gliding-man",
        date="2026-12-07",
        title="GTA 6 after dark: a crying ghost on a Lummox County road, Stephen King's Christine and the unsolved Gliding Man",
        desc="Three of GTA VI's creepiest secrets: how to meet the La Llorona-style ghost woman and get rid of the haunted car she leaves you, where the red 'possessed' car sits, and what the fire tower logbooks say about the Gliding Man.",
        fig=art.horror_secrets,
        body="""
  <p>Rockstar has never been shy about horror in an open world, and Leonida's north has turned out to be the spooky part of the map. Players have already found <a href="/news/gta-6-bigfoot-skunk-ape-kirk-questline/">Bigfoot</a> and a <a href="/news/gta-6-marbelle-hotel-silent-hill-easter-egg-safe-code/">Silent Hill-style hotel</a>. Here are three more, all optional and free of story spoilers.</p>
  <h2>The crying woman (Lummox County)</h2>
  <p>Players call her the Ghost Lady or <b>La Llorona</b>, after the weeping woman of Latin American folklore. GTA BOOM and NoobFeed give the same steps:</p>
  <ul>
    <li><b>Where:</b> the road directly north of the <b>Killtelligence Provisions</b> marker in Lummox County, near Mount Kalaga. Bret Vogel's marker shows up after he texts Jason in Chapter 2. Some players have also met her on back roads around Grayson.</li>
    <li><b>When:</b> between <b>1am and 4am</b> on the game clock.</li>
    <li><b>How:</b> use Split Up so you're alone, then drive the road slowly in a car. The engine cuts out, a pale woman crawls onto the bonnet and up to the windscreen, and she vanishes. Get out to use the Call Out prompt, then get back in for one last scare from the passenger seat.</li>
  </ul>
  <p>There's no cash or trophy for it. GTA BOOM says the car you were driving stays haunted, and she can turn up in it again. The only fixes found so far are selling the car or destroying it, so don't do this in a car you've paid to register.</p>
  <h2>Christine (North Leonard County)</h2>
  <p>Dread Central and Dexerto found a nod to Stephen King's <i>Christine</i>, and John Carpenter's 1983 film of it, in a small garage across from a farmhouse in <b>North Leonard County</b>. Open the door and there's a cherry-red car with chrome trim, a white roof and headlights that glow red. The plate reads <b>P05 ESD</b>. Read it out loud. Dread Central says you can take it for a drive.</p>
  <h2>The Gliding Man (Mount Kalaga)</h2>
  <p>This one has no ending yet. Gfinity has followed the trail across four fire lookout towers around Mount Kalaga: <b>Stone Hills</b>, <b>Kalaga</b>, <b>Switchback</b> and <b>Moreau</b>. Their rangers' logbooks tell a story over a week in June: strange radio signals from Moreau, campfires nobody can explain, a ranger asking who "the gliding man" is, and then a fire at Moreau at 3am on June 16. Moreau's radio only works at night, and the noises get louder towards 3am.</p>
  <ul>
    <li>A note at the top of Stone Hills tower gives a shed code. Gfinity says the shed keypads only worked for them at night.</li>
    <li>The towers give small rewards: tattoo designs to scan at Stone Hills, and cash plus a trading card at Kalaga.</li>
  </ul>
  <p class="note">As of December 6, nobody has found an encounter or a reward at the end of the Gliding Man trail. Some players link it to Leonida's UFO sightings, but nothing in the game confirms that yet. We'll update this post if someone solves it.</p>
  <p>More secrets are listed on <a href="/activities/">things to do in Leonida</a>.</p>""",
        sources=[("GTA BOOM: How to trigger the GTA 6 Ghost Lady in Lummox County", "https://www.gtaboom.com/how-to-trigger-the-gta-6-ghost-lady-in-lummox-county-9d7f"),
                 ("NoobFeed: How to find the Ghost Lady easter egg in GTA 6", "https://www.noobfeed.com/articles/gta-6-ghost-lady-easter-egg"),
                 ("Dread Central: GTA VI hides a Christine easter egg, and the license plate gives it away", "https://www.dreadcentral.com/gaming/599646/gta-vi-christine-car-easter-egg/"),
                 ("Dexerto: Christine (Stephen King) easter egg", "https://dexerto.com/wikis/gta-6/easter-eggs/christine-stephen-king"),
                 ("Gfinity: GTA 6 Gliding Man easter egg explained, all clues and locations so far", "https://www.gfinityesports.com/article/gta-6-gliding-man-easter-egg-explained-all-clues-and-locations-so-far")],
    ),
    dict(
        slug="gta-6-33000-unique-npcs-1000-enterable-buildings",
        date="2026-12-07",
        title="Rockstar puts numbers on Leonida: more than 33,000 unique NPCs and 1,000 buildings you can enter",
        desc="Rockstar's Rob Nelson gave The Washington Post the first hard figures for GTA VI's world: 33,000+ unique NPCs, 1,000+ enterable buildings and 100+ bars. What the numbers mean, and what they don't.",
        fig=art.npc_numbers,
        body="""
  <p>Rockstar rarely gives out numbers about its worlds, but Rob Nelson, its head of development, has now done it for GTA VI. In an interview with The Washington Post's Gene Park, reported by GTA BOOM and Notebookcheck on December 3, he gave three figures:</p>
  <ul>
    <li><b>More than 33,000 unique NPCs</b> who can start an interaction with you on their own, not just walk past.</li>
    <li><b>More than 1,000 buildings</b> you can go inside.</li>
    <li><b>More than 100 bars.</b></li>
  </ul>
  <p>Nelson's summary of the idea, as GTA BOOM quotes it: "There's no background characters. There's only foreground that you're not looking at right now."</p>
  <h2>How Rockstar got there</h2>
  <p>Nelson said the bars and clubs came out of research, including trips to Miami that started in 2015, and that the team watched how people in different Miami neighbourhoods behave. He also said Rockstar stopped adding new places to the map about a year before launch.</p>
  <p>This fits what other Rockstar developers have said since launch. The animation team told IGN it built a separate team so characters of very different sizes and body types could share animations, and Rockstar's own <a href="/news/gta-6-rockstar-developer-notes-play-without-guides/">developer notes</a> mention more than 1,000 NPC routines.</p>
  <h2>What the numbers don't tell you</h2>
  <p class="note">Rockstar hasn't said how it counts a "unique" NPC, so 33,000 may not mean 33,000 completely different people with their own faces and voices. It's also a different figure from the 600,000+ NPC animations Rockstar mentioned before launch. And "enterable" can mean anything from a corner shop to a full mansion.</p>
  <p>Still, it explains why players keep stumbling into side stories. Our <a href="/activities/">things to do</a> page collects the ones worth finding, and the <a href="/map/">map</a> has the places.</p>""",
        sources=[("GTA BOOM: Rob Nelson puts a number on GTA 6 NPCs and enterable buildings for the first time", "https://www.gtaboom.com/rob-nelson-puts-a-number-on-gta-6-npcs-and-enterable-buildings-for-the-first-time-aba6"),
                 ("Notebookcheck: GTA 6 unique NPC count revealed", "https://www.notebookcheck.net/GTA-6-unique-NPC-count-revealed-and-it-s-insane.1467166.0.html"),
                 ("PC Gamer: GTA 6 needed a dedicated team to make sure all its different body types could share animations", "https://www.pcgamer.com/uk/games/grand-theft-auto/gta-6-needed-a-dedicated-team-to-make-sure-all-its-different-body-types-could-share-animations-it-was-a-huge-team-effort/")],
    ),
    dict(
        slug="gta-6-special-cars-spiderweb-coquette-growler-gold-cars",
        date="2026-12-06",
        title="GTA 6's special cars behind locked doors: the Spiderweb Coquette, Vanessa's Growler and three gold cars",
        desc="Some of GTA VI's best cars aren't for sale. They sit in garages that open with a code or a cloned key. Where to find the Spider-Man-style Spiderweb Coquette, the pink Growler and the gold Toros, Tempesta and Dubsta, and how to keep them.",
        fig=art.special_cars,
        body="""
  <p>GTA VI hides a few one-off cars around Leonida that you won't find in traffic or in a showroom. Over the past two weeks, several guide sites have tracked them down. Here are five of them, with the outlets that found them. They're free to take, and you don't need story spoilers to find them.</p>
  <h2>Spiderweb Coquette (Key Lento)</h2>
  <p>A Corvette-style <b>Invetero Coquette</b> with a custom spiderweb finish, which HotCars calls the game's Spider-Man car. Gfinity and Gamesfuze both put it in a locked garage under a <b>party house on Dolphin Drive in Key Lento</b>, in the Leonida Keys.</p>
  <ul>
    <li>Take the outside stairs up into the house. A framed picture inside is dated <b>9/23/19</b>.</li>
    <li>Type that date into the garage keypad downstairs as <b>092319</b>, and the car is yours.</li>
    <li>Gfinity says registering it costs <b>$8,750</b>, and a fence pays $11,200 for it. It's one of the quickest cars in the game, so keep it.</li>
  </ul>
  <h2>Vanessa's Growler (La Perle)</h2>
  <p>A pink <b>Pfister Growler</b> in a garage on <b>Del Rio Boulevard in La Perle</b>, right next to Auntie's Place and across the freeway from Bayside. KeenGamer says the keypad sits under the pink bow graffiti beside the door. The code comes from a laptop puzzle in the Bayside Apartments flat, which you can do from <b>Chapter 3</b>: clues around the flat give you the password, and a message on the laptop gives you the garage code.</p>
  <details class="spoiler"><summary>Show the garage code</summary><p>KeenGamer and GTABoom both give the code as <b>92665</b>.</p></details>
  <h2>The three gold cars</h2>
  <p>Three solid gold cars are parked at expensive addresses. All three need the <b>key cloner</b>, which Randy gives you in the Chapter 3 mission <a href="/walkthrough/steal-the-zorrusso-for-randy/">Steal the Zorrusso for Randy</a>.</p>
  <ul>
    <li><b>Pegassi Lustrous Toros</b>, an Urus-style SUV. KeenGamer puts it in a mansion garage on <b>Casanova Island</b> in Vice-Dale County. Climb the black gate and lift the white garage door on the left of the house.</li>
    <li><b>Pegassi Gold Rush Tempesta</b>, a Huracán-style supercar. KeenGamer finds it in the covered parking at the top of the <b>Crimson Palms Condominiums</b> in Washington Beach, or outside the Cirque de Cuisine restaurant on Shore Drive, Ocean Beach. Scan it with the WAiNK app to make sure it's the gold one.</li>
    <li><b>Benefactor Gilded Dubsta</b>, a gold SUV. Insider Gaming says it's on <b>Starfish Island</b>, in a garage on the left side of the lake behind a mansion (not the first building). Force the double door and it's behind the right-hand side. Before the end of Chapter 3, island security is a problem, so come in by boat from the back or take a taxi.</li>
  </ul>
  <h3>Keeping them</h3>
  <p>The Toros and the Tempesta have <b>Advanced Trackers</b>, so you can't register them straight away. KeenGamer says you first need Randy's job to steal a '64 Declasse Mamba GT, which lets Pay 'n' Spray register tracked cars. Then lose your wanted level and register the car from the Services menu. The Toros costs <b>$29,900</b> to register. Insider Gaming says the Dubsta has no tracker, so you can register it at once.</p>
  <p class="note">Insider Gaming says the three gold cars together complete a challenge called <b>Blinged Up</b>, and that it counts toward the platinum. We haven't seen that in a second source. PowerPyx says the game's 280 "Standout" vehicles, the group these special cars belong to, aren't needed for any trophy. Our <a href="/100-percent/">100% checklist</a> needs 70 of the 80 challenges, so even if Blinged Up counts, you can skip it.</p>
  <h2>More cars you can't buy</h2>
  <ul>
    <li>A <b>Fast &amp; Furious-style green tuner</b> in a Vespucci Island garage. See <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">our easter egg round-up</a>.</li>
    <li><b>Tommy Vercetti's motorbike</b>, your reward for the Vice City portal puzzle. See <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">how the portal works</a>.</li>
  </ul>
  <p>The <a href="/vehicles/">vehicles guide</a> lists all of them in one place, and <a href="/register-cars/">how to register cars</a> explains Pay 'n' Spray and trackers.</p>""",
        sources=[("Gfinity: GTA 6, how to find the Spider-Man car (Spiderweb Coquette)", "https://www.gfinityesports.com/article/gta-6-how-to-find-the-spider-man-car-spiderweb-coquette"),
                 ("Gamesfuze: GTA 6 Spiderweb Coquette car location and garage code", "https://gamesfuze.com/locations/gta-6-spiderweb-coquette-car-location-and-garage-code/"),
                 ("Dexerto: Spiderweb Coquette (GTA 6 wiki)", "https://www.dexerto.com/wikis/gta-6/vehicles/standout/retro/spiderweb-coquette/"),
                 ("KeenGamer: GTA 6 La Perle garage code, location and free car", "https://www.keengamer.com/articles/guides/gta-6-la-perle-garage-code-location-and-free-car/"),
                 ("GTABoom: GTA 6 Vanessa's garage and pink Growler", "https://www.gtaboom.com/gta-6-vanessas-garage-and-pink-growler-7339"),
                 ("KeenGamer: GTA 6 gold Lamborghini Urus and Huracan locations", "https://www.keengamer.com/articles/guides/gta-6-gold-lamborghini-urus-and-huracan-locations/"),
                 ("Insider Gaming: How to find the gold Benefactor Gilded Dubsta in GTA 6", "https://insider-gaming.com/how-to-find-the-gold-benefactor-gilded-dubsta-in-gta-6/"),
                 ("PowerPyx: GTA 6 all vehicles (cars)", "https://www.powerpyx.com/?p=380595")],
    ),
    dict(
        slug="gta-6-national-library-of-france-bnf-development-archive",
        date="2026-12-06",
        title="Rockstar has handed GTA 6's development files to the National Library of France",
        desc="On December 3, Rockstar deposited a hard drive of unreleased GTA VI material at the Bibliothèque nationale de France in Paris, along with the game and Justice's music. What's in it, who can see it, and why it's a first for Rockstar.",
        fig=art.bnf_archive,
        body="""
  <p>GTA VI now has a place in the same library as Victor Hugo's manuscripts. On <b>Thursday, December 3</b>, Rockstar deposited part of the game's development archive at the <b>Bibliothèque nationale de France</b> (BnF), France's national library, at a ceremony at its François-Mitterrand site in Paris, Euronews reports.</p>
  <h2>What Rockstar handed over</h2>
  <ul>
    <li><b>A hard drive of development material.</b> The BnF describes it as sketches, intermediate stages and working versions of the game, material that has never been made public.</li>
    <li><b>The finished game</b>, which French publishers have had to deposit with the BnF since 1992 anyway.</li>
    <li><b>The music.</b> Xavier de Rosnay of Justice, who wrote the game's score, deposited it with Rockstar's VP of music Ivan Pavlovich, according to GTABoom.</li>
  </ul>
  <p>Rockstar's VP of technology, Alex Hadjadj, handed the files to BnF director general Philippe Lonné. Hadjadj said having the studio's work kept alongside Hugo, Proust and Colette was "an immense source of pride".</p>
  <h2>Can you see it?</h2>
  <p>Not online, and not yet. The BnF says the hard drive will be open to <b>researchers from early 2027</b>. Its existing game collection works the same way: titles are available to accredited researchers in the library's research rooms, not to the public on the web. Nobody has said how large the archive is or how much of the development history it covers.</p>
  <h2>Why it matters</h2>
  <p>The BnF has been collecting video games since 1992 and holds more than 22,000 titles. Depositing a finished game is routine. Depositing the internal files behind it is not. GTABoom points out that every earlier look at unreleased Rockstar material came from leaks. This is the first time Rockstar has chosen to hand over its own development files. For a studio that says almost nothing about how it works, that's a notable change.</p>
  <p class="note">If you're in Paris, GTABoom says a free GTA VI display at the MK2 Bibliothèque cinema next to the library runs until December 30. Justice's <a href="/news/gta-6-justice-original-score-december-11/">GTA VI Original Score</a> is out on December 11.</p>""",
        sources=[("Euronews: GTA VI design documents join the collections of France's national library", "https://euronews.com/2026/12/03/gta-vi-design-documents-join-collections-of-frances-national-library"),
                 ("GTABoom: France's national library now hosts never-seen GTA 6 development files", "https://gtaboom.com/france-national-library-now-hosts-never-seen-gta-6-development-files-97d9"),
                 ("Konbini: GTA VI, secret archives of the game are kept in a French library (French)", "https://konbini.com/internet/gta-vi-des-archives-secretes-du-jeu-sont-conservees-dans-une-bibliotheque-francaise")],
    ),
    dict(
        slug="gta-6-guinness-world-record-metacritic-ocarina-of-time",
        date="2026-12-06",
        title="Guinness calls GTA 6 the most critically acclaimed game ever, but Ocarina of Time is back on top at Metacritic",
        desc="Guinness World Records says GTA VI has beaten Ocarina of Time as the most critically acclaimed game. Four days later, Metacritic's all-time list put Zelda back at No. 1. Both still show a 99. Here's why the order changed.",
        fig=art.metacritic_99,
        body="""
  <p>For a few weeks, GTA VI sat at the top of Metacritic's all-time list. Two things have happened since. On <b>December 1</b>, Guinness World Records published a record for GTA VI as the <b>most critically acclaimed video game ever</b>. Then on <b>December 5</b>, Screen Rant and TheGamer reported that <i>The Legend of Zelda: Ocarina of Time</i> had taken the No. 1 spot on Metacritic's "Best Games of All Time" list back.</p>
  <h2>What Guinness counted</h2>
  <p>Guinness bases the record on Metacritic: a <b>99</b> from <b>163 reviews on PS5</b> and <b>14 on Xbox Series X</b>, with no PC version to count yet. It says GTA VI is only the second game to reach 99, after Ocarina of Time in 1998. The 2026 Ocarina remake on Switch 2 has a 95.</p>
  <h2>Why Metacritic's order changed</h2>
  <p>Both games still show a <b>99</b>. Metacritic shows rounded scores but ranks games by the unrounded figure, which VGC noted when GTA VI first went ahead of Zelda on launch week. Since then, a few lower reviews have come in. Screen Rant names KeenGamer (9.3 out of 10), Metro GameCentral (9 out of 10) and Cubed3 (8 out of 10). That was enough to pull GTA VI's unrounded average just below Ocarina's, which has only 22 reviews and hasn't moved in years.</p>
  <p>So GTA VI hasn't been "downgraded". It's the same 99, and one more strong review could swap the order again.</p>
  <h2>User scores are a different story</h2>
  <p>Players' scores on Metacritic tell a different story. Screen Rant puts GTA VI's user score at 6.1, against 9.1 for Ocarina. Dexerto reported on November 21 that both games were being hit with zero-score user reviews, apparently from rival fan groups, and that Metacritic doesn't check whether reviewers own the game. The PlayStation Store, where only owners can rate, showed GTA VI at 4.84 out of 5 at the time.</p>
  <p class="note">Metacritic hasn't published the unrounded scores, so the exact gap between the two games isn't known. Our <a href="/reviews/">reviews page</a> has what critics said.</p>""",
        sources=[("Guinness World Records: GTA VI beats Ocarina of Time to become the most critically acclaimed game ever", "https://www.guinnessworldrecords.com/news/2026/12/gta-vi-beats-ocarina-of-time-to-become-the-most-critically-acclaimed-game-ever"),
                 ("Screen Rant: Zelda: Ocarina of Time overtakes GTA 6 in surprise upset", "https://screenrant.com/gta-6-zelda-ocarina-time-metacritic-score-upset/"),
                 ("VGC: Grand Theft Auto 6 is currently the highest scoring video game of all time, according to Metacritic", "https://www.videogameschronicle.com/news/grand-theft-auto-6-is-currently-the-highest-scoring-video-game-of-all-time-according-to-metacritic/"),
                 ("Dexerto: GTA 6 and Ocarina of Time remake caught in Metacritic review bomb war", "https://dexerto.com/gaming/gta-6-and-ocarina-of-time-remake-caught-in-metacritic-review-bomb-war-3430280")],
    ),
    dict(
        slug="gta-6-marbelle-hotel-silent-hill-easter-egg-safe-code",
        date="2026-12-05",
        title="GTA 6's Silent Hill hotel: how to trigger the Marbelle Hotel scare and open its safe",
        desc="An abandoned hotel in Crosstown hides GTA VI's most Silent Hill-like secret: the lights die, red writing covers the walls and fog swallows Vice City. Where it is, how to trigger it, the safe code and what's inside.",
        fig=art.marbelle_hotel,
        body="""
  <p>Not every GTA VI secret needs a puzzle chain. The <b>Marbelle Hotel</b> just needs you to walk upstairs. It's an abandoned, boarded-up hotel in Vice City, and what happens on its top floor is a short, scripted horror scene that guide writers at VGC, GTABoom and Gfinity all compare to <i>Silent Hill</i>. There are no enemies and no fight, and at the end there's a safe with a reward in it.</p>
  <h2>Where it is</h2>
  <p>The hotel is in southern <b>Crosstown</b>, on NW 8th Street. Look for a three-storey building with boarded-up windows and a For Sale sign. VGC puts it near the Nine1Nine nightclub and about a block east of the Pawn &amp; Gun store, and GTABoom and Gfinity both mention the Pizza Pete next door. The front entrance is barred, so go round to the side door off the alley. It's dark inside, so bring a flashlight.</p>
  <h2>How to trigger it</h2>
  <ol>
    <li>Go in through the side door. Note the keypad safe by the stairs on the ground floor.</li>
    <li>Climb to the top floor and head for the stairwell up to the roof.</li>
    <li>Keep going until a door opens or shuts by itself. The scene starts on its own.</li>
    <li>When it's over, kick the door open and go out onto the roof. A realtor's notepad there has the safe code.</li>
  </ol>
  <p>None of the guides found a time-of-day or story requirement. GTABoom triggered it at about 7:40pm in-game, as Lucia.</p>
  <details class="spoiler"><summary>Spoiler: what happens on the top floor</summary>
  <p>The lights flicker and go out, red writing and a circular symbol appear on the walls and ceiling, and you hear whispers. From the roof, Vice City has disappeared under thick fog, which fades as you move away from the building. GTABoom says that if your partner was with you, they vanish from your side and start texting you, worried.</p>
  </details>
  <h2>The safe code and what's inside</h2>
  <p>The code is <b>955214</b>. It's painted in red on the left stairwell wall during the scene and written on the notepad on the roof. VGC and GTABoom both give 955214. Gfinity prints an extra digit, which looks like a typo. Go back to the ground floor and enter it on the keypad.</p>
  <ul>
    <li><b>A Crowex Ambassador "Breakfast" watch.</b> All three guides list it.</li>
    <li><b>Cash:</b> a few hundred dollars. GTABoom got $386 and Gfinity $234, so the amount may vary.</li>
    <li><b>A Death of Swallow trading card</b> upstairs, which GTABoom says counts towards the Legends of Ratface set. Gfinity also lists it, plus a steel pipe you can pick up as a melee weapon.</li>
  </ul>
  <p>If you only want the reward, you can type the code in as soon as you walk in. Every guide we read says the scare is worth seeing once first.</p>
  <p class="note">This is an optional secret, not part of the story. Rockstar hasn't commented on it, and the exact cash amount and any trophy link aren't confirmed.</p>
  <p>More of Leonida's horror side: the <a href="/news/gta-6-hidden-stat-boost-missions/">Circles of Hell garage in Port Gellhorn</a>, the <a href="/news/gta-6-bigfoot-skunk-ape-kirk-questline/">Skunk Ape questline</a> and <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">the four horses mystery</a>.</p>""",
        sources=[("VGC: GTA 6 Marbelle Hotel location and safe code, how to find the Silent Hill Easter egg", "https://www.videogameschronicle.com/guide/gta-6-marbelle-hotel-location-and-safe-code-how-to-find-the-silent-hill-easter-egg/"),
                 ("GTABoom: How to trigger the GTA 6 Silent Hill Easter egg at the Marbelle Hotel", "https://www.gtaboom.com/how-to-trigger-the-gta-6-silent-hill-easter-egg-at-the-marbelle-hotel-4f21"),
                 ("Gfinity: GTA 6, how to find the Silent Hill Easter egg and Marbelle Hotel safe code", "https://www.gfinityesports.com/article/gta-6-how-to-find-the-silent-hill-easter-egg-marbelle-hotel-safe-code"),
                 ("Dread Central: GTA VI is hiding a horror game", "https://www.dreadcentral.com/gaming/598519/gta-6-horror-easter-eggs-2/")],
    ),
    dict(
        slug="gta-6-tenebrae-lux-secret-ending-11-notes",
        date="2026-12-05",
        title="GTA 6's in-game puzzle game Tenebrae Lux has a secret ending: 11 notes, three phone codes and a 20-minute run",
        desc="Tenebrae Lux, the self-serious indie puzzle game on Jason's JoyStation, hides a second ending. Kotaku has mapped the route: 11 hidden notes, codes built from moon phases and Kabbalah terms, a door at the end of the pier, and a speedrun.",
        fig=art.tenebrae_lux,
        body="""
  <p>You first play <i>Tenebrae Lux</i> in the Chapter 1 mission <a href="/walkthrough/feng-shui/">Feng Shui</a>, on the JoyStation in Jason's living room. It's a black-and-white puzzle game about a lone island and a lighthouse, credited in-game to a solo developer called Johannes Zuch, and it's Rockstar poking fun at self-important indie games. Aftermath compared it to The Witness and The Lighthouse at launch and pointed to a Reddit thread chasing hidden pages. On December 3, Kotaku published the full route to the secret ending those pages lead to.</p>
  <h2>What you need</h2>
  <ul>
    <li><b>11 notes.</b> Some are always in the same place, others only appear in some playthroughs, so you may need to look carefully or restart. Kotaku suggests playing in a dark room, because the notes blend into the dark backgrounds.</li>
    <li><b>Where they are:</b> around the three sliding-block puzzles on the shoreline, in the bunker (one sits in a back room that only opens after you've been to the ruins and come back), in the ruins, in a shack on the path to the lighthouse, on top of the lighthouse and on the bridge.</li>
    <li><b>Three phone codes.</b> The bunker phone wants a six-digit code based on moon phases and calendar dates. Ten notes give you an 11-digit code from their page numbers that leads to the last note. All 11 notes then spell out a second 11-digit code, ordered by bolded Kabbalah terms.</li>
    <li><b>One more task:</b> in the ruins, walk into the brazier that matches the "fire" line in the poem.</li>
  </ul>
  <p>The last code opens the door at the end of the pier. Gamingdeputy's French guide agrees on the 11 notes and the moon-phase and Kabbalah codes.</p>
  <h2>Then you have to be quick</h2>
  <p>Behind the door is a challenge: beat <i>Tenebrae Lux</i> again in about 20 minutes. Neither guide gives the exact time limit. Gamingdeputy says you can retry if time runs out. Kotaku didn't enjoy the grind and calls the minigame "a one-off experience", so this one is for completionists.</p>
  <details class="spoiler"><summary>Minigame spoiler: what's behind the door and how the ending changes</summary>
  <p>Kotaku describes a locked cabin where the game's fictional creator supposedly shut himself away, with one thing to use: a computer running <i>Tenebrae Lux</i>. Beat the timed run and the ending changes. The figure in the chair is no longer a hollow zombie, the narrator talks about finally being free, and the credits switch from white on black to black on white.</p>
  </details>
  <p class="note">This is an optional secret inside a minigame. It doesn't spoil GTA VI's main story. We haven't found Rockstar commenting on it.</p>
  <p>More hidden things: <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">the four horses mystery</a> and <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">the Vice City portal</a>.</p>""",
        sources=[("Kotaku: I suffered through GTA 6's Tenebrae Lux secret ending for you, here's how to unlock it", "https://kotaku.com/i-suffered-through-gta-6s-tenebrae-lux-secret-ending-for-you-heres-how-to-unlock-it-2001003323"),
                 ("Aftermath: GTA VI's fake indie game drove me up the wall", "https://aftermath.site/tenebrae-lux-gta-vi"),
                 ("Gamingdeputy (French): GTA 6 Tenebrae Lux notes and secret ending", "https://www.gamingdeputy.com/france/gta-6-tenebrae-lux-notes-fin-secrete/")],
    ),
    dict(
        slug="gta-6-music-licensing-cost-11-16-million-report",
        date="2026-12-04",
        title="GTA 6's licensed radio songs reportedly cost Rockstar $11 million to $16 million",
        desc="A report from The Ankler says Rockstar paid flat fees per artist, tiered by how big each artist's best-selling record was, for the existing songs on GTA VI's radio. Rockstar hasn't commented. Here's what the report says and what it leaves out.",
        fig=art.music_fees,
        body="""
  <p>How much does it cost to fill a dozen radio stations with real songs? According to an exclusive from Hollywood newsletter The Ankler on December 3, between about $11 million and a little over $16 million for GTA VI. Push Square, NME, Insider Gaming and Digital Music News all picked up the story. Rockstar hasn't commented, so treat the figures as reported, not confirmed.</p>
  <h2>How the fees reportedly worked</h2>
  <ul>
    <li><b>A flat fee per artist, not per song.</b> The Ankler says Rockstar used a rate card instead of negotiating each track separately.</li>
    <li><b>Tiered by the artist's biggest record.</b> The fee depends on the certification of the artist's best-selling record, not on the song that's actually in the game. Digital Music News lists tiers from $6,875 (below Gold) up to $20,000 (10x Platinum).</li>
    <li><b>Paid twice.</b> The same fee reportedly goes to both the artist and the record label, so the top tier works out to $40,000 per artist.</li>
  </ul>
  <h2>What the total doesn't include</h2>
  <p>The estimate only covers existing songs licensed for the radio stations. It leaves out Justice's original score (out on <a href="/news/gta-6-justice-original-score-december-11/">December 11</a>), new songs recorded for the game, and the costs behind <a href="/news/gta-6-the-album-number-one-billboard-200/">GTA VI: The Album</a>. It also doesn't say whether songs used in big story moments were paid for differently. Digital Music News raises that question but notes there's no evidence either way.</p>
  <h2>Why the number is getting attention</h2>
  <p>Next to the $3.79 billion Take-Two says GTA VI made on its first day, the reported fees are small, and several outlets point that out. The other side of the argument is exposure. Digital Music News reports that Spotify streams of Carly Rae Jepsen's "Run Away With Me", one of the songs in the game, rose about 940% after launch.</p>
  <p class="note">We haven't seen the document behind the report, and we won't publish it. The figures here are as reported by the outlets listed below.</p>
  <p>Every station and host: <a href="/radio-stations/">GTA 6 radio stations</a>.</p>""",
        sources=[("The Ankler: The secret document revealing what 'GTA VI' paid for music", "https://theankler.com/exclusive-the-secret-document-revealing-what-gta-vi-paid-for-music/"),
                 ("Push Square: GTA 6's soundtrack cost $16 million to license", "https://www.pushsquare.com/news/2026/12/gta-6s-ridiculous-soundtrack-cost-usd16-million-to-license"),
                 ("Digital Music News: What did Rockstar Games pay to license music in 'GTA VI'?", "https://www.digitalmusicnews.com/2026/12/03/gta-vi-licensed-music-costs/"),
                 ("NME: Here's how much the 'GTA 6' soundtrack cost Rockstar in licensing fees", "https://www.nme.com/news/gaming-news/grand-theft-auto-6-soundtrack-radio-price-cost-license-rockstar-3977654"),
                 ("Insider Gaming: GTA 6 music reportedly cost between $11 and $16 million", "https://insider-gaming.com/gta-6-music-reportedly-cost-between-11-and-16-million/")],
    ),
    dict(
        slug="gta-6-japan-famitsu-200000-launch-week-second-week-number-one",
        date="2026-12-04",
        title="GTA 6 sold 200,000 boxed copies in its first week in Japan and stayed at No. 1 in the second",
        desc="Famitsu's charts put GTA VI at No. 1 in Japan two weeks running: 200,759 physical PS5 copies in launch week and 48,124 in the second. It also helped the PS5 outsell the Switch 2 for a week.",
        fig=art.japan_charts,
        body="""
  <p>Japan is usually Nintendo's chart, and GTA has never been as big there as in the West. Even so, GTA VI has topped Famitsu's weekly physical sales chart for its first two weeks, despite the <a href="/news/gta-6-japan-version-censored-cero-z/">censored CERO Z version</a> sold there.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>Launch week (November 16-22):</b> 200,759 boxed copies on PS5, straight in at No. 1, according to Famitsu's figures as reported by Nintendo Life and Gematsu.</li>
    <li><b>Second week (November 23-29):</b> 48,124 more, still at No. 1, per Famitsu's chart published by Gematsu on December 3.</li>
    <li><b>Total:</b> that's just under 249,000 boxed copies in two weeks.</li>
  </ul>
  <p>These are physical sales only. Famitsu doesn't count downloads, and Xbox sales in Japan are tiny, so the real number of players there is higher.</p>
  <h2>PS5 beat the Switch 2, for a week</h2>
  <p>In launch week, Sony's three PS5 models sold 41,472 consoles between them in Japan, against 36,817 Switch 2 consoles. Almost all of those PS5s (40,362) were the Digital Edition, which makes sense for a game whose boxed copy is <a href="/platforms/">a download code, not a disc</a>.</p>
  <p>More sales numbers: <a href="/news/gta-6-uk-launch-week-retail-142-million/">UK launch week</a> and <a href="/news/gta-6-circana-40-percent-console-play-time/">Circana's play time figures</a>.</p>""",
        sources=[("Nintendo Life: Japanese charts, GTA 6 overtakes Zelda and Switch 2", "https://www.nintendolife.com/news/2026/11/japanese-charts-no-prizes-for-guessing-what-has-overtaken-zelda-and-switch-2-this-week"),
                 ("Gematsu: Famitsu Sales 11/16/26 - 11/22/26", "https://gematsu.com/2026/11/famitsu-sales-11-16-26-11-22-26"),
                 ("Gematsu: Famitsu Sales 11/23/26 - 11/29/26", "https://www.gematsu.com/2026/12/famitsu-sales-11-23-26-11-29-26"),
                 ("GGRecon: GTA 6 helps PS5 outsell Switch 2 in Japan for a week", "https://www.ggrecon.com/articles/gta-6-ps5-outsells-switch-2-japan/")],
    ),
    dict(
        slug="gta-6-game-awards-2026-eight-nominations",
        date="2026-12-04",
        title="GTA 6 has eight nominations at The Game Awards, including Game of the Year and Lucia's actor",
        desc="GTA VI is up for eight awards at The Game Awards 2026, among them Game of the Year and Best Performance for Manni L. Perez as Lucia. The show is on December 10, with a live Music of Grand Theft Auto VI performance, and fan voting closes on December 9.",
        fig=art.tga_noms,
        body="""
  <p class="note"><b>Result, December 11:</b> GTA VI won Game of the Year and seven other awards on December 10, losing only Best Art Direction. <a href="/news/gta-6-wins-game-of-the-year-game-awards-2026/">See the results</a>.</p>
  <p>The Game Awards announced its 2026 nominees on November 17, two days before GTA VI came out, and Rockstar's game has eight of them. The winners are revealed in Los Angeles next Thursday, so here's what GTA VI is up for and how the vote works.</p>
  <h2>GTA VI's eight nominations</h2>
  <ul>
    <li><b>Game of the Year</b>, against 007 First Light, Control Resonant, Phantom Blade Zero, Resident Evil Requiem and The Legend of Zelda: Ocarina of Time</li>
    <li><b>Best Game Direction</b></li>
    <li><b>Best Narrative</b></li>
    <li><b>Best Art Direction</b></li>
    <li><b>Best Score &amp; Music</b></li>
    <li><b>Best Audio Design</b></li>
    <li><b>Best Performance</b> for <b>Manni L. Perez</b> as Lucia</li>
    <li><b>Best Action/Adventure</b></li>
  </ul>
  <p>VGC calls GTA VI the most nominated game of the year. The Best Performance nomination names Manni L. Perez as Lucia. Rockstar hasn't published a cast list of its own. Nobody is nominated for playing Jason.</p>
  <h2>When and how to watch</h2>
  <ul>
    <li><b>Date:</b> Thursday, December 10, at the Peacock Theater in Los Angeles. In Europe and Asia that's the early hours of December 11.</li>
    <li><b>Time:</b> Nintendo Life lists the pre-show at 4:30pm PT (7:30pm ET, 12:30am GMT) and the main show half an hour later.</li>
    <li><b>Where:</b> free streams on YouTube, Twitch, TikTok and Steam among others, and this year on Disney+ and Prime Video too.</li>
  </ul>
  <h2>A live "Music of Grand Theft Auto VI" performance</h2>
  <p><b>New on December 4:</b> host Geoff Keighley announced on X a one-night-only performance called "The Music of Grand Theft Auto VI" for the show. He didn't say who is performing. Several sites expect Justice, who wrote the game's <a href="/news/gta-6-justice-original-score-december-11/">original score</a>, but that's their guess, not an announcement.</p>
  <h2>How the winners are picked</h2>
  <p>A jury of media outlets decides 90% of the result, and the public vote counts for 10%. Fan voting is open at thegameawards.com until 6pm PT on December 9.</p>
  <h2>Players' Voice: GTA VI is in the final five</h2>
  <p><b>New on December 8:</b> the Players' Voice award is decided by fans alone, and after three rounds of voting the original 30 games are down to five: <b>GTA VI</b>, Pragmata, Resident Evil Requiem, The Legend of Zelda: Ocarina of Time and Wuthering Waves. Rockstar asked fans on X to vote. In this final round you get <b>one vote</b>, and it closes at <b>6pm PT (9pm ET) on Wednesday, December 9</b>, which is 2am GMT on December 10. The winner is announced at the show.</p>
  <p class="note"><b>Update, December 9:</b> GTA VI also leads the 2027 BAFTA Games Awards longlist with 12 entries, including Best Game and a Leading Role entry for Jason's actor, Dylan Rourke. <a href="/news/gta-6-bafta-games-awards-2027-longlist-12/">GTA VI's BAFTA entries</a>.</p>
  <h2>Will Rockstar announce anything?</h2>
  <p>Nothing is confirmed. Rockstar hasn't said it will be at the show, and it hasn't announced an online mode, a PC version or any expansion. Treat any "reveal at The Game Awards" posts as guesses until the night. What Rockstar has said about the future is in <a href="/news/gta-6-sideways-expansion-schreier-no-eight-year-wait/">Schreier's "sideways expansion" report</a>.</p>
  <p>Critics' scores are on the <a href="/reviews/">reviews page</a>, and the cast so far is on the <a href="/characters/">characters page</a>.</p>""",
        sources=[("VGC: GTA 6 is the most nominated game at The Game Awards 2026", "https://www.videogameschronicle.com/news/gta-6-is-the-most-nominated-game-at-the-game-awards-2026/"),
                 ("Epic Games Store: The Game Awards 2026 nominees", "https://store.epicgames.com/news/the-game-awards-2026-nominees"),
                 ("Nintendo Life: The Game Awards 2026 time, date and how to watch", "https://nintendolife.com/guides/the-game-awards-2026-time-date-and-how-to-watch"),
                 ("The Game Awards: TGA returns December 10, 2026", "https://thegameawards.com/news/tga-returns-december-10-2026"),
                 ("Insider Gaming: The Music of GTA 6 gets a live show at The Game Awards", "https://insider-gaming.com/music-of-gta-6-live-game-awards/"),
                 ("Final Weapon: The Game Awards 2026 to feature 'The Music of Grand Theft Auto VI' performance", "https://finalweapon.net/2026/12/04/the-game-awards-2026-grand-theft-auto-vi-performance/"),
                 ("VGTimes: GTA 6 music gets a live performance at The Game Awards 2026", "https://vgtimes.com/gaming-news/176787-gta-6-music-gets-a-live-performance-at-the-game-awards-2026.html"),
                 ("Beebom: The Game Awards 2026 Players' Voice finalists are in", "https://beebom.com/the-game-awards-2026-players-voice-finalists/"),
                 ("VGTimes: GTA 6, Pragmata and Resident Evil Requiem make the Players' Voice final five", "https://vgtimes.com/news/177084-gta-6-pragmata-and-resident-evil-requiem-make-the-game-awards-2026-players-voice-final-five.html"),
                 ("Rockstar Games on X: GTA VI advances to the final round of Players' Voice", "https://x.com/RockstarGames/status/2130034971037364673")],
    ),
    dict(
        slug="gta-6-rob-nelson-three-protagonists-love-story-money",
        date="2026-12-04",
        title="GTA 6 almost had three protagonists, and Rockstar wanted 'to make money matter again', says Rob Nelson",
        desc="In a new interview, Rockstar North co-studio head Rob Nelson explains how GTA VI went from three leads to the couple Jason and Lucia, why the game plays its love story straight, and how Rockstar made money worth something again.",
        fig=art.two_not_three,
        body="""
  <p>Rockstar rarely explains its design decisions, but co-studio head Rob Nelson has now done so in an interview with Slant Magazine. GamesRadar+ and Kotaku picked out the highlights on December 3. No story spoilers outside the box at the end.</p>
  <h2>From three leads to a couple</h2>
  <ul>
    <li><b>Three was the first plan.</b> Early on, the team worked on three playable characters with linked but separate lives, as in GTA V.</li>
    <li><b>Then one.</b> Rockstar also thought about going back to a single lead, as in Red Dead Redemption 2.</li>
    <li><b>Then two.</b> Nelson says three felt like too much and one like too little. The answer was to make the leads a couple. In his words, that was "the a-ha moment". The next question was whether a love story could work in a GTA game at all.</li>
  </ul>
  <h2>A love story, played straight</h2>
  <p>Kotaku reports that Nelson sees GTA VI's sincerity as a reaction to the times. His argument: real life has become so absurd that satire can't outdo it, so the game puts ordinary people in the middle of that world instead. He also said the team kept away from specific current events so the humour wouldn't date, and that GTA V's nihilistic tone didn't fit the present. Kotaku's headline quotes him calling a couple in love "the most subversive thing we could do".</p>
  <h2>Making money matter</h2>
  <p>According to GamesRadar+, Nelson said the team set out to make money matter again, because in earlier GTA games players became so rich and powerful that cash stopped meaning anything. That's why payouts are meant to feel earned and why spending and progress have more friction than in GTA V. He also said Red Dead Redemption 2's expanded wanted system was one of the first features brought over to the modern setting, and that the team built the characters around those features.</p>
  <details class="spoiler"><summary>Story spoiler: what Jason and Lucia are saving for</summary>
  <p>GamesRadar+ reports that Nelson ties the money system to the love story: starting a family is one of the couple's ongoing goals, which gives them a reason to want money right now.</p>
  </details>
  <p>More on the leads: <a href="/characters/">characters guide</a>. Practical money advice: <a href="/make-money/">how to make money</a>. Earlier Rockstar explanations: <a href="/news/gta-6-rockstar-explains-no-mission-replay-criminal-profile/">no mission replay and the Criminal Profile</a>.</p>""",
        sources=[("GamesRadar+: GTA 6 almost had three protagonists, says Rockstar's Rob Nelson", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-almost-had-three-protagonists-says-rockstars-rob-nelson-but-jason-and-lucia-was-the-a-ha-moment/"),
                 ("GamesRadar+: With GTA 6, Rockstar wanted 'to make money matter again'", "https://www.gamesradar.com/games/grand-theft-auto/with-gta-6-rockstar-wanted-to-make-money-matter-again-and-red-dead-redemption-2-helped-the-devs-figure-out-how/"),
                 ("Kotaku: GTA 6 Lead Says The Game's Love Story Is 'The Most Subversive Thing We Could Do'", "https://kotaku.com/gta-6-lead-says-the-games-love-story-is-the-most-subversive-thing-we-could-do-2001003372")],
    ),
    dict(
        slug="gta-6-sensor-tower-55-million-rival-games-players-drop",
        date="2026-12-03",
        title="GTA 6 is near $5 billion and halved Call of Duty's PlayStation players, Sensor Tower estimates",
        desc="Sensor Tower estimates GTA VI had sold about 55 million copies for $4.81 billion by November 30, and that daily players of rival console games fell sharply in its first 11 days. Circana adds that it's the biggest US physical launch since Zelda: Tears of the Kingdom.",
        fig=art.rivals_drop,
        body="""
  <p>The only official sales figure for GTA VI is still Take-Two's <a href="/news/gta-6-official-sales-3-79-billion-day-one/">$3.79 billion on day one</a>. This week two research firms added new numbers: one estimate of total sales, and data on how much other games lost while everyone was in Leonida.</p>
  <h2>Sensor Tower's new sales estimate</h2>
  <ul>
    <li><b>About 55 million copies.</b> That's Sensor Tower's estimate through November 30, as reported by Forbes on December 2.</li>
    <li><b>About $4.81 billion,</b> including pre-orders.</li>
    <li><b>27.9 million players a day on PlayStation</b> on average from November 19 to 29, and 7.9 million on Xbox.</li>
  </ul>
  <p>These are estimates from store and market data, not figures from Take-Two. The same firm's <a href="/news/gta-6-sales-19-million-estimate/">launch-morning estimate</a> turned out to be well below the official day-one number, so treat them as a rough guide.</p>
  <h2>What happened to everything else</h2>
  <p>Sensor Tower compared daily players in GTA VI's first 11 days with the 11 days before it. Push Square and Forbes report these drops:</p>
  <div class="scroll"><table>
    <tr><th>Game</th><th>PlayStation</th><th>Xbox</th></tr>
    <tr><td><b>Cyberpunk 2077</b></td><td>−63%</td><td>−50%</td></tr>
    <tr><td><b>Battlefield 6</b></td><td>−57%</td><td>not reported</td></tr>
    <tr><td><b>Ghost of Yōtei</b></td><td>−57%</td><td>PS5 only</td></tr>
    <tr><td><b>Call of Duty</b></td><td>−56%</td><td>−48%</td></tr>
    <tr><td><b>Roblox</b></td><td>−26%</td><td>−12%</td></tr>
    <tr><td><b>All other games</b></td><td>−38%</td><td>−25%</td></tr>
  </table></div>
  <p>Shooters were hit hardest as a genre, down 43%. Not everything Rockstar made suffered: Push Square reports that interest in GTA V and Red Dead Redemption 2 went up on Steam, where GTA VI isn't available, and play of the mobile GTA: Vice City nearly doubled.</p>
  <h2>The biggest US physical launch in three years</h2>
  <p>GTA VI's boxed copy has no disc, only a download code and a poster. It still sold. Circana's Mat Piscatella says it's already the best-selling physical game of 2026 in the US, and the biggest US physical launch in units and dollars since The Legend of Zelda: Tears of the Kingdom in 2023, GamesRadar reports. No unit numbers were given. GamesRadar also cites The Game Business on Europe: over a million physical copies in France in three days, and the biggest physical launch in the history of Spain's charts.</p>
  <p class="note"><b>Update, December 4:</b> Rhys Elliott of Alinea Analytics now estimates GTA VI has passed $5 billion in revenue, with about 76% of it from PS5 and Xbox's share shrinking since launch, GamesRadar+ reports. That's another outside estimate, not a Take-Two figure.</p>
  <p>More numbers: <a href="/news/gta-6-circana-40-percent-console-play-time/">40% of all console play time</a>, <a href="/news/gta-6-biggest-playstation-launch-39-million-players/">39 million PS5 players</a> and <a href="/news/gta-6-uk-launch-week-retail-142-million/">UK launch-week retail</a>.</p>""",
        sources=[("Forbes: 'GTA VI' Approaches $5 Billion In Revenue, New Estimate Says", "https://www.forbes.com/sites/conormurray/2026/12/02/gta-vi-approaches-staggering-5-billion-in-estimated-revenue-has-cratered-rest-of-gaming-ecosystem/"),
                 ("Push Square: GTA 6 Had a Profound Impact on Other AAA PS5 Games", "https://www.pushsquare.com/news/2026/12/gta-6-had-a-profound-impact-on-other-aaa-ps5-games"),
                 ("GamesRadar+: GTA 6 didn't need a disc to be the best-selling physical game of the year", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-didnt-need-a-disc-to-be-the-best-selling-physical-game-of-the-year-and-the-biggest-us-release-since-zelda-tears-of-the-kingdom/"),
                 ("GamesRadar+: GTA 6 surpasses $5 billion in revenue, analyst says", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-surpasses-usd5-billion-in-revenue-analyst-says-with-nearly-80-percent-of-rockstars-earnings-coming-from-ps5-alone-as-xbox-sales-steadily-decrease/")],
    ),
    dict(
        slug="gta-6-scarface-little-friend-leak-jason-lucia-grayson-bat-cave",
        date="2026-12-03",
        title="GTA 6's Scarface apartment, the 2022 leak versions of Jason and Lucia, and a real town saved in Grayson",
        desc="A Scarface-style apartment in Ocean Beach hides the Little Friend W-10 SMG between noon and 2pm, the 2022 leak models of Jason and Lucia turn up to steal your car, and the Lummox County town of Grayson looks like Bat Cave, North Carolina before Hurricane Helene.",
        fig=art.three_eggs,
        body="""
  <p>Two weeks in, players are still finding Rockstar's in-jokes. Here are three of the best from the last few days, none of them story spoilers.</p>
  <h2>1. The Scarface apartment and the Little Friend</h2>
  <p>Vice City has always borrowed from Scarface, and GTA VI keeps the habit. Vice and Beebom both walk through it:</p>
  <ul>
    <li><b>Where:</b> an apartment block in East Ocean Beach, near the dance clubs and across from Sandy Muscles Gym. Take the stairs under the red awning.</li>
    <li><b>When:</b> between 12pm and 2pm in-game, as Jason or Lucia.</li>
    <li><b>What to do:</b> try the first apartment door at the top of the stairs. It's locked. Head back down to the street and a short scene plays out: a man in a yellow shirt is shot and a red car speeds off. Go back up and the door is now open.</li>
    <li><b>The reward:</b> the <b>Little Friend W-10</b> SMG, lying just inside the door. Vice calls it a Legendary weapon.</li>
  </ul>
  <p>Fair warning: the bathroom recreates the film's chainsaw scene, and it's grisly. Beebom adds that going back down the same stairs you came up can stop the scene from starting, so leave by the far staircase and the alley.</p>
  <h2>2. Jason and Lucia, the 2022 editions</h2>
  <p>In September 2022, early footage of GTA VI leaked, and Rockstar later confirmed it was real. The characters in that footage look quite different from the final Jason and Lucia, and Rockstar has turned that into a joke. TheGamer and BroBible report that the old 2022 models appear in the game as a scripted roadside encounter: a pair who look like the leaked Jason and Lucia cut you off and try to steal your car. Clips started going round on November 25. It doesn't seem to happen at a fixed place or time, so you may simply run into it.</p>
  <p>Rockstar hasn't commented. Leonida Logbook doesn't use leaked material, but this one is in the released game.</p>
  <h2>3. Grayson, and a real town Hurricane Helene hit</h2>
  <p>Grayson is a small town in Lummox County near Mount Kalaga. Kotaku and WYFF report that its church and general store closely match buildings in Bat Cave, North Carolina, a tiny mountain community badly damaged by Hurricane Helene in 2024. Those two buildings are among the few landmarks there that survived. The name looks like a Batman joke too: Dick Grayson was the first Robin. Rockstar hasn't confirmed the link, but the comparison was striking enough for the local TV station to put the two side by side.</p>
  <p>More finds: <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">launch-week easter eggs</a>, <a href="/news/gta-6-ninja-turtles-storm-drain-easter-egg/">the turtle storm drain</a> and <a href="/news/gta-6-leonidan-supremacy-mystery-evergreen-cabin/">the four horses mystery</a>. Other unique weapons are on the <a href="/weapons/">weapons page</a>.</p>""",
        sources=[("Vice: How to Get the Little Friend SMG in GTA 6", "https://www.vice.com/en/article/gta-6-scarface-easter-egg-little-friend-smg/"),
                 ("Beebom: GTA 6 Scarface Easter Egg Location (and How to Get Little Friend SMG)", "https://beebom.com/gta-6-scarface-easter-egg-little-friend-smg-location/"),
                 ("TheGamer: GTA 6 Includes Jason And Lucia's Leaked 2022 Models As NPCs", "https://www.thegamer.com/gta-6-leaked-2022-jason-lucia-character-models/"),
                 ("BroBible: Older Versions Of Jason And Lucia From The 2022 'GTA VI' Leaks Are Roaming The Game", "https://brobible.com/culture/article/leaked-versions-of-jason-lucia-in-grand-theft-auto-6/"),
                 ("Kotaku: GTA 6 Is An Unexpected Time Capsule For A Real-Life Town That Was Partially Destroyed", "https://kotaku.com/gta-6-acts-as-time-capsule-for-town-partially-destroyed-by-hurricane-helene-2001002634"),
                 ("WYFF: Bat Cave, North Carolina, featured in GTA VI", "https://www.wyff4.com/article/bat-cave-north-carolina-gta-vi-6/74570672")],
    ),
    dict(
        slug="gta-6-pc-commercial-release-take-two-github-takedowns",
        date="2026-12-03",
        title="Take-Two's takedowns of unofficial GTA 6 PC ports mention a 'commercial release', but there's still no PC date",
        desc="Take-Two filed 11 DMCA notices on GitHub on December 1, covering more than 7,855 repositories that tried to build an unofficial PC version of GTA VI. The notices refer to Take-Two's own commercial release. No official PC version or date has been announced.",
        fig=art.pc_takedown,
        body="""
  <p>GTA VI is still a PS5 and Xbox Series X|S game, and Rockstar hasn't announced a PC version. But a batch of legal notices from Take-Two is the closest thing to an official hint so far.</p>
  <h2>What happened</h2>
  <ul>
    <li><b>11 DMCA notices, filed December 1.</b> They're logged in GitHub's public repository of takedown requests. GamesRadar and Joking Joystick both report that ten target projects trying to port GTA VI to PC, and one targets a fan remake of one of the games you can play on Jason's in-game JoySystem console.</li>
    <li><b>More than 7,855 repositories.</b> That count includes the original projects and all their forks.</li>
    <li><b>What Take-Two says they were doing.</b> According to the notices, people had been sharing console builds of the game since about November 20 and using GitHub to turn them into an unofficial PC version.</li>
  </ul>
  <h2>The phrase everyone noticed</h2>
  <p>Take-Two's notices say these projects were making a working PC build "prior to Take-Two's commercial release". GamesRadar calls it the first official acknowledgement that a GTA VI PC release is planned.</p>
  <h2>What it doesn't tell you</h2>
  <ul>
    <li><b>No date or window.</b> The notices don't say when a PC version will come out, and neither Rockstar nor Take-Two has announced one.</li>
    <li><b>It isn't an announcement.</b> It's wording in a legal document, not a Rockstar reveal. A PC version is very likely, as it was for GTA V and Red Dead Redemption 2, but reports that name a month are still guesses.</li>
    <li><b>Some projects are still up.</b> GamesRadar notes that many unofficial port projects remain online. Leonida Logbook doesn't link to or use leaked builds, and downloading them carries obvious malware and account risks.</li>
  </ul>
  <p>For how long past Rockstar games took to reach PC, and whether to wait, see our <a href="/pc-release/">PC release page</a>.</p>""",
        sources=[("GamesRadar+: GTA 6 PC \"commercial release\" mentioned by Take-Two as it justifies taking down over 7,000 unofficial projects", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-pc-commercial-release-mentioned-by-take-two-as-it-justifies-taking-down-over-7-000-unofficial-projects-trying-to-beat-rockstar-to-the-punch/"),
                 ("Joking Joystick: Take-Two's GTA 6 GitHub takedowns reference a future commercial release for PC", "https://jokingjoystick.com/news/gta-vi/take-two-s-gta-6-github-takedowns-reference-a-future-commercial-release-for-pc/")],
    ),
    dict(
        slug="gta-6-no-graphics-downgrade-digital-foundry-weather",
        date="2026-12-03",
        title="Digital Foundry tested the GTA 6 'downgrade' claims: the patch didn't change the graphics, the weather did",
        desc="After GTA VI's first patch, a viral Reddit thread claimed the game looked worse. Digital Foundry compared launch and patched versions and found shadows, lighting, textures, crowds and frame rate unchanged. The likely culprit is the weather fix.",
        fig=art.downgrade_test,
        body="""
  <p>A few days after launch, a popular Reddit thread claimed Rockstar had quietly made GTA VI look worse with its first patch: blurrier textures, more pop-in, worse lighting and shadows, softer hair, and fewer cars and people. Digital Foundry took the claim seriously enough to test it in its December 1 DF Direct, and the answer is no.</p>
  <h2>What Digital Foundry found</h2>
  <ul>
    <li><b>No difference from the patch.</b> Comparing launch captures with the patched game, Digital Foundry found no change in shadows, ray-traced global illumination, image quality, textures or crowd density, Push Square reports.</li>
    <li><b>Performance is the same too.</b> Frame rates matched between versions. The game still runs at 30 fps on every console (see our <a href="/frame-rate/">frame rate page</a>).</li>
    <li><b>Missions settle it.</b> Some missions lock the weather and time of day. In those, launch and patched footage looked the same, which rules out chance.</li>
  </ul>
  <h2>So why did people see a difference?</h2>
  <p>The weather. At launch the weather often got stuck, so many players spent their first days in long stretches of clear sunshine. The <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">first patch</a> lists a fix for exactly that. With the weather changing normally again, cloudy skies soften shadows, flatten colours and change the lighting, and that looks like a downgrade in side-by-side screenshots. Push Square adds that reloading a save can also change the weather, so quick before-and-after comparisons are unreliable.</p>
  <p>Digital Foundry's verdict, in its words: "the core visuals of GTA 6 remain unchanged". This isn't a Rockstar statement, but it's the most thorough test anyone has published. If you want the sunny look back, wait it out: Leonida's weather changes on its own.</p>""",
        sources=[("Push Square: GTA 6 Graphics 'Downgrade' Put to the Test After Patch", "https://www.pushsquare.com/news/2026/12/gta-6-graphics-downgrade-put-to-the-test-after-patch"),
                 ("Digital Foundry: Did Rockstar Downgrade GTA 6's Visuals? We Put the Game to the Test", "https://www.digitalfoundry.net/news/2026/12/did-rockstar-downgrade-gta-6s-visuals-we-put-the-game-to-the-test"),
                 ("GTA6Track: GTA 6 Downgrade Debunked: Digital Foundry Blames Weather", "https://www.gta6track.com/news/gta-6-no-graphics-downgrade-digital-foundry-weather")],
    ),
    dict(
        slug="gta-6-leonidan-supremacy-mystery-evergreen-cabin",
        date="2026-12-02",
        title="GTA 6's four horses mystery: how the Monument of Leonidan Supremacy leads to a hidden ritual room",
        desc="A horse monument in Manifest Canyon, three matching symbols elsewhere in Leonida and two emails add up to a four-digit code. It opens a locked room at Evergreen Cabin with a unique knife and jewellery inside. How it works, with the answer hidden.",
        fig=art.horse_mystery,
        body="""
  <p>GTA VI's <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">Vice City portal</a> now has company. Players have cracked a second multi-step mystery, and this one ends with a reward you can keep. RockstarINTEL reports it started with a Reddit post by u/akspree, and community creator xGarbett spent a day tracking down the clues. VGC has since published a full walkthrough.</p>
  <h2>The monument</h2>
  <p>In Manifest Canyon stands the <b>Monument of Leonidan Supremacy</b>: four horse statues around a pillar topped with a globe, each horse marked with a different symbol. Its plaque dates it to 1982 and, in typical Rockstar style, says the horses stand for parts of Leonidan culture: wildlife, corruption, humanity and yeyo. Fans have nicknamed the puzzle the four horses or four horsemen mystery.</p>
  <h2>How the puzzle works</h2>
  <ol>
    <li><b>Finish Chapter 2.</b> Both outlets say the final room won't open before that.</li>
    <li><b>Photograph two emails</b> with your phone's camera. Reading them on screen isn't enough, VGC stresses. One is from Zanda Burg, on a computer in an underwater BURG research facility west of Mile Zero Air Station (look for a yellow buoy; you'll need scuba gear). The other is from Marcus Fielding, on the back-office computer at Poppers Convenience in Watson Bay, through the Employees Only door. Fielding's email has a table that turns the symbols into numbers.</li>
    <li><b>Find the four symbols.</b> Besides the monument, matching symbols sit at the Blanco Memorial, the Big Entrance on Dalton Island and the bell at the Tallaloko Amphitheater. Each one gives you a digit.</li>
    <li><b>Go to Evergreen Cabin</b> on the west side of Lake Tallaloko in East Lummox County, inside the gated Tallaloko Lakeside Resort. Go at night: guards call the police if they see you. Go in through the unlocked door, take the wooden stairs up and enter the code on the keypad.</li>
  </ol>
  <details class="spoiler"><summary>Show the code (solves the puzzle for you)</summary>
  <p>The code is <b>7304</b>: Blanco Memorial 7, Big Entrance 3, Tallaloko Amphitheater bell 0, the monument 4. VGC says you don't need to visit the symbols if you already know it, though you still need the emails photographed and Chapter 2 done.</p>
  </details>
  <h2>What's in the room</h2>
  <p>A summoning circle, candles and a projector playing strange images. You can take the <b>Tallaloko Knife</b>, a unique melee weapon, and a lockbox of jewellery. VGC puts the jewellery at over $60,000 in one place and over $62,000 in another, so expect roughly that, then sell it at a <a href="/fences/">fence</a>.</p>
  <h2>Is that the end of it?</h2>
  <p>Probably not. RockstarINTEL says nobody has explained what the symbols, the projector images or the ritual room actually mean, and players are comparing it to GTA V's Mount Chiliad mystery, which kept people digging for years. Rockstar hasn't commented. If you'd rather work it out yourself, Rockstar's own <a href="/news/gta-6-rockstar-developer-notes-play-without-guides/">developer notes</a> asked players to do just that. For more side content, see our <a href="/activities/">activities guide</a>.</p>""",
        sources=[("RockstarINTEL: GTA VI Players Discover a Hidden Mystery Across Leonida, How To Access New Locations", "https://rockstarintel.com/gta-vi-players-discover-a-hidden-mystery-across-leonida-how-to-access-hidden-locations/"),
                 ("VGC: How to open the Evergreen Cabin and get the Tallaloko Knife in GTA 6", "https://www.videogameschronicle.com/guide/how-to-open-the-evergreen-cabin-and-get-the-tallaloko-knife-in-gta-6/"),
                 ("xGarbett on X: The Leonidan Supremacy Mystery / Four Horses Mystery", "https://x.com/xGarbett/status/2125770721347482054")],
    ),
    dict(
        slug="gta-6-thanksgiving-radio-ad-holiday-content",
        date="2026-12-02",
        title="A Thanksgiving radio ad turned up in GTA 6 a week after launch, and players think Christmas is next",
        desc="Players started hearing a Thanksgiving ad for Uncle Jack's Liquor on WKTT around the holiday. It wasn't there at launch and no patch notes mention it. Whether GTA VI has date-based holiday content is still unconfirmed.",
        fig=art.holiday_ad,
        body="""
  <p>Leonida had nothing to say about Thanksgiving when GTA VI came out on November 19. No shop signs, no TV, no radio. Then, around the holiday itself, players started hearing something new on <b>WKTT</b>: a Thanksgiving ad for <b>Uncle Jack's Liquor</b>, a liquor chain in the game, with a family thanking the store for covering their holiday shopping.</p>
  <h2>What's confirmed</h2>
  <ul>
    <li><b>The ad exists.</b> Game Informer spotted it and shared a clip, and RockstarINTEL followed up.</li>
    <li><b>It wasn't heard at launch.</b> Game Informer's Imran Khan says none of its writers heard it before Thanksgiving, and other players online report the same, give or take a day or two. RockstarINTEL says it wasn't documented during launch week.</li>
    <li><b>No patch notes mention it.</b> Neither <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">01.002.002</a> nor <a href="/news/gta-6-update-01-003-000-patch-notes/">01.003.000</a> lists anything like it.</li>
  </ul>
  <h2>What isn't</h2>
  <p>How it got there. Game Informer suggests two options: the game checks the real-world date and switches on seasonal content, or Rockstar can turn on content in the background without a patch. Rockstar hasn't said which, and RockstarINTEL points out there's no PC version yet to dig through, so it's hard to know in advance what else is waiting.</p>
  <h2>Will there be Christmas content?</h2>
  <p>It's a fair guess, not a promise. GTA Online has had snow and festive events for years, so players hope for something similar in Leonida: snow, lights, more seasonal ads or NPCs talking about the holidays. RockstarINTEL also notes that the Christmas lights already on some houses aren't new, so don't take those as a sign. We'll report it if anything shows up in December.</p>
  <p>For the stations themselves, see our <a href="/radio-stations/">radio stations guide</a>.</p>""",
        sources=[("Game Informer: Satirical Holiday Ads Suddenly Appearing in Grand Theft Auto VI", "https://gameinformer.com/2026/12/01/satirical-holiday-ads-suddenly-appearing-in-grand-theft-auto-vi"),
                 ("RockstarINTEL: New GTA VI Radio Discovery Could Hint At Christmas Content Coming", "https://rockstarintel.com/new-gta-vi-radio-discovery-could-hint-at-christmas-content-coming/")],
    ),
    dict(
        slug="gta-6-the-album-number-one-billboard-200",
        date="2026-12-02",
        title="GTA 6: The Album is the first game soundtrack to hit No. 1 on the Billboard 200",
        desc="Grand Theft Auto VI: The Album debuted at No. 1 in the US with 165,000 units, more than half of them sales. In the UK, the game has pushed eight songs into the singles chart, including Carly Rae Jepsen's 2015 single Run Away With Me.",
        fig=art.album_no1,
        body="""
  <p>GTA VI's soundtrack album has done something no game soundtrack had done before. <b>Grand Theft Auto VI: The Album</b> debuted at <b>No. 1 on the Billboard 200</b>, the main US albums chart. Billboard published the chart, dated December 5, on November 29, and Complex and REVOLT reported the numbers.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>165,000 US units</b> in the week ending November 26, according to Luminate's data. That's album sales and streams added together.</li>
    <li><b>85,000 sales.</b> That's real purchases, and it was the top-selling album of the week. 57,000 of them were vinyl, across 11 variants.</li>
    <li><b>78,000 units from streaming,</b> about 80.8 million on-demand streams in the US.</li>
    <li><b>The runner-up</b> was Olivia Rodrigo's album, with about 64,000 units.</li>
  </ul>
  <h2>Why it's a record</h2>
  <p>Before this, no game soundtrack had even reached the top 20. The best was <i>BTS World</i> at No. 26, then <i>Clair Obscur: Expedition 33</i> at No. 29 and <i>Halo 4</i> at No. 50. Billboard also says it's the best week by units, sales and streams for any game soundtrack, and the best vinyl week for a soundtrack with many different artists since Luminate's tracking began in 1991.</p>
  <p>The album came out on November 20 through Atlantic Records with 34 songs. Complex reports a deluxe edition with 23 more songs followed on November 23.</p>
  <h2>In the UK: eight songs in the singles chart</h2>
  <p>The UK chart published on November 28 had eight songs from the game in the top 100, That Eric Alper reports. <b>"Flower in a Hurricane"</b> (Justice with Tame Impala and SZA) climbed to No. 3, and Dua Lipa's <b>"Go Easy"</b> was the week's highest new entry at No. 21. The Album was No. 1 on the UK compilations and soundtrack albums charts.</p>
  <p>The surprise is <b>Carly Rae Jepsen's "Run Away With Me"</b>. It's a 2015 single that peaked at No. 58 in the UK at the time. It reached No. 28 this time, its highest ever UK position. Jepsen said on X on November 30 that she was buying a PlayStation, because she'd heard there were "some good tunes" in the game (Push Square).</p>
  <details class="spoiler"><summary>Where "Run Away With Me" plays (Chapter 1 spoiler)</summary>
  <p>It isn't only on the radio. It's the song in a scripted sequence in Chapter 1: Jason and Lucia leave a boat party and drive through Vice City in time with the music.</p>
  </details>
  <p><b>Update, December 10:</b> The Album held No. 1 for a second week, and "Run Away With Me" debuted at No. 89 on the US Hot 100, its first time on that chart. <a href="/news/gta-6-carly-rae-jepsen-run-away-with-me-hot-100/">Read more</a>.</p>
  <h2>Not counted here</h2>
  <p>The Spotify "first day record" of 29.85 million streams is still a third-party figure that Spotify and Atlantic haven't confirmed. Justice's separate <a href="/news/gta-6-justice-original-score-december-11/">Original Score comes out on December 11</a>, so it isn't part of these charts. For the in-game stations, see our <a href="/radio-stations/">radio stations guide</a>.</p>""",
        sources=[("Complex: 'Grand Theft Auto VI' Makes History as First Video Game Soundtrack to Top Billboard 200", "https://www.complex.com/music/a/markelibert/gta-6-album-billboard-200-number-one-debut"),
                 ("REVOLT: 'Grand Theft Auto VI: The Album' makes history as the first video game soundtrack to reach No. 1 on the Billboard 200", "https://www.revolt.tv/article/grand-theft-auto-vi-album-no-1-billboard-200"),
                 ("That Eric Alper: GTA 6 sends Carly Rae Jepsen into the UK top 30 as its soundtrack takes over the charts", "https://www.thatericalper.com/2026/11/28/gta-6-sends-carly-rae-jepsen-into-the-uk-top-30-as-its-soundtrack-takes-over-the-charts/"),
                 ("Push Square: Carly Rae Jepsen buys a PS5 after GTA 6 needle drop puts the popstar back in the charts", "https://www.pushsquare.com/news/2026/12/carly-rae-jepsen-buys-a-ps5-after-gta-6-needle-drop-puts-the-popstar-back-in-the-charts")],
    ),
    dict(
        slug="gta-6-circana-40-percent-console-play-time",
        date="2026-12-01",
        title="GTA 6 took over 40% of all console play time in its launch week, Circana says",
        desc="Circana's data for the week ending November 21 shows GTA VI took more than 40% of all play time on PS5 in the US and Xbox Series worldwide. No other game passed 7%, and big launches usually top out around 20%.",
        fig=art.playtime_share,
        body="""
  <p>We already knew GTA VI <a href="/news/gta-6-official-sales-3-79-billion-day-one/">sold $3.79 billion on day one</a>. Now there's data on how much people are actually playing it, and it's lopsided. Mat Piscatella, the games analyst at market research firm Circana, posted the numbers on Bluesky on November 30, and Kotaku reported them.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>Over 40% of all play time.</b> In the week ending November 21, GTA VI took more than 40% of all the hours played on PS5 in the US and on Xbox Series consoles worldwide.</li>
    <li><b>No other game passed 7%</b> across the two platforms that week.</li>
    <li><b>More than half of all players.</b> 58% of PS5 users and 53% of Xbox Series users who played anything that week played GTA VI.</li>
    <li><b>Number one on both consoles,</b> ahead of Fortnite, Call of Duty, Roblox and NBA 2K27.</li>
  </ul>
  <h2>Why it's unusual</h2>
  <p>Piscatella's comparison: NBA 2K27 reached about 20% of play time in its own release week, and he says the very biggest launches usually top out around there. GTA VI roughly doubled that. It also did it in a chart that is normally owned by multiplayer games that people play every week for years. As Kotaku points out, every other game in the top 10 on both consoles is a multiplayer game.</p>
  <h2>What the data doesn't cover</h2>
  <ul>
    <li><b>Only three days.</b> The game came out on November 19, so the week ending November 21 is its first three days on sale.</li>
    <li><b>Different regions.</b> The PS5 figure is for the US only. The Xbox figure is worldwide.</li>
    <li><b>Play time, not sales.</b> Circana hasn't published a new sales figure, and Take-Two hasn't updated its official one. The 53 million week-one figure you may have seen is still an analyst estimate.</li>
  </ul>
  <p>More launch numbers: <a href="/news/gta-6-biggest-playstation-launch-39-million-players/">Sony's 39 million PS5 players</a> and <a href="/news/gta-6-uk-launch-week-retail-142-million/">UK launch-week retail</a>.</p>""",
        sources=[("Kotaku: GTA 6 Is Dominating Console Game Time In A Way Nothing Else Ever Has", "https://kotaku.com/gta6-grand-theft-auto-vi-ps5-xbox-charts-console-games-rockstar-2001001915")],
    ),
    dict(
        slug="gta-6-sideways-expansion-schreier-no-eight-year-wait",
        date="2026-12-01",
        title="Rockstar told Bloomberg's Jason Schreier it won't take another eight years, and GTA 6 will grow 'sideways'",
        desc="Jason Schreier says Rockstar plans what it calls sideways expansion for GTA VI: more content, faster, built on the same engine and tools. Nothing is announced yet, and an online mode is still only expected next year.",
        fig=art.sideways,
        body="""
  <p>GTA VI was about eight years in production. Will the next thing from Rockstar take that long too? According to Bloomberg reporter Jason Schreier, Rockstar's answer was "absolutely not". He said so on the Pablo Torre Finds Out podcast, released November 28, and Kotaku, TweakTown and Make Tech Easier have reported his comments.</p>
  <h2>What Schreier said</h2>
  <ul>
    <li><b>No more eight-year waits.</b> Schreier says Rockstar told him so directly. Rockstar pointed to its own history: Vice City came out less than a year after GTA III.</li>
    <li><b>"Sideways expansion".</b> Schreier says that is Rockstar's own term for its plan, and he describes it as more stuff, faster. He says he wouldn't be surprised to see a lot added to GTA VI.</li>
    <li><b>An online mode, probably next year.</b> Schreier's guess is that an online component comes at some point in 2027, but says nobody knows exactly when, and how it will run alongside the story game is still undecided.</li>
  </ul>
  <h2>What Rockstar has said on the record</h2>
  <p>Rockstar's Phil Hooker, who Kotaku calls co-head of development, told Bloomberg in its October making-of feature that the engine, tools and team built for GTA VI will let the studio do things more quickly, and that it can now go more sideways than upwards. Kotaku also points to Rockstar VP of design Stephen Donkin saying before launch that some parts of the map are held back for possible future use.</p>
  <h2>What isn't confirmed</h2>
  <ul>
    <li>Nobody has defined what "sideways expansion" means: story DLC, new areas, online content or all of them.</li>
    <li>Rockstar hasn't announced any expansion, DLC, online mode date, PC version or next game.</li>
    <li>History is a warning: Schreier notes GTA V's planned single-player expansions were cancelled once GTA Online took off, and Red Dead Redemption 2 never got story DLC either.</li>
  </ul>
  <p>For what is confirmed about multiplayer, see <a href="/online/">does GTA 6 have online?</a>, and for PC, <a href="/pc-release/">is GTA 6 coming to PC?</a></p>""",
        sources=[("Kotaku: GTA 6 Is Built To Expand In Ways That Go Beyond GTA Online", "https://kotaku.com/grand-theft-auto-6-is-likely-to-only-get-bigger-in-the-future-2001001934"),
                 ("TweakTown: Rockstar plans 'sideways expansion' for GTA 6 to deliver 'more stuff faster'", "https://www.tweaktown.com/news/114964/rockstar-plans-sideways-expansion-for-gta-6-to-deliver-more-stuff-faster/index.html"),
                 ("Make Tech Easier: Jason Schreier says Rockstar ruled out another eight-year wait after GTA 6", "https://maketecheasier.com/rockstar-schreier-no-eight-year-wait-vice-city/"),
                 ("Bloomberg: Inside the Making of Grand Theft Auto 6", "https://www.bloomberg.com/features/2026-grand-theft-auto-6-making-of/")],
    ),
    dict(
        slug="gta-6-update-01-003-000-first-person-glitch-removed-stash-glitch-survives",
        date="2026-11-30",
        title="What GTA 6's second patch killed: the first-person glitch and the Xbox frame rate trick are gone, the stash bag glitch isn't",
        desc="Update 01.003.000 removed the phone trick that gave GTA VI a first-person camera, and reportedly ended the Xbox Quick Resume frame rate unlock. GamesRadar tested the stash bag money glitch after patching, and it still works.",
        fig=art.patch_aftermath,
        body="""
  <p>When <a href="/news/gta-6-update-01-003-000-patch-notes/">update 01.003.000</a> arrived on November 30, nobody had tested which of GTA VI's launch-week glitches survived it. A few hours later, outlets had answers for three of them.</p>
  <h2>The first-person camera glitch: gone</h2>
  <p>GTA VI has no first-person mode, but players found a way to get one: <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">tap the camera button while putting the phone away</a> and the view stayed in first person until you reloaded a save. The patch notes include a fix for the player being stuck in first person after using the phone, and Kotaku and Dexerto report that the trick no longer works. Kotaku's headline sums up how some players took it: they asked why Rockstar would do that.</p>
  <p>Dexerto notes that Rockstar hasn't said anything about adding a proper first-person option. GTA V only got one in its later re-release, so it's possible, but there's no announcement.</p>
  <p class="note"><b>Update, December 2:</b> players found a new way in within a day. Kotaku, citing IGN, reports this method: own two registered cars with one parked in your garage, drive the other one to the garage, walk in and get into the parked car, then take out your phone and drive out onto the street. The game briefly swaps the cars and the camera stays in first person, even after you get out. It takes more steps than the old trick and has visual glitches, and Kotaku expects Rockstar to patch it too. Make a separate save before you try it, in case you have trouble getting back to the normal camera.</p>
  <h2>The Xbox uncapped frame rate trick: reported gone</h2>
  <p>The notes fix "incorrect framerate" on Xbox Series X|S after resuming the game. Kotaku reports this has seemingly removed the Xbox bug that lifted the 30 fps cap, the <a href="/news/gta-6-xbox-60fps-glitch-digital-foundry-tested/">Quick Resume trick Digital Foundry tested</a> at about 36 fps on average. Kotaku doesn't say it ran its own test, and Digital Foundry hasn't revisited it yet, so treat this as very likely rather than proven. It was never a real 60 fps mode: it also sped up the whole game. See <a href="/frame-rate/">our frame rate page</a>.</p>
  <h2>The stash bag duplication glitch: still works</h2>
  <p>GamesRadar's Scott McCrae installed the patch and tried the <a href="/news/gta-6-stash-bag-duplication-money-glitch/">stash bag glitch</a> again. His verdict: surprisingly, it still works. Drop a stash bag while crouched, pick it up, and the value inside goes up. He also warns not to keep cycling the same bag, because its value eventually drops back down.</p>
  <p>That's one writer's test, and GamesRadar doesn't say which console it used. Rockstar hasn't commented on the glitch, and it could still be closed in a later update, so make a manual save before you try it.</p>
  <h2>In short</h2>
  <ul>
    <li><b>Wanted first person?</b> The phone trick is gone, but a new garage glitch works for now (see the December 2 update above).</li>
    <li><b>On Xbox?</b> Expect a locked 30 fps again after updating.</li>
    <li><b>Need money?</b> The stash bag trick was still working on 01.003.000 as of November 30. <i>Update, December 9:</i> <a href="/news/gta-6-stash-bag-glitch-patched-01-003-001/">01.003.001 has since patched it</a>.</li>
  </ul>""",
        sources=[("Kotaku: Some GTA 6 Players Are Sad After Rockstar Patches Out First-Person Bug", "https://kotaku.com/some-gta-6-players-are-sad-after-rockstar-patches-out-first-person-bug-why-would-they-do-that-2001001904"),
                 ("Dexerto: GTA 6 players demand first-person mode after Rockstar patches out glitch to access it", "https://www.dexerto.com/gaming/gta-6-players-demand-first-person-mode-after-rockstar-patches-out-glitch-to-access-it-3432167/"),
                 ("Kotaku: Worry Not GTA 6 First-Person Fans, People Have Immediately Found A New Glitch", "https://kotaku.com/grand-theft-auto-vi-gta6-first-person-exploit-mode-bug-patch-2001002056"),
                 ("GamesRadar+: GTA 6's latest money-making scheme survived the patch", "https://www.gamesradar.com/games/grand-theft-auto/gta-6s-latest-money-making-scheme-survived-the-patch-and-im-usd1-million-richer-as-a-result/"),
                 ("Kotaku: GTA 6's Second Patch Is A Colossal Collection Of Vital Fixes", "https://kotaku.com/gta6-grand-theft-auto-vi-patch-notes-game-crashes-mission-bugs-2001001865")],
    ),
    dict(
        slug="gta-6-ninja-turtles-storm-drain-easter-egg",
        date="2026-11-30",
        title="GTA 6 hides four turtles, a rat and some pizza in a Lummox County storm drain",
        desc="A Teenage Mutant Ninja Turtles nod in GTA VI: where to find the storm drain, when to go, and the green ooze you can scan with your phone. Plus an unconfirmed Red Dead Undead Nightmare painting.",
        fig=art.turtle_drain,
        body="""
  <p>Leonida's latest pop culture nod is a small one, in more ways than one. In a storm drain in the north of the map, four turtles and a rat sit together next to empty pizza boxes. VICE found and photographed it, and GameRant and VGTimes describe the same scene.</p>
  <h2>Where to find it</h2>
  <ul>
    <li><b>Area:</b> VICE places it in the East Lummox County sewers, just south of Lake Tallaloko, below the weed grow operation there. VGTimes describes the same spot as near Tallaloko Dam, north of Millport, and GameRant as north of Millport. They're all describing the same stretch of road.</li>
    <li><b>Getting down:</b> hop the guardrail by the road and walk down the embankment to a drain with bright green water pouring out.</li>
    <li><b>When:</b> go at night. VICE recommends after 10pm in-game, and GameRant says that in the daytime there's little there apart from the pizza boxes.</li>
  </ul>
  <h2>What you'll see</h2>
  <p>On the east side of the opening, four turtles huddle with a rat that the outlets read as Splinter. Don't rush in: get too close and the rat runs off (GameRant says it jumps into the water and the turtles pull into their shells).</p>
  <p>Look above them for a crack in the drain wall leaking green ooze. Scan it with the WAiNK app on your phone and it's logged as a landmark. VICE calls the entry "Mysterious Ooze", and VGTimes reports a different name, so check what yours says.</p>
  <h2>Also reported: an Undead Nightmare painting</h2>
  <p>KeenGamer reports a nod to Red Dead Redemption: Undead Nightmare: a painting of a figure holding that game's cursed jade mask, in a garage in the northernmost building on the Rialto Islands. The report rests on a post by community creator Synth Potato, and we haven't seen a second outlet confirm it yet, so treat it as unconfirmed for now.</p>
  <p>More finds: <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">easter eggs found so far</a>, <a href="/news/gta-6-mario-luigi-caps-arthur-morgan-hat/">the Mario and Luigi caps</a> and <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">the Vice City portal</a>.</p>""",
        sources=[("VICE: How to Find GTA 6 TMNT Easter Egg", "https://www.vice.com/en/article/gta-6-tmnt-easter-egg-location/"),
                 ("GameRant: The Teenage Mutant Ninja Turtles Have a Hidden Easter Egg in GTA 6", "https://gamerant.com/gta-6-where-find-teenage-mutant-ninja-turtles-tmnt-easter-egg-location/"),
                 ("VGTimes: GTA 6 Players Discover Teenage Mutant Ninja Turtles Easter Egg", "https://vgtimes.com/gaming-news/175706-gta-6-players-discover-teenage-mutant-ninja-turtles-easter-egg-featuring-green-mutagen-pizza-and-splinter.html"),
                 ("KeenGamer: GTA 6 Players Discover Hidden Undead Nightmare Easter Egg", "https://www.keengamer.com/articles/news/gta-6-players-discover-hidden-undead-nightmare-easter-egg/")],
    ),
    dict(
        slug="gta-6-update-01-003-000-patch-notes",
        date="2026-11-30",
        title="GTA 6 update 01.003.000 is out: more than 100 fixes for progress blockers, crashes and Xbox frame rate",
        desc="GTA VI's second post-launch update is much bigger than the first. Rockstar's notes fix stuck missions in every chapter, crashes, an Xbox frame rate bug after resuming, BuckMe interest and a long list of graphics glitches. No 60 fps mode, and no word on the stash bag glitch.",
        fig=art.patch_three,
        body="""
  <p>A week after the <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">seven-fix 01.002.002</a>, Rockstar has released GTA VI's second post-launch update today, November 30. It's version <b>01.003.000</b> on PS5 and <b>1.0.3.0</b> on Xbox Series X|S, and Rockstar's notes on its support site call it Title Update 930.087.001. This time the notes are up on day one, and they're long: by our count GameRant's full copy runs to 117 items.</p>
  <h2>Size and rollout</h2>
  <ul>
    <li><b>PS5:</b> about 1.18 GB. Like last week's patch, it reaches players in waves. MP1st, Notebookcheck and PC Games Hardware report a third of players first, about two thirds after three hours and everyone after about six. If you don't have it, press Options on GTA VI's tile and choose Check for Update.</li>
    <li><b>Xbox Series X|S:</b> about 2.34 GB.</li>
  </ul>
  <h2>The fixes that matter most</h2>
  <ul>
    <li><b>Progress blockers in every chapter.</b> Rockstar says it fixed a "significant number" of issues that stopped story progress, plus optional missions that got stuck and story missions that didn't appear. If your playthrough stalled, update and try again.</li>
    <li><b>Can't switch characters in Chapter 3?</b> A bug that stopped you swapping between Jason and Lucia after the Missing Tourists mission is fixed.</li>
    <li><b>Catering Truck showing up twice?</b> After installing the update, close the game completely and start it again. The outlets say a restart now clears it.</li>
    <li><b>Crashes:</b> a "significant number" of crash fixes, plus black screens that locked the game and audio going missing or out of sync.</li>
    <li><b>Xbox frame rate:</b> fixes an incorrect frame rate on Series X|S after resuming the game. That sounds like it's aimed at the <a href="/news/gta-6-xbox-60fps-glitch-digital-foundry-tested/">Quick Resume "60 fps glitch"</a>, but the notes don't say so and nobody has tested it yet, so we can't confirm the trick is gone.</li>
    <li><b>Money and clothes:</b> BuckMe interest payments that weren't being paid, owned outfits vanishing from your wardrobe, and missing Ultimate Edition store content are all fixed.</li>
    <li><b>Weather:</b> weather that got stuck, or changed too quickly, is fixed again.</li>
  </ul>
  <h2>Everything else, in short</h2>
  <ul>
    <li><b>Partners:</b> warping, swaps you couldn't make or were forced into, dying on a swap, partners who stopped taking cover or fighting, and partners crashing cars.</li>
    <li><b>Player:</b> getting stuck in stores, garages and elevators, being thrown out of the car in Pay 'n' Spray, long-range shots doing no damage, permanent sweat, and the camera staying in first person after you use the phone.</li>
    <li><b>Police and NPCs:</b> wanted levels with no witnesses, and people ignoring robberies and whistles.</li>
    <li><b>Activities:</b> aiming in pool and mini golf, falling off the boat while fishing, scuba oxygen, JoySystem games and shooting range targets.</li>
    <li><b>Graphics:</b> texture and shadow flicker, reflections, ghosting, blurry roads, and cars, grass and water popping in.</li>
    <li><b>Phone and map:</b> every phone app showing as unavailable, missing mission blips and several GPS route errors.</li>
  </ul>
  <h2>What isn't in it</h2>
  <ul>
    <li><b>No 60 fps or performance mode.</b> The game still targets 30 fps on every console, as PC Games Hardware notes. See <a href="/frame-rate/">our frame rate page</a>.</li>
    <li><b>No mention of the <a href="/news/gta-6-stash-bag-duplication-money-glitch/">stash bag duplication glitch</a>.</b> The only stash bag fix is for bags you couldn't pick up after a dye pack exploded. No outlet has yet reported whether the glitch still works on 01.003.000, so don't assume either way.</li>
    <li><b>No new features or settings</b> are listed, and still no word on PC or an online mode.</li>
  </ul>
  <p>For problems this update doesn't cover, see <a href="/news/gta-6-launch-bugs-psn-outages/">our launch bugs report</a>.</p>""",
        sources=[("Rockstar Support: GTA VI Title Update 930.087.001 notes (PS5, Xbox Series X|S)", "https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s"),
                 ("VICE: GTA 6 Update 1.003.000 Is Live Today", "https://www.vice.com/en/article/gta-6-update-1-003-000-patch-notes/"),
                 ("GameRant: New GTA 6 Update Patch Notes Released for November 30", "https://gamerant.com/new-gta-6-update-patch-notes-november-30-2026/"),
                 ("MP1st: GTA 6 Update 1.003 Released on November 30", "https://mp1st.com/title-updates-and-patches/gta-6-update-1-003-released-on-november-30"),
                 ("Notebookcheck: GTA 6 update fixes crashes, Xbox issues, and major bugs", "https://www.notebookcheck.net/GTA-6-update-fixes-crashes-Xbox-issues-and-major-bugs.1463251.0.html"),
                 ("PC Games Hardware: GTA 6 Update 01.003.000 patch notes (German)", "https://www.pcgameshardware.de/GTA-6-Spiel-55239/News/Update-01-003-000-Patch-Notes-PS5-Xbox-1561471/")],
    ),
    dict(
        slug="gta-6-stash-bag-duplication-money-glitch",
        date="2026-11-29",
        title="GTA 6's stash bag glitch makes millions in minutes: how it works, and why it probably won't last",
        desc="Players found a way to duplicate the loot in GTA 6's stash bags by dropping and picking them up while crouched. What three outlets report, where they disagree, and what to know before you try it.",
        fig=art.stash_glitch,
        body="""
  <p>GTA 6 keeps the money tight on purpose, so it didn't take long for players to find a shortcut. Since the end of last week a <b>stash bag duplication glitch</b> has been doing the rounds on social media, and ComicBook, VICE and Insider Gaming have all written up the same basic trick. VICE says it tested the glitch itself and got it working. None of them name a game version, but nobody reports a patch since 01.002.002 on November 23, so it should work on the current build.</p>
  <h2>What stash bags are</h2>
  <p>Stash bags are where your loot goes when you rob a drug den, a jewelry store or a business holding marked bills. Each character carries up to two, and they aren't money until you sell them to a <a href="/fences/">fence</a>. If you die or get arrested, you lose them. The glitch increases what's inside a bag without robbing anything else.</p>
  <h2>How the glitch works</h2>
  <p>The three write-ups describe the same steps:</p>
  <ol>
    <li>Fill a stash bag with a robbery, then get clear of the police.</li>
    <li><b>Crouch</b>, and from now on don't touch the left stick.</li>
    <li>Hold L1 / LB for the weapon wheel, go to the <b>Items</b> tab (R1 / RB), highlight the bag and hold Circle / B to drop it.</li>
    <li>Still without moving, turn the camera with the right stick until the pick-up prompt shows, then pick the bag up (Triangle / Y).</li>
    <li>Check the bag. It should be worth more. Repeat until it stops growing.</li>
  </ol>
  <p>Carrying two bags? Insider Gaming says to drop the second bag first, then the first, and both go up.</p>
  <h2>How much you get</h2>
  <p>This is where the reports disagree. ComicBook relays a player clip claiming about $1.4 million in five minutes and says bags max out at $130,000 each. Insider Gaming says each pick-up adds the original amount again and stops working after roughly 8 to 12 repeats. VICE says the contents double each time, and that the most it got into one bag was <b>$277,200</b>. Your results will depend on what the bag held to begin with.</p>
  <p>VICE also describes how to scale it up: take a van to the drug warehouse east of Hamlet, fill it with duplicated bags and drive them to Tyrone in Vice City. It points out that BuckMe still has a $2 million limit, so money over that shows as pending until you spend some.</p>
  <h2>Before you try it</h2>
  <ul>
    <li><b>Make a manual save first.</b> No outlet reports any damage to saves, but it's an exploit. A spare save costs nothing (see <a href="/how-to-save/">how saving works</a>).</li>
    <li><b>Expect a patch.</b> Rockstar hasn't commented, but ComicBook and Insider Gaming both expect a fix, so don't count on this lasting.</li>
    <li><b>It can flatten the game.</b> Early chapters are built around being short of cash. If you want that feeling, leave this until after the story. The <a href="/make-money/">honest ways to make money</a> still work.</li>
    <li>We don't know if duplicated loot counts toward the fencing lines of the <a href="/100-percent/">100% checklist</a>. No outlet has checked.</li>
  </ul>
  <p>We haven't tested the glitch ourselves, so treat the amounts as reported, not guaranteed. We'll update this post if Rockstar patches it.</p>
  <p class="note"><i>Update, November 30:</i> update 01.003.000 is out, and its notes don't mention the duplication glitch. Nobody has reported yet whether it still works on the new version. <a href="/news/gta-6-update-01-003-000-patch-notes/">What the update fixes</a>.</p>
  <p class="note"><i>Update, November 30 (later):</i> GamesRadar tested it after installing 01.003.000 and says it still works. <a href="/news/gta-6-update-01-003-000-first-person-glitch-removed-stash-glitch-survives/">What the patch killed and what survived</a>.</p>
  <p class="note"><i>Update, December 9:</i> update 01.003.001 (December 8) has closed the glitch. GamesRadar tested it on PS5 and it no longer works, though Rockstar's notes don't mention it. <a href="/news/gta-6-stash-bag-glitch-patched-01-003-001/">What we know about the fix</a>.</p>""",
        sources=[("VICE: New GTA 6 Money Glitch Lets You Duplicate Millions in Minutes", "https://www.vice.com/en/article/new-gta-6-money-glitch-lets-you-duplicate-millions-in-minutes/"),
                 ("ComicBook: Ultra-Fast GTA 6 Stash Bag Money Glitch Lets Users Make $1.5 Million in 5 Minutes", "https://comicbook.com/gaming/news/ultra-fast-gta-6-stash-bag-money-glitch-lets-users-make-1-5-million-in-5-minutes/"),
                 ("Insider Gaming: GTA 6 Stash Bag Money Glitch", "https://insider-gaming.com/how-to-gta-6-money-glitch-stash-bag-duplication/"),
                 ("Shacknews: How stash bags work in GTA 6", "https://www.shacknews.com/article/151417/how-stash-bags-work-gta6")],
    ),
    dict(
        slug="gta-6-bigfoot-skunk-ape-kirk-questline",
        date="2026-11-29",
        title="GTA 6's Bigfoot is real: how to start the Skunk Ape questline and get Mister Mangrove's tranquilizer rifle",
        desc="Leonida's swamps have their own Bigfoot, the Skunk Ape, and a cryptid hunter called Kirk wants your help catching it. How to start his three-part side questline, what you get, and where the guides disagree.",
        fig=art.skunk_ape,
        body="""
  <p>GTA V had its peyote Bigfoot. GTA VI goes further: the swamps of Mariana County are home to the <b>Skunk Ape</b>, a local legend Kirk, a self-styled cryptid expert, calls Mister Mangrove. Players began running into it on launch day, and by now the big guide sites have mapped out the whole side questline. It sits in the game's Strangers &amp; Freaks side content, so it has no story marker until you find it.</p>
  <h2>How to start it</h2>
  <p>There are two ways in, and you don't need to get far into the story for either.</p>
  <ul>
    <li><b>Read a Skunk Ape flyer.</b> Kirk's posters hang in bars in the south. GTABase points to one in a bar in Hamlet, and Beebom adds another at the Rusty Anchor in Key Lento. Reading one puts Kirk in your phone's contacts. Call him to start.</li>
    <li><b>See it yourself.</b> VGC and Insider Gaming say you can stumble on the creature on the roads around Cottonmouth Lake, just south of Hamlet. Listen for a low growl near an animal carcass, and look for a strange effigy tied to a tree. VGC says Kirk then calls you a few days later.</li>
  </ul>
  <p>Every Kirk mission is <b>night only</b>. If you call him in daylight, sleep in a bed to pass the time.</p>
  <h2>The three parts</h2>
  <table>
    <tr><th>Mission</th><th>When</th><th>What you do</th></tr>
    <tr><td>Skunk Apeology 101</td><td>Chapter 1</td><td>Meet Kirk at his truck in the swamps near Pelican River, follow his drone and track the creature to a tree effigy. GTABase lists a $1,000 payment.</td></tr>
    <tr><td>Search for Tree Effigies</td><td>After part 1</td><td>Find and inspect effigies in a search area. Beebom says you need three of nine, and Focus highlights them.</td></tr>
    <tr><td>Advanced Skunk Apeonomics</td><td>Chapter 2</td><td>A few days later Kirk texts you. You hunt Mister Mangrove from his helicopter over Cottonmouth Lake with a tranquilizer rifle.</td></tr>
  </table>
  <p>PowerPyx says the final part has to be played by whichever of Jason or Lucia did the earlier ones. VGC's guide says only Jason can start the quest, but GTABase, PowerPyx and Beebom all say either protagonist can, so we think VGC's note is out of date.</p>
  <h2>What you get</h2>
  <ul>
    <li><b>Mister Mangrove Laird 350</b>, a unique tranquilizer rifle. PowerPyx says it's handed to you at the start of the last mission, and you keep it whatever happens.</li>
    <li><b>Cash</b>: $1,000 from part 1, and up to $10,000 at the end, depending on your choice.</li>
    <li><b>Progress</b> toward the Strangers &amp; Freaks trophy or achievement. PowerPyx says any ending counts.</li>
  </ul>
  <details class="spoiler"><summary>Spoiler: how the last mission ends</summary>
  <p>After the helicopter chase you follow the creature on foot to a shack, get knocked out by spores and play short dream sections as a frog and then a fly. When you come round, you overhear Kirk, and the mission ends on a choice. Shoot Mister Mangrove and Kirk pays you $10,000, though PowerPyx says things go badly for everyone on the flight out. Shoot Kirk, or do nothing, and the creature drags him into the swamp and you get no money.</p>
  </details>
  <h2>How sure are we?</h2>
  <p>The broad strokes are solid: VGC, GTABase, PowerPyx, Beebom and Insider Gaming all describe the same creature, the same contact and the same swamp. The fine print isn't settled. The guides name different flyer spots and first-sighting places, and only some list rewards. Rockstar hasn't said anything about the quest. We haven't added it to our <a href="/map/">map</a> as verified, because no guide has published exact coordinates.</p>
  <p>Looking for more side content? See our <a href="/news/gta-6-hidden-stat-boost-missions/">stat boost missions</a>, the <a href="/news/gta-6-cool-dog-missing-persons-simulation-npc/">side secrets roundup</a> and the full <a href="/activities/">activities list</a>.</p>""",
        sources=[("VGC: GTA 6 Bigfoot explained: How to find 'Bigfoot' in GTA 6", "https://www.videogameschronicle.com/guide/gta-6-bigfoot-explained-how-to-find-bigfoot-in-gta-6/"),
                 ("GTABase: Skunk Apeology 101 (Search for the Skunk Ape)", "https://www.gtabase.com/gta-6/strangers/search-for-the-skunk-ape"),
                 ("PowerPyx: GTA 6 Help Kirk Find Mr. Mangrove walkthrough", "https://www.powerpyx.com/gta-6-help-kirk-find-mr-mangrove-walkthrough/"),
                 ("Beebom: Where to Find Bigfoot in GTA 6", "https://beebom.com/gta-6-bigfoot-location-guide/"),
                 ("Insider Gaming: Where to find Bigfoot in GTA 6", "https://insider-gaming.com/where-to-find-bigfoot-gta-6/"),
                 ("Dread Central: 'GTA VI' Has a Full-Blown Bigfoot Horror Mystery Hidden in Its Swamps", "https://www.dreadcentral.com/news/598338/gta-vi-has-a-full-blown-bigfoot-horror-mystery-hidden-in-its-swamps/")],
    ),
    dict(
        slug="gta-6-deep-roots-memorial-developer-tributes",
        date="2026-11-28",
        title="GTA 6's Deep Roots memorial: Rockstar developers left the names of lost family members in Leonida",
        desc="North of Hamlet there's a quiet memorial wall called the Deep Roots Memorial Sanctuary. Three Rockstar developers have now said that plaques on it honour their own family. Where it is, and what we know.",
        fig=art.deep_roots,
        body="""
  <p>Not every secret in Leonida is a joke or a film reference. In free roam, just north of Hamlet in Vice-Dale, there's a place called the <b>Deep Roots Memorial Sanctuary</b>: a wall covered in names on small plaques. This week, Rockstar developers started telling the stories behind some of them.</p>
  <h2>What the developers have shared</h2>
  <ul>
    <li><b>Bradley Stone</b> posted a clip on X on November 27 showing Jason at a plaque for his daughter, who he and his wife lost in 2023. He wrote that he hopes "everyone finds this place in Leonida."</li>
    <li><b>Matt Green</b>, credited in the game's testing team, shared on Instagram that one plaque, dated March 2026, honours his mother.</li>
    <li><b>Terrance Radcliff</b>, a production designer, posted on X about plaques for his father and his daughter.</li>
  </ul>
  <p>PlayStation LifeStyle reported Stone's post on November 27. Rockstar Report rounded up all three a day earlier.</p>
  <h2>Is every name a developer's relative?</h2>
  <p>We don't know. The wall holds many more names than the handful that have been identified, and Rockstar hasn't said anything about the sanctuary. Rockstar Report points out there's no evidence that every plaque belongs to a staff member's family. So far, only the names the developers themselves have pointed to are confirmed.</p>
  <h2>How to find it</h2>
  <p>No outlet has published exact directions yet, only that it's a short way north of Hamlet and open in free roam, with no mission or time of day needed. We haven't added it to our <a href="/map/">map</a> as a verified location until there's a confirmed position. If you visit, it's worth remembering that these are real people.</p>
  <p>For lighter finds, see our <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">easter eggs roundup</a> and the <a href="/activities/">activities list</a>.</p>""",
        sources=[("PlayStation LifeStyle: GTA 6: Rockstar Employee Shares Story Behind Game's Hidden Heartbreaking Tribute", "https://www.playstationlifestyle.net/2026/11/27/gta-6-hidden-heartbreaking-tribute-rockstar-developer"),
                 ("Rockstar Report: GTA 6's Deep Roots Memorial Honors Developers' Families", "https://rockstarreport.com/news/gta-6-memorial-rockstar-developers-families")],
    ),
    dict(
        slug="gta-6-hidden-stat-boost-missions",
        date="2026-11-28",
        title="GTA 6's hidden stat boost missions: six side missions that permanently raise health, stamina and Focus",
        desc="Gyms aren't the only way to get stronger in GTA VI. Six hidden side missions give a permanent boost to max health, stamina or Focus, and one raises all three. How to start each one, and what you get.",
        fig=art.stat_missions,
        body="""
  <p>Our <a href="/stats/">stats guide</a> covers the slow way to train Jason and Lucia: gyms, running and the shooting range. There's also a quicker way. A handful of hidden side missions give a <b>permanent</b> boost to max health, stamina or Focus when you finish them. None of them has a map marker until you trigger it, so most players find them by accident.</p>
  <p>GamesRadar+ has played through six of them and published a list on November 27. Windows Central and GTABase have separately written up The Final Flush. Here's how to start each one. We've kept the endings inside spoiler boxes.</p>
  <h2>The six missions</h2>
  <table>
    <tr><th>Mission</th><th>Boost</th><th>Where it starts</th></tr>
    <tr><td>Alien abduction</td><td>Health, stamina and Focus</td><td>An abandoned roadside car at night</td></tr>
    <tr><td>The Final Flush</td><td>Stamina</td><td>A QR poster in a public restroom</td></tr>
    <tr><td>Crop dusting</td><td>Stamina</td><td>A poster at a motel, Chapter 2</td></tr>
    <tr><td>Circles of Hell</td><td>Health</td><td>A red-lit garage in Port Gellhorn, around midnight</td></tr>
    <tr><td>Mushroom obstacle course</td><td>Stamina, plus a tattoo</td><td>A yellow shipping crate at Lake Tallaloko</td></tr>
    <tr><td>Iguana shooting</td><td>Focus, plus $250</td><td>Gunfire in the woods by a road construction site</td></tr>
  </table>
  <h2>Alien abduction: all three stats</h2>
  <p>This is the best one. At night, look for a car by the road with its doors open and lights flashing. GamesRadar says it can appear in more than one place, and its writer found one near Port Gellhorn. Follow the trail from the car, use Focus to spot a light in the trees, pick up the item there, then go back to the car. You'll be abducted and wake up by the road. The car gets impounded at the nearest police station, so don't use one you care about.</p>
  <p>To finish it, sleep with the same character for a day or two until the dreams start.</p>
  <details class="spoiler"><summary>Spoiler: how the abduction mission ends</summary>
  <p>The dreams are a set of puzzles: a keypad code (random each time, so write yours down) and a four-light panel. Avoid the middle door. Back in the real world, go to the radio tower above Shoeless Keys, enter the code from your dream, solve the light panel again and finish the rescue. Move quickly near the end, because gas drains your health. The permanent health, stamina and Focus boost comes when the rescue is done, not when you wake up.</p>
  </details>
  <p><b>Update, December 8:</b> don't shoot what you find at the end. PlayStation LifeStyle, following a ComingSoon report, has written up a player clip posted on X that shows the other way the rescue can go. Gfinity also says both Jason and Lucia get the stat boost when you finish it the right way.</p>
  <details class="spoiler"><summary>Spoiler: the bad ending</summary>
  <p>If you shoot the alien instead of carrying it out, alarms go off and the facility fills with nerve gas. You can still reach the surface, but a UFO arrives and kills the character who fired, and you get the "Wasted" screen with no stat boost. Carry it out and the UFO takes it back and deals with the police for you. This comes from a single player clip, and we haven't tested it ourselves.</p>
  </details>
  <h2>The Final Flush: stamina</h2>
  <p>Find a "Stop, Don't Flush!" poster in a public restroom and scan its QR code with the WAiNK app. GTABase lists three spots: the men's room at the Corsair Key restroom block (the easiest early on), the Watson Bay campground restrooms, and the ladies' room at the Nine1Nine club in Vice City. Reply to the message, then go to Frank's Waffles in Tequesta at <b>night</b>. During the day the icon shows a padlock. GTABase says only one of the two protagonists can do it, and the stamina boost goes to whoever does.</p>
  <details class="spoiler"><summary>Spoiler: what happens in The Final Flush</summary>
  <p>The man at the diner, Dr. Merle, drives you to a sewage plant on Gloriana Key. You get inside, set three lights to green on a control panel to open a staircase, and reach the chamber he's after. The plant's alarm gives you a one-star wanted level, and you wake up at your safehouse.</p>
  </details>
  <h2>Crop dusting: stamina</h2>
  <p>In Chapter 2, scan the crop-dusting poster outside the reception of the motel. It sends you to McKittrick Farm. Dust the crops, then come back later when the farm asks you to collect chemicals.</p>
  <details class="spoiler"><summary>Spoiler: how it ends</summary>
  <p>You eat one of the mutated strawberries. This is the "Hulk-like" side quest in our <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">easter eggs roundup</a>.</p>
  </details>
  <h2>Circles of Hell: health</h2>
  <p>Around midnight, look for an open garage in Port Gellhorn lit up in red. Go inside with the people there. As well as the health boost, you get a shotgun and a T-shirt.</p>
  <p><b>Update, December 5:</b> GTABase has a full walkthrough. The garage belongs to a brown-yellow house one block south of the water tower in northern Port Gellhorn, and two metalheads, Belzabub and Dave, are inside late at night (GTABase says around midnight to 1am; Dread Central says between midnight and 4am). Pick the "Having Fun?" option, get in the back of the van that turns up, then choose "Look Into the Fire". You don't need your own weapons. The shotgun is the <b>Hellspawn Comshot 12</b>, the T-shirt is the Circles of Hell top, and Satan-themed tattoos unlock at tattoo parlours. If the garage stays shut, GTABase suggests a nearby random event may be blocking it: leave, sleep until midnight and try again, or come back another day.</p>
  <details class="spoiler"><summary>Spoiler: what's in the garage</summary>
  <p>The mission ends with a fight against "the devil". You shoot your way through a hellscape, through a green portal and past giant ribcages to a throne. GTABase says the boss can only be hurt while his health bar is red: when it's black, clear the minions around him first, and repeat. If you die, an "Eat" option at the throne restarts the fight. The shotgun is beside the ruined throne when you come round.</p>
  </details>
  <h2>Mushroom obstacle course: stamina and a tattoo</h2>
  <p>Go to the logging yard at Lake Tallaloko, north of Milliport, and climb into the yellow shipping crate. GamesRadar's writer found it open, but says a reader needed a cutting tool to get in. Finishing the course gives a stamina boost and a new tattoo.</p>
  <h2>Iguana shooting: Focus and $250</h2>
  <p>In the same area as GamesRadar's abduction car, follow the sound of gunfire into the woods next to a road construction site. Win the $250 bet. You'll get your money back plus $250 and a permanent Focus boost. GamesRadar recommends the Duke 556 assault rifle.</p>
  <h2>How sure is this?</h2>
  <p>GamesRadar's writer played each mission and describes the rewards first-hand. The Final Flush also matches Windows Central's and GTABase's walkthroughs. Rockstar hasn't published a list, and GamesRadar expects to find more, so there may be other stat boost missions. Meditation spots also raise Focus, and they're on our <a href="/collectibles/">collectibles page</a>.</p>
  <p>For the rest of what there is to do, see the <a href="/activities/">activities list</a>.</p>""",
        sources=[("GamesRadar+: All the GTA 6 stat boost missions we've found", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-increase-stats-missions/"),
                 ("GamesRadar+: GTA 6 alien abduction mission", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-alien-mission-abduction/"),
                 ("PlayStation LifeStyle: GTA 6's alien easter egg takes a horrifying turn nobody expected", "https://www.playstationlifestyle.net/2026/12/07/gta-6-alien-easter-egg-secret-bunker"),
                 ("ComingSoon: GTA 6's alien easter egg takes a horrifying turn", "https://www.comingsoon.net/games/news/2239633-gta-6-alien-easter-egg-secret-bunker"),
                 ("Gfinity: GTA 6, how to save the alien", "https://www.gfinityesports.com/article/gta-6-how-to-save-the-alien"),
                 ("Windows Central: How to start and complete The Final Flush hidden side mission in GTA 6", "https://www.windowscentral.com/gaming/how-to-start-and-complete-the-final-flush-hidden-side-mission-in-gta-6-and-get-a-permanent-stamina-increase"),
                 ("GTABase: The Final Flush", "https://www.gtabase.com/gta-6/strangers/the-final-flush"),
                 ("GTABase: How to fight Satan in GTA 6", "https://gtabase.com/gta-6/articles/how-to-fight-satan-in-gta-6"),
                 ("Dread Central: GTA VI is hiding a horror game", "https://www.dreadcentral.com/gaming/598519/gta-6-horror-easter-eggs-2/")],
    ),
    dict(
        slug="gta-6-rockstar-uk-union-vote-result",
        date="2026-11-27",
        title="Rockstar's UK staff vote against union recognition, a week after GTA 6's launch",
        desc="Rockstar's UK developers rejected a recognition deal with the IWGB union by about three to one, on a 93% turnout. The numbers, what Rockstar and the union said, and the tribunal case still waiting on a ruling.",
        fig=art.union_vote,
        body="""
  <p>The ballot ran across GTA VI's launch, and the result came in on <b>November 26</b>: Rockstar's UK staff voted against formally recognising the <b>IWGB Rockstar Game Workers Union</b>.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>1,163 against</b> (75.3%) and <b>381 for</b> (24.7%), out of 1,544 votes (IGN).</li>
    <li><b>Turnout:</b> 93.2%.</li>
    <li><b>Who voted:</b> staff at Rockstar's five UK studios in Edinburgh, Leeds, Lincoln, Dundee and London. The ballot ran for two weeks (Engadget).</li>
  </ul>
  <h2>What it means</h2>
  <p>Without a recognition agreement, Rockstar doesn't have to negotiate with the union or hold regular meetings with its representatives, Engadget explains. The union still exists, and staff can still join it.</p>
  <h2>What both sides said</h2>
  <p>Jennifer Kolbe, Rockstar's head of publishing, said in a statement to IGN and the Press Association that the result reflects the team's support for keeping "direct relationships, collaboration and open dialogue". Before the vote she had told Bloomberg that if staff wanted a union, they would have one.</p>
  <p>The IWGB said the result "isn't a sign to retreat" and that it will keep organising for pay transparency, paid overtime written into contracts, and protections against AI and layoffs.</p>
  <h2>The tribunal case</h2>
  <p>The campaign grew after Rockstar fired a group of UK workers in October 2025. Rockstar says they shared confidential details about the game and made disparaging comments. The union says they were fired over union activity. Outlets give different numbers for how many workers were fired: IGN says 31, and The Herald says 23 former workers are part of the case. An employment tribunal in Glasgow heard closing submissions this month, and it hasn't ruled yet. We'll update this post when it does.</p>
  <p class="note">This doesn't change anything in the game, its patches or its support. We're reporting it because it's news from the studio that made GTA VI.</p>""",
        sources=[("IGN via Yahoo: Rockstar Games issues statement as union vote fails", "https://www.yahoo.com/news/politics/articles/rockstar-games-issues-statement-union-152212046.html"),
                 ("Engadget: Workers at GTA 6 studio Rockstar Games vote overwhelmingly against union recognition", "https://www.engadget.com/2329177/workers-gta-6-studio-rockstar-games-vote-against-union-recognition/"),
                 ("The Herald via Yahoo UK: 'A sign to double down': Rockstar's UK staff vote against union recognition ballot", "https://uk.news.yahoo.com/sign-double-down-rockstars-uk-162826826.html"),
                 ("Game*Spark: Rockstar union vote rejected with 75% against", "https://en.gamespark.jp/article/2026/11/27/2730.html")],
    ),
    dict(
        slug="gta-6-hidden-playlists-sniper-of-la-perle-the-vault",
        date="2026-11-27",
        title="GTA 6's two hidden playlists: how to unlock The Sniper of La Perle and The Vault",
        desc="GTA VI has two secret playlists you unlock by scanning posters, and you need both for 100% completion. Where the five posters are, and how to listen once you've found them.",
        fig=art.hidden_playlists,
        body="""
  <p>GTA VI's 100% checklist has a line called <b>Unique playlists</b>, and it isn't obvious how to get them: they don't appear in the radio menu until you find them. There are two, and you unlock both by scanning posters with your phone. Your progress is under Progress, then Collections, then Exploration, then Unique Playlists.</p>
  <h2>The Sniper of La Perle: four posters</h2>
  <p>This one is a 22-track playlist made up mostly of Haitian and Creole-language music. VICE reports it's hosted by Florida rapper Kodak Black, and it includes several of his songs. Scan all four posters (locations from PowerPyx's guide):</p>
  <ol>
    <li><b>Aunt Zola's Soul Food</b>, La Perle: inside the restaurant, by the cashier.</li>
    <li><b>TWA Ponya Tattoo</b>, La Perle: on the table next to the entrance.</li>
    <li><b>Drip Drops</b>, La Perle: on the counter next to the clerk in the clothing store.</li>
    <li><b>Jack of Hearts</b>, Crosstown: on a crate in the eastern recording booth on the club's second floor.</li>
  </ol>
  <p>The game doesn't show which posters you've already scanned, so if it hasn't unlocked after four, go back and scan each one again. When it unlocks, you'll find it under <b>On Demand</b>, in a car or on Jason or Lucia's earbuds.</p>
  <h2>The Vault: one poster</h2>
  <p>Go to <b>The Vault</b> nightclub in Downtown Vice City and scan the red poster just inside the entrance. The playlist then appears in the radio list as The Vault.</p>
  <p class="note">The poster locations come from PowerPyx's collectibles guide, which was updated November 23. VICE gives the same four locations for The Sniper of La Perle. Rockstar hasn't published an official list.</p>
  <p>For the regular stations, see our <a href="/radio-stations/">radio stations guide</a>. For everything else on the checklist, see the <a href="/100-percent/">100% guide</a>.</p>""",
        sources=[("PowerPyx: GTA 6 All Unique Playlist Collectible Locations", "https://www.powerpyx.com/gta-6-all-unique-playlist-collectible-locations/"),
                 ("VICE: GTA 6 players discover secret radio station hosted by Florida rap star Kodak Black", "https://www.vice.com/en/article/gta-6-players-discover-secret-radio-station-hosted-by-florida-rap-star-kodak-black/")],
    ),
    dict(
        slug="gta-6-justice-original-score-december-11",
        date="2026-11-26",
        title="GTA 6's original score by Justice comes out December 11, after The Album's 34 songs",
        desc="Justice's Grand Theft Auto VI: Original Score arrives December 11 with 30 tracks and a three-hour suite of bonus music. Here's how it differs from GTA VI: The Album, the 34-song soundtrack that's already out.",
        fig=art.music_releases,
        body="""
  <p>GTA VI now has two official albums. One is already out, and Rockstar has put the second up for pre-order: <b>Grand Theft Auto VI: Original Score by Justice</b>, out on <b>December 11, 2026</b>.</p>
  <h2>The score: Justice, December 11</h2>
  <p>The French electronic duo Justice worked on GTA VI's music with Rockstar, and this album is the music they made for the game itself, not radio songs. Rockstar's store says it "features 30 tracks and a number of bonus digital tracks comprising a 3 hour-long suite of material from the game."</p>
  <ul>
    <li><b>Formats:</b> triple black vinyl (Rockstar Store), a limited triple crystal clear vinyl, a double CD and a digital album. Justice's Bandcamp lists pre-orders at €45, €17 and €11 for the clear vinyl, CD and digital album. Prices elsewhere vary by store and region.</li>
    <li><b>Streaming:</b> Game Rant reports the full score also goes to streaming services on December 11.</li>
    <li><b>Tracks you may know:</b> it includes "Flower in a Hurricane", featuring Tame Impala, SZA and King Gizzard &amp; the Lizard Wizard, and "Pusher", featuring Gesaffelstein. Both came out as singles in October.</li>
  </ul>
  <h2>The Album: 34 songs, out now</h2>
  <p><b>Grand Theft Auto VI: The Album</b> came out on <b>November 20</b>, the day after launch, made with Atlantic Records. It's 34 tracks from artists including Travis Scott, Dua Lipa, Lana Del Rey, Cardi B, JENNIE and Burna Boy, with two Justice tracks among them (KeenGamer).</p>
  <p>You may have seen a claim that it broke Spotify's soundtrack record with <b>29.85 million streams</b> on its first day. That figure comes from third-party chart trackers. Spotify, Rockstar and Atlantic haven't confirmed it, so treat it as unofficial.</p>
  <h2>Which one has the radio songs?</h2>
  <p>Neither album is the full in-game radio. The Album is a selection of songs, and the score is Justice's music for the game. For the stations and hosts, see our <a href="/radio-stations/">radio stations guide</a>.</p>""",
        sources=[("Rockstar Store: Grand Theft Auto VI: Original Score by Justice (Triple Black Vinyl)", "https://store.rockstargames.com/merchandise/buy-gta-vi-original-score-by-justice-triple-black-vinyl"),
                 ("Justice on Bandcamp: Grand Theft Auto VI: Original Score by Justice", "https://etjusticepourtous.bandcamp.com/album/grand-theft-auto-vi-original-score-by-justice"),
                 ("Game Rant: December 11 is suddenly an exciting day for GTA 6 players", "https://gamerant.com/gta-6-original-score-release-december-11-2026/"),
                 ("KeenGamer: GTA 6: The Album is out now with 34 songs from major artists", "https://www.keengamer.com/articles/news/gta-6-the-album-is-out-now-with-34-songs-from-major-artists/"),
                 ("God is a Geek: GTA 6 album posts reported Spotify soundtrack record", "https://godisageek.com/2026/11/gta-6-album-spotify-record/")],
    ),
    dict(
        slug="gta-6-uk-launch-week-retail-142-million",
        date="2026-11-26",
        title="GTA 6 doubled UK games retail sales in launch week, but it isn't GTA V in the shops",
        desc="NielsenIQ's UK figures for GTA VI's launch week: £142 million of games retail, £32 million of boxed GTA VI copies, and a rush on controllers and SSDs. Why the boxed number ranks only 17th all-time.",
        fig=art.uk_retail,
        body="""
  <p>The first UK sales data for GTA VI is in. NielsenIQ, which tracks what UK shops sell, published its launch-week numbers on November 26, covering <b>November 19 to 21</b>. They only count boxed games, consoles and accessories sold at retail. PlayStation Store and Xbox Store downloads aren't included.</p>
  <h2>The numbers</h2>
  <ul>
    <li><b>£142 million</b> spent on games retail in the UK that week, <b>up 99%</b> on the week before.</li>
    <li><b>£43 million</b> of that was boxed games, up 409% and the biggest week for physical games since Christmas 2018.</li>
    <li><b>£32 million</b> was boxed GTA VI, about <b>74%</b> of all boxed game sales that week. <b>88%</b> of it sold on launch day.</li>
    <li>GTA VI also went straight to <b>No.1 on the UK all-formats boxed chart</b>, according to Games Asylum, ahead of EA Sports FC 27.</li>
  </ul>
  <h2>Why it's "only" 17th</h2>
  <p>GTA VI's first week of boxed sales ranks <b>17th</b> among all UK game launches since 1995. GTA V is still first, and GTA IV is 11th. That isn't a sign the game is selling badly. Most people now buy digitally, and NielsenIQ's Dorian Bloch points out that boxed games were half of games retail spending in 2008 but only about 15% so far in 2026. GTA VI's boxed copy also contains just a download code. Even so, Bloch says "GTA VI has still made a huge impact."</p>
  <p>For the worldwide picture, Take-Two reported <a href="/news/gta-6-official-sales-3-79-billion-day-one/">$3.79 billion in day-one sales</a> and Sony counted <a href="/news/gta-6-biggest-playstation-launch-39-million-players/">39 million PS5 players</a> in four days.</p>
  <h2>Consoles and controllers</h2>
  <ul>
    <li><b>Console sales</b> were up 38% on the week before: PS5 up 46%, Xbox Series up 75%.</li>
    <li><b>Accessories</b> made £21 million, up 123%. Controllers were up 194% (PS5 controllers up 355%), headsets up 94%, and external SSDs up 30%, their best week of 2026.</li>
  </ul>
  <p>The SSD jump makes sense: GTA VI takes up to 212 GB. If you're short on space, see our <a href="/storage/">storage guide</a>.</p>""",
        sources=[("MCV/DEVELOP: GTA VI sends UK games retail sales soaring 99% to £142m in launch week (NielsenIQ)", "https://mcvuk.com/business-news/industry-news-gta-vi-sends-uk-games-retail-sales-soaring-99-to-142m-in-launch-week/"),
                 ("Games Asylum: GTA VI tops the UK retail chart", "https://www.gamesasylum.com/2026/11/24/gta-vi-tops-the-uk-retail-chart-while-black-friday-deals-push-first-party-ps5-releases/")],
    ),
    dict(
        slug="gta-6-japan-version-censored-cero-z",
        date="2026-11-26",
        title="GTA 6 in Japan is a censored version: no nudity, less blood and fewer languages",
        desc="GTA VI's Japanese release covers up nudity, tones down blood and has fewer language options than the global version. What players in Japan have found, and what stays the same.",
        fig=art.japan_version,
        body="""
  <p>GTA VI is rated CERO Z (18+ only) in Japan, and the Japanese release isn't the same game everyone else is playing. Kotaku and VGC both reported the differences on launch day, based on screenshots, clips and streams from players in Japan and a breakdown by Japanese site GameSpark. Rockstar hadn't announced any regional changes before launch and hasn't commented since.</p>
  <h2>What's different</h2>
  <ul>
    <li><b>No nudity.</b> Jason and Lucia shower in underwear or swimwear, and extra clothing is added to beach and sex scenes. Kotaku says some scenes are cut entirely.</li>
    <li><b>Less blood.</b> There's less of it, it fades faster, and unlike other regions there's no setting to turn it up. VGC, citing GameSpark, says decapitations are removed too.</li>
    <li><b>Fewer languages.</b> According to Kotaku, Japanese copies offer English voices with English or Japanese subtitles. Copies sold outside Japan don't include Japanese subtitles at all.</li>
  </ul>
  <h2>What stays the same</h2>
  <p>VGC describes the changes as cosmetic: the missions, the map and how violent the gameplay is all match the international release.</p>
  <h2>The smaller download was the clue</h2>
  <p>Before launch, Automaton reported that the Japanese download was about <b>1.2 GB smaller</b> (208.7 GB against roughly 209.9 GB on PS5), and that Japan's rating listed violence and crime but not sexual content. Kotaku now says the missing data "turns out to be mostly made up of nudity".</p>
  <h2>If you're buying in Japan</h2>
  <ul>
    <li><b>Japanese boxed copies</b> contain a download code that, according to Kotaku, has to be redeemed within <b>170 days</b>.</li>
    <li><b>Need Japanese text?</b> Going by Kotaku's report, only the Japanese version has Japanese subtitles, so a copy bought abroad won't help.</li>
  </ul>
  <p>For everything else about which version to buy, see <a href="/platforms/">platforms</a> and <a href="/editions/">Standard vs Ultimate</a>.</p>""",
        sources=[("Kotaku: Japanese GTA 6 players can't see nudity, and take showers in their underpants", "https://kotaku.com/gta-6-japan-censored-showers-nudity-blood-violence-rockstar-2000758211"),
                 ("VGC: Japan censors GTA 6's violence and nudity, including Jason in the shower", "https://www.videogameschronicle.com/news/japan-censors-gta-6s-violence-and-nudity-including-jason-in-the-shower/"),
                 ("Automaton: GTA 6's smaller file size in Japan raises concerns about regional censorship", "https://automaton-media.com/en/news/gta-6s-smaller-file-size-and-lack-of-sexual-content-disclaimer-in-japan-raises-concerns-about-possible-regional-censorship/"),
                 ("Cybernews: Censored versions upset GTA 6 fans in Japan", "https://cybernews.com/news/gta6-japan-censorship/")],
    ),
    dict(
        slug="gta-6-digital-foundry-series-x-beats-ps5",
        date="2026-11-25",
        title="Digital Foundry's big GTA 6 console comparison: Xbox Series X runs it better than the standard PS5",
        desc="Digital Foundry put GTA VI on all four consoles side by side. The PS5 Pro is still the best place to play, but the Xbox Series X beats the standard PS5 with fewer frame rate drops. Here's the full ranking.",
        fig=art.console_ranking,
        body="""
  <p>At launch, Digital Foundry's first tests put the standard PS5 and the Xbox Series X <a href="/news/gta-6-xbox-series-x-s-digital-foundry/">roughly level</a>. Its full four-console comparison, published this week, is more decisive: the Series X comes out ahead of the standard PS5. Push Square, TweakTown, GGRecon and Kotaku have all reported the findings.</p>
  <h2>The ranking</h2>
  <ol>
    <li><b>PS5 Pro.</b> Still the best version by some distance. It holds 30 fps almost perfectly, upscales a 1440p image with PSSR, and adds ray-traced shadows the standard PS5 doesn't get (TweakTown).</li>
    <li><b>Xbox Series X.</b> Same 1440p resolution and matching settings to the standard PS5, but with noticeably fewer frame rate drops. It also supports <b>120Hz VRR</b>, which smooths over the small dips that remain.</li>
    <li><b>PS5.</b> Digital Foundry found it "suffers substantially more frequent frame-rate drops than Series X". The drops show up most when driving fast and in crowded scenes such as the airport.</li>
    <li><b>Xbox Series S.</b> Last, as before: 720p upscaled to 1080p, often below 30 fps when driving, down into the teens in heavy fights, plus brief audio cut-outs.</li>
  </ol>
  <p>Digital Foundry's Oliver Mackenzie called the Series X result "a little surprising". His explanation, as TweakTown reports it, is that both consoles use the same settings, and that asks more of the PS5's slightly smaller graphics chip. In the worst moments, GGRecon says both base consoles drop into the mid-to-upper 20s.</p>
  <h2>Does this change anything for you?</h2>
  <ul>
    <li><b>Every version is still capped at 30 fps.</b> There's no 40 or 60 fps mode on any console, including the PS5 Pro.</li>
    <li><b>If you're on Series X,</b> turn on VRR if your TV supports 120Hz. It's the reason small drops are less noticeable there.</li>
    <li><b>If you're on standard PS5,</b> the difference is mostly in fast driving and dense crowds. It's not a reason to buy a second console, but it is the first area to watch if Rockstar patches performance.</li>
  </ul>
  <h2>No performance patch yet</h2>
  <p>A post claiming Rockstar had apologised for stuttering and would patch it on <b>November 25</b> has been going around since November 20. PC Games Hardware and other fact-checks found no such announcement on Rockstar's Newswire or support site, and no patch arrived. The latest update is still <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">01.002.002</a>, which didn't touch performance. Gizmodo also reports that some PS5 players are still getting crashes, including error CE-108255-1, after that patch; Rockstar and Sony haven't commented.</p>
  <p>For the per-console numbers, see <a href="/frame-rate/">is GTA 6 30 or 60 fps?</a></p>""",
        sources=[("Push Square: GTA 6 performs better on Xbox Series X than base PS5", "https://www.pushsquare.com/news/2026/11/gta-6-performs-better-on-xbox-series-x-than-base-ps5-despite-all-of-sonys-marketing"),
                 ("TweakTown: GTA 6 runs better on Xbox Series X than PS5", "https://www.tweaktown.com/news/114880/gta-6-runs-better-on-xbox-series-x-than-ps5-despite-sony-declaring-it-plays-best-on-ps5/index.html"),
                 ("GGRecon: Digital Foundry says GTA 6 runs smoother on Series X than PS5", "https://www.ggrecon.com/articles/gta-6-series-x-vs-ps5-digital-foundry/"),
                 ("Kotaku: GTA 6 runs better on Xbox Series X than PS5", "https://kotaku.com/grand-theft-auto-vi-gta-6-framerates-xbox-series-x-ps5-rockstar-2001000296"),
                 ("PC Games Hardware: Where the rumor of a November 25 GTA 6 update comes from", "https://www.pcgameshardware.de/GTA-6-Spiel-55239/News/GTA-6-Is-a-new-update-to-fix-stuttering-coming-today-1561060/"),
                 ("Gizmodo: GTA VI on PS5 is still crashing consoles even after updates", "https://gizmodo.com/gta-vi-crashing-ps5-2000845327")],
    ),
    dict(
        slug="gta-6-rockstar-explains-no-mission-replay-criminal-profile",
        date="2026-11-25",
        title="Rockstar explains two GTA 6 design choices: why there's no mission replay, and what the Criminal Profile is for",
        desc="GTA VI's story missions can't be replayed, and your Criminal Profile can lock you in as Irredeemable. Two Rockstar leads have now explained why the game works this way.",
        fig=art.design_choices,
        body="""
  <p>Two of GTA VI's biggest changes from GTA V have come up again and again in player complaints and questions this week. Rockstar has now explained the thinking behind both.</p>
  <h2>Why you can't replay missions</h2>
  <p>GTA V let you replay any story mission and chase gold medals. GTA VI doesn't: once a mission is done, it's done. Kotaku asked Rockstar about it, and senior design director <b>Scott Butchard</b> said by email that replays were "looked at early on in development", but that the feature felt at odds with the story as the game came together. On adding it later, he said "we do not currently support it", which isn't a promise either way.</p>
  <p>Replays first arrived in GTA IV's Ballad of Gay Tony and came back in GTA V with medals for optional goals. Kotaku sees GTA VI's missions as closer in spirit to Red Dead Redemption 2's slower, more role-playing style.</p>
  <p><b>What it means for you:</b> manual saves are the only way back to an earlier point, so save before big missions. See <a href="/how-to-save/">how saving works</a> and <a href="/missions/">the missions overview</a>.</p>
  <h2>Why the Criminal Profile exists</h2>
  <p>Rockstar co-founder and development lead <b>Rob Nelson</b> told Eurogamer, in an interview GamesRadar relayed on November 25, that the <a href="/criminal-profile/">Criminal Profile</a> is GTA VI's answer to Red Dead Redemption 2's honour system. His point: in GTA V, people on the street barely reacted unless you pointed a gun at them, leaving you "just sort of this demigod stomping through the world". GTA VI's NPCs notice how you play, and Nelson says having choices other than violence is more fun over a long game.</p>
  <p>That's why going on rampages pushes your rating toward Psycho and, if you keep it up, the permanent <b>Irredeemable</b> rating, which changes how people react to that character. The Brief's summary of the interview gives an example of the other side: threaten someone with a gun and they may simply do what you want, no beating needed.</p>
  <p><b>What it means for you:</b> if you like causing chaos, mix in some calm play before your rating locks. Our <a href="/criminal-profile/">Criminal Profile guide</a> explains each rating and how to check it.</p>""",
        sources=[("Kotaku: GTA 6 ditched mission replay because it felt at odds with the story", "https://kotaku.com/gta-6-ditched-mission-replay-because-it-felt-at-odds-with-the-story-2001000335"),
                 ("GamesRadar+: GTA 6's honor system rewards empathy, Rockstar lead says", "https://www.gamesradar.com/games/grand-theft-auto/gta-6s-honor-system-rewards-empathy-because-being-a-demigod-stomping-through-the-world-is-only-fun-for-so-long-rockstar-lead-says/"),
                 ("The Brief: Grand Theft Auto 6 adds Criminal Profile, a system Rockstar compares to an honour system", "https://www.thebrief.news/en/standard/article/47393/grand-theft-auto-6-adds-criminal-profile-a-system-rockstar-compares-to-an-honour-system")],
    ),
    dict(
        slug="gta-6-mario-luigi-caps-arthur-morgan-hat",
        date="2026-11-25",
        title="GTA 6 hides Mario and Luigi caps in Lummox County, and Arthur Morgan's hat is at a yard sale",
        desc="Two of GTA VI's best hidden extras are things you can wear: a secret block in the hills that drops J and L plumber caps, and a $35 cowboy hat straight out of Red Dead Redemption 2. Here's where to find both.",
        fig=art.hidden_hats,
        body="""
  <p>Not every GTA VI secret is a <a href="/news/gta-6-secret-vice-city-portal-easter-egg/">three-day puzzle</a>. Two of the nicest ones this week are simply hats, and both are easy enough to go and get yourself.</p>
  <h2>The Mario and Luigi caps</h2>
  <p>A player on X, <b>xGarbett</b>, found a Nintendo-style secret in the hills of <b>Lummox County</b> in northern Leonida. Kotaku's Zack Zwiezen then went there and confirmed it works, and TweakTown, Nintendo Life and Beebom have all covered it since. Here's how it works, going by those reports:</p>
  <ul>
    <li><b>Where:</b> a group of ruined brick and stone buildings at the end of a winding road past <b>Mount Kalaga</b> (Beebom places it south of Moreau). Look for a purple tarp in the ruins.</li>
    <li><b>The trigger:</b> there's a bong on the tarp. Use it, then climb the ruins and stand in the plume of smoke rising from one of the columns. An invisible block appears above you.</li>
    <li><b>Hit the block:</b> jump into it from below. A short tune plays and two caps pop out. xGarbett says he couldn't break it by jumping at first and shot it instead, so try that if jumping doesn't work for you.</li>
    <li><b>The reward:</b> a <b>red cap with a "J"</b> for Jason and a <b>green cap with an "L"</b> for Lucia, a clear nod to Mario and Luigi. One outlet's image caption lists different colours, so don't be surprised if yours look slightly different.</li>
  </ul>
  <p>Nobody has said yet whether the caps join your wardrobe for good or only last until you change outfits. We'll update this when that's tested.</p>
  <h2>Arthur Morgan's hat</h2>
  <p>Red Dead Redemption 2 fans should check the yard sales. Gfinity and Beebom report that a <b>yard sale in southern Port Gellhorn</b> during <b>Chapter 2</b> sells a "Genuine Cowboy Hat" for <b>$35</b>, a lookalike of Arthur Morgan's. It's near the couch at the sale. If you buy it early in Chapter 2 only Lucia can wear it, and Jason can too once you're able to switch between them later in the chapter. It's an optional purchase, not part of a mission.</p>
  <h2>More to find</h2>
  <p>For the other secrets found so far, see our round-ups of <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">launch-week easter eggs</a> and <a href="/news/gta-6-cool-dog-missing-persons-simulation-npc/">side secrets</a>, or browse the <a href="/activities/">activities</a> page.</p>""",
        sources=[("TweakTown: GTA 6 has a hidden Mario and Luigi easter egg that lets Jason and Lucia dress like Nintendo's plumbers", "https://www.tweaktown.com/news/114843/gta-6-has-a-hidden-mario-and-luigi-easter-egg-that-lets-jason-and-lucia-dress-like-nintendos-iconic-plumbers/index.html"),
                 ("Nintendo Life: GTA 6 hides an adorable Mario and Luigi easter egg in its massive world", "https://www.nintendolife.com/news/2026/11/random-gta-6-hides-an-adorable-mario-and-luigi-easter-egg-in-its-massive-world"),
                 ("Gfinity: How to find Arthur Morgan's hat in GTA 6", "https://www.gfinityesports.com/article/gta-6-how-to-find-arthur-morgans-hat-red-dead-redemption-2-easter-egg"),
                 ("Beebom: All GTA 6 easter eggs so far", "https://beebom.com/gta-6-easter-eggs/")],
    ),
    dict(
        slug="gta-6-xbox-60fps-glitch-digital-foundry-tested",
        date="2026-11-25",
        title="Digital Foundry tested GTA 6's Xbox '60 fps glitch': it averages about 36 fps and speeds the game up",
        desc="A Quick Resume trick lifts GTA VI's 30 fps cap on Xbox Series X|S. Digital Foundry measured it: 60 fps only when you're flying and looking at the sky, about 36 fps on average, and a game that runs too fast. Here's what that means.",
        fig=art.xbox_glitch,
        body="""
  <p>Earlier this week we mentioned an Xbox glitch that removes GTA VI's 30 fps cap (see <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">our patch notes story</a>). Digital Foundry has now measured it, and the short version is that it isn't the hidden 60 fps mode some clips made it look like.</p>
  <h2>What the glitch is</h2>
  <p>Reddit user <b>Meowwie64</b> found that switching the Xbox's video output between 60Hz and 120Hz while GTA VI is held in <b>Quick Resume</b> (and launching another game in between) brings the game back without its frame rate cap. You need a 120Hz display for it. It works on Series X and Series S.</p>
  <h2>What Digital Foundry measured</h2>
  <ul>
    <li><b>About 36 to 37 fps on average</b> over the first hour of play on Series X, according to GamesRadar's report on the test.</li>
    <li><b>60 fps only in the lightest scenes</b>, such as flying a plane high up with mostly sky in view. Quiet highways sit around 40 to 45 fps (TweakTown).</li>
    <li><b>Barely above 30</b> in busy parts of the city, and into the 30s or lower in gunfights near lots of people (Club386).</li>
    <li><b>Series S</b> reaches about 50 fps in simple scenes but gains little where it matters.</li>
    <li>Controls do feel more responsive: Club386 reports input delay of about 120 ms at 40 fps against 170 to 180 ms at the normal 30 fps cap.</li>
  </ul>
  <h2>The catches</h2>
  <ul>
    <li><b>The game runs faster.</b> Gameplay speed is tied to frame rate, so animations and driving speed up as the frame rate climbs (cutscenes stay normal). That makes driving noticeably harder.</li>
    <li><b>It can backfire.</b> Digital Foundry found that switching back from 120Hz to 60Hz while the game is suspended locked it to <b>15 fps</b>.</li>
    <li><b>It's an unintended glitch.</b> Neither Rockstar nor Microsoft has commented, and it could stop working after an update. It wasn't in the fixes listed for patch 01.002.002.</li>
  </ul>
  <p>Digital Foundry's Richard Leadbetter concluded that the game "should probably be capped at 30fps", and GamesRadar's headline puts it more bluntly: Rockstar isn't keeping anything amazing from you. The bottleneck is the console's processor in busy scenes, which is the same reason there's no 60 fps mode in the first place. For the full picture by console, see <a href="/frame-rate/">is GTA 6 30 or 60 fps?</a></p>""",
        sources=[("GamesRadar+: GTA 6 60fps glitch isn't all it's cracked up to be, tech analysis shows", "https://www.gamesradar.com/games/grand-theft-auto/rockstar-isnt-keeping-anything-amazing-from-you-gta-6-60fps-glitch-isnt-all-its-cracked-up-to-be-tech-analysis-shows/"),
                 ("TweakTown: GTA VI can hit 60 FPS on Xbox Series X thanks to a Quick Resume bug, with a few catches", "https://www.tweaktown.com/news/114842/gta-vi-can-hit-60-fps-on-xbox-series-x-thanks-to-a-quick-resume-bug-though-with-a-few-catches/index.html"),
                 ("Club386: GTA VI at 60fps on console is possible with this trick, but it breaks animation speed", "https://www.club386.com/gta-vi-60fps-console-trick/"),
                 ("Pure Xbox: GTA 6 glitch unlocks the FPS on Xbox Series X|S, but with multiple drawbacks", "https://www.purexbox.com/news/2026/11/gta-6-glitch-unlocks-the-fps-on-xbox-series-xs-but-with-multiple-drawbacks")],
    ),
    dict(
        slug="gta-6-secret-vice-city-portal-easter-egg",
        date="2026-11-24",
        title="GTA 6's biggest secret so far: a power-line puzzle that opens a portal to 2002's Vice City",
        desc="A YouTuber spent three days following power lines across Leonida and found a hidden portal back to a PS2-style Vice City. Here's what's known about the puzzle, how well it's confirmed, and what you get.",
        fig=art.vice_portal,
        body="""
  <p>The <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">launch-week easter eggs</a> were mostly nods to films and TV. This one is different: a full hidden puzzle that ends in a trip back to the 2002 game <i>Grand Theft Auto: Vice City</i>. It was found by the YouTuber <b>Memeio</b>, who posted footage on X on November 23. Kotaku, Gizmodo, Nerdist, GGRecon and Mixed News covered it on November 24, and GGRecon says VGC and PCGamesN reported it too.</p>
  <h2>How well is it confirmed?</h2>
  <p>Every report we read is based on Memeio's own video, and none of the outlets says it has repeated the puzzle itself yet. Rockstar hasn't said anything about it either. The footage is detailed and widely covered, so we're treating it as real, but the exact steps may still change as more players try it. Memeio says it took him three days, and Gizmodo quotes him calling himself "the first person to ever crack this code".</p>
  <h2>How the puzzle works (no full solution yet)</h2>
  <ul>
    <li>It runs across <b>12 substations</b> owned by <b>LPL</b>, Leonida's in-game power company. You follow the power lines between them, all over the map.</li>
    <li>GGRecon says it starts at the <b>Badger radio tower in Key Lento</b>, and that you can't use fast travel or switch characters along the way. Nerdist adds that the substations have to be done in the right order.</li>
    <li>The clues at the substations spell out a cheat code from the original Vice City. GGRecon and Gizmodo give the phrase; we've left it out here so you can work it out yourself.</li>
    <li>When you finish, you get a text message telling you to go to the LPL power station at a set time. GGRecon says the portal opens <b>at night</b> in-game.</li>
  </ul>
  <p>Outlets don't agree on every detail. Nerdist names <b>Turtlehead Beach</b> as the last substation, while GGRecon describes the portal opening at a reactor at a power station. Nobody has published the exact order of the 12 substations from their own testing yet.</p>
  <details class="spoiler">
    <summary><b>What's on the other side</b> (tap to show)</summary>
    <p>A glowing pink portal takes you to a deliberately retro, PS2-looking 1980s Vice City, with a visit to the <b>Malibu Club</b> and a meeting with <b>Kent Paul</b>, the British hanger-on from the 2002 game. GGRecon and Gizmodo say he's voiced by his original actor, Danny Dyer. When you come back to 2026, you keep <b>Tommy Vercetti's Hawaiian shirt and his motorbike</b>. Nerdist also says Kent Paul comes back with you. Mixed News points out that it's a themed scene, not the whole 2002 game running inside GTA VI.</p>
  </details>
  <h2>On our map</h2>
  <p>We're not pinning the substations yet. Once outlets publish tested locations, we'll add them to the <a href="/map/">map</a>. Until then, more things to do are on the <a href="/activities/">activities</a> page.</p>""",
        sources=[("Kotaku: GTA 6 contains a very hidden secret that teleports you back in time to Vice City on the PS2", "https://kotaku.com/gta-6-contains-a-very-hidden-secret-that-teleports-you-back-in-time-to-vice-city-on-the-ps2-2000759500"),
                 ("Gizmodo: Grand Theft Auto VI player discovers portal back to 2002 game GTA Vice City", "https://gizmodo.com/grand-theft-auto-vi-player-discovers-portal-back-to-2002-game-gta-vice-city-2000844721"),
                 ("GGRecon: GTA 6 has a secret portal back to the original Vice City", "https://www.ggrecon.com/articles/gta-6-vice-city-portal-easter-egg/"),
                 ("Nerdist: A secret portal in GTA VI transports you back to the PS2 era", "https://nerdist.com/article/grand-theft-auto-vi-secret-portal-sends-you-to-vice-city-2002/"),
                 ("Mixed News: GTA 6 player finds a hidden Vice City throwback after three days following power lines", "https://mixed-news.com/en/gta-6-hidden-vice-city-easter-egg-memeio-power-lines/")],
    ),
    dict(
        slug="gta-6-panini-trading-cards-december",
        date="2026-11-24",
        title="GTA 6's in-game trading cards are becoming real Panini cards in December",
        desc="Panini and Rockstar Games' official GTA VI Sports Trading Card Collection is up for pre-order at about $250 to $300 a box, with boxes expected on December 18. What's in a box, the rare parallels, and what isn't known yet.",
        fig=art.trading_cards,
        body="""
  <p>The trading cards you find around Leonida are getting a physical version. On November 24, Panini America announced the <b>GTA VI: Sports Trading Card Collection</b>, made with Rockstar Games. It recreates the game's fictional sports stars and teams, and VGC calls it the first officially licensed Grand Theft Auto trading card set. The news came from Panini's blog and social accounts, which tag Rockstar. We haven't seen a separate Rockstar Newswire post.</p>
  <h2>What's in a box</h2>
  <ul>
    <li><b>Four packs of four cards</b>, so 16 cards per box (Panini's product page, via RockstarINTEL and Heavy).</li>
    <li>On average each box has <b>two Rookies, one Retro, one Illustrated and four Special Silvers</b>.</li>
    <li>Colour parallels: <b>Silver, Pink, Teal and Light Blue</b>.</li>
    <li>Numbered Legend parallels: <b>Bronze</b> (49 copies), <b>Silver</b> (25) and <b>Gold</b> (one of one).</li>
    <li>Sample players named so far include Dartanyon Pearson, Carl Kasey and Maleek Rivers.</li>
  </ul>
  <h2>What isn't known yet</h2>
  <p><b>Update, December 6:</b> pre-orders opened on <b>December 4</b> at selected US shops, including GameStop. A hobby box is <b>$299.99 at GameStop</b> and from about $250 elsewhere, and a sealed case of 16 boxes is about $4,000 to $4,800 depending on the shop (Game Rant, Cardlines). Boxes are expected on <b>December 18</b>, though Game Rant says the date could move. You can't order directly from Panini yet, and international shipping depends on the retailer.</p>
  <p>Cardlines says the base set has <b>70 cards</b>, including 12 short-printed Wrestling cards, and adds Dusty Pink to the parallels. The autographs and memorabilia shown on the cards are printed facsimiles, not real signatures, and there's no promise of a numbered card in every box. A full checklist and official pack odds are still to come.</p>
  <h2>The cards in the game</h2>
  <p>In GTA VI, trading cards are one of the collectibles you pick up around the map, and rare ones can be sold at pawn shops. Dexerto reports 480 cards across 18 sets, covering sports stars, comic characters and nightclub dancers. The Panini set covers only the sports side. For other ways to make money from things you find, see our <a href="/fences/">fences guide</a>.</p>""",
        sources=[("VGC: Official GTA 6 trading cards are coming next month", "https://www.videogameschronicle.com/news/official-gta-6-trading-cards-are-coming-next-month/"),
                 ("RockstarINTEL: GTA VI official trading cards announced by Panini", "https://rockstarintel.com/gta-vi-official-trading-cards-announced-by-panini/"),
                 ("Heavy: GTA 6 Panini trading cards, release date, parallels and details", "https://heavy.com/sports/cards/gta-6-panini-trading-cards/"),
                 ("Dexerto: Rockstar is turning GTA 6's in-game trading cards into real collectibles", "https://www.dexerto.com/gta/rockstar-is-turning-gta-6s-in-game-trading-cards-into-real-collectibles-3431102/"),
                 ("Game Rant: GTA 6 trading cards can be pre-ordered now", "https://gamerant.com/gta-6-trading-cards-panini-preorder-price-release/"),
                 ("Cardlines: 2026 Panini Grand Theft Auto VI Trading Card Collection checklist", "https://cardlines.com/2026-panini-grand-theft-auto-vi-trading-card-collection-checklist/")],
    ),
    dict(
        slug="gta-6-biggest-playstation-launch-39-million-players",
        date="2026-11-24",
        title="Sony: GTA 6 is the biggest launch in PlayStation history, with 39 million PS5 players",
        desc="Sony says more than 39 million people played GTA VI on PS5 in its first four days, setting a new PlayStation record for players online at once. Here's what Sony announced, and how it fits with the 44.9 million copy estimate doing the rounds.",
        fig=art.playstation_record,
        body="""
  <p>Sony has put its own numbers on GTA VI's launch. In a PlayStation Blog post on November 23, it called the game "the biggest launch in PlayStation history", ahead of every PlayStation launch across five console generations. The figures cover November 19 to 22 and were reported the next day by MP1st, Beebom and Inven Global.</p>
  <h2>What Sony announced</h2>
  <ul>
    <li><b>More than 39 million unique players</b> on PS5 in those four days.</li>
    <li><b>683 million hours</b> played, which works out at about <b>17.4 hours per player</b>.</li>
    <li>The <b>most players online at the same time</b> in PlayStation history, beating every multiplayer, free-to-play and single-player game. Sony didn't give the peak number.</li>
    <li>The biggest single day for newly connected PS5 consoles since the PS5 came out, leaving aside the end-of-year holidays.</li>
    <li>GTA VI was the <b>first game played on 70%</b> of newly connected PS5s.</li>
  </ul>
  <h2>Players are not copies sold</h2>
  <p>39 million is a count of PS5 accounts that played the game, not of copies sold. One copy can be played on more than one account, and the figure leaves out Xbox completely. Sony and Take-Two haven't given an updated sales total since Take-Two's <a href="/news/gta-6-official-sales-3-79-billion-day-one/">$3.79 billion day-one figure</a> and 32.5 million copies sold before release.</p>
  <h2>The 44.9 million estimate</h2>
  <p>You may also have seen a figure of 44.9 million copies. That comes from Rhys Elliott at the analytics firm Alinea Analytics, as reported by ComicBook and MP1st. Alinea estimates about 33.7 million copies on PS5 and 11.2 million on Xbox Series X|S over the launch weekend. It is an outside estimate built from market data, and neither Rockstar nor Take-Two has confirmed it. Treat it the way we treated <a href="/news/gta-6-sales-19-million-estimate/">Sensor Tower's pre-launch estimate</a>: a useful guide, not an official count.</p>
  <p class="note"><b>Update, November 28:</b> Alinea's Rhys Elliott has raised the estimate to about <b>53 million copies</b> and $4.7 billion after the first week, with roughly 40 million on PS5 and 13 million on Xbox Series X|S. He also estimates that 7 million players have already passed 50 hours. GamesRadar+ notes that 53 million would put GTA VI around 13th on the list of best-selling games ever. This is still an outside estimate that Rockstar and Take-Two haven't confirmed.</p>
  <h2>What it means for you</h2>
  <p>Nothing changes in the game itself. Since GTA VI is single-player, a busy launch doesn't slow your game down, though PlayStation Network did have outages on launch night (see <a href="/news/gta-6-launch-bugs-psn-outages/">our launch bugs report</a>). If you're one of those 17-hour players looking for what to do next, try our <a href="/walkthrough/">mission walkthrough</a> or the <a href="/activities/">activities list</a>.</p>""",
        sources=[("PlayStation Blog: Thank you for making Grand Theft Auto VI the biggest launch in PlayStation history", "https://blog.playstation.com/2026/11/23/thank-you-for-making-grand-theft-auto-vi-the-biggest-launch-in-playstation-history/"),
                 ("MP1st: GTA 6 becomes the biggest launch in PlayStation history with over 39 million unique players", "https://mp1st.com/news/gta-6-biggest-launch-playstation-history"),
                 ("Beebom: GTA 6 becomes biggest launch in PlayStation history with over 39 million players", "https://beebom.com/gta-6-becomes-biggest-launch-in-playstation-history/"),
                 ("Inven Global: GTA 6 marks biggest launch in PlayStation history", "https://www.invenglobal.com/articles/29001/gta-6-marks-biggest-launch-in-playstation-history"),
                 ("ComicBook: New GTA 6 sales report claims the game is rapidly nearing 50 million copies sold", "https://comicbook.com/gaming/news/gta-6-grand-theft-auto-vi-sales-45-million/"),
                 ("GamesRadar+: GTA 6 sales estimates place it above Cyberpunk 2077, The Sims and the first Pokemon games as the 13th best-selling game ever", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-sales-estimates-place-it-above-cyberpunk-2077-the-sims-and-the-first-pokemon-games-as-the-13th-best-selling-game-ever/")],
    ),
    dict(
        slug="gta-6-patch-01-002-002-notes-seven-fixes",
        date="2026-11-23",
        title="GTA 6 patch 01.002.002 notes are out: seven fixes, nothing for performance",
        desc="Rockstar has published notes for GTA VI's first post-launch update. It fixes crashes, autosave, stuck wanted levels, story phone calls and more, but nothing about frame rate or the Xbox Quick Resume glitch.",
        fig=art.patch_notes,
        body="""
  <p>Earlier today we reported that GTA VI's first post-launch update, 01.002.002 on PS5 and 1.0.2.2 on Xbox Series X|S, was rolling out <a href="/news/gta-6-first-patch-01-002-002/">without any patch notes</a>. That's changed. Rockstar has now added the notes to its GTA VI launch updates page on Rockstar Support, dated November 23, and KeenGamer, Apple Scoop and others have reported the same seven fixes in the same order.</p>
  <h2>What the update fixes</h2>
  <p>All seven are listed under "General / Miscellaneous". In our words:</p>
  <ul>
    <li><b>Crashes:</b> several issues that could crash the game are fixed. Rockstar doesn't name any error codes.</li>
    <li><b>Weather:</b> fixed weather that stayed the same for long stretches.</li>
    <li><b>Autosave:</b> fixed the game not autosaving properly.</li>
    <li><b>Phone calls:</b> fixed calls that didn't come through, including ones that move the story on or unlock missions. If your progress stalled waiting for a call, this is the fix to look for.</li>
    <li><b>Wanted level:</b> fixed a bug where you couldn't lose the police.</li>
    <li><b>Gym:</b> fixed the deadlift bar not being usable.</li>
    <li><b>Loot bags:</b> fixed partners not handing over bags, which stopped you selling them to a fence.</li>
  </ul>
  <h2>What it doesn't mention</h2>
  <p>As KeenGamer and Game News Plus point out, the notes list no performance, frame rate or graphics changes. That means nothing about:</p>
  <ul>
    <li><b>The Xbox Quick Resume trick.</b> Pure Xbox and GamesRadar reported a glitch where switching display modes and using Quick Resume lifts the 30 fps cap on Xbox Series X|S, but ties game speed to frame rate, so everything runs too fast. Rockstar hasn't said whether it will stay or go. <i>Update, November 25:</i> Digital Foundry has tested it; see <a href="/news/gta-6-xbox-60fps-glitch-digital-foundry-tested/">what it found</a>.</li>
    <li><b>PS5 error CE-108255-1.</b> Some players say the update stops it, but the notes don't name it, so treat that as unconfirmed.</li>
    <li><b>The accidental first-person camera</b> and the heavy screen vignetting some players have complained about. Neither is in the notes.</li>
  </ul>
  <p>There's still no 60 fps mode on any console, and Rockstar hasn't announced one. See <a href="/frame-rate/">our frame rate page</a> for the tested numbers.</p>
  <h2>How to get it</h2>
  <p>The PS5 version goes out in waves, so it can take up to about six hours to reach everyone. If you don't have it yet, highlight GTA VI on the home screen, press Options and choose Check for Update. Reported sizes are about 604 MB on PS5 and 1.6 GB on Xbox. For the rest of the launch problems players are reporting, see <a href="/news/gta-6-launch-bugs-psn-outages/">our launch bugs report</a>.</p>""",
        sources=[("Rockstar Support: Grand Theft Auto VI launch updates (PS5, Xbox Series X|S)", "https://support.rockstargames.com/articles/sN5pEdFYZdlvijKXd6xpJ/grand-theft-auto-vi-launch-updates-ps5-xbox-series-x-or-s"),
                 ("KeenGamer: GTA 6 gets new update on PS5 and Xbox, full patch notes revealed", "https://www.keengamer.com/articles/news/gta-6-gets-new-update-on-ps5-and-xbox-full-patch-notes-revealed/"),
                 ("Apple Scoop: GTA 6 update 01.002.002 patch notes, size and known issues", "https://applescoop.org/story/gta-6-update-01-002-002-patch-notes-download-size-ps5-xbox"),
                 ("Game News Plus: Rockstar confirms 7 fixes in GTA 6 update 01.002.002", "https://gamenewsplus.net/news/gta-6-update-01-002-002-patch-notes-rockstar-confirms-7-fixes-40140/"),
                 ("Make Tech Easier: GTA 6 Xbox Quick Resume glitch hits 60fps, but runs gameplay at double speed", "https://maketecheasier.com/gta-6-quick-resume-framerate-glitch/"),
                 ("Pure Xbox: GTA 6 glitch unlocks the FPS on Xbox Series X|S, but with drawbacks", "https://www.purexbox.com/news/2026/11/gta-6-glitch-unlocks-the-fps-on-xbox-series-xs-but-with-multiple-drawbacks")],
    ),
    dict(
        slug="gta-6-cool-dog-missing-persons-simulation-npc",
        date="2026-11-23",
        title="GTA 6 side secrets: a jet ski dog, a missing persons case and an NPC who thinks he's in a game",
        desc="Three GTA VI side secrets picked up by outlets this weekend: how to meet Cool Dog at sea, where to start the Missing Persons case in Port Gellhorn, and the Belville garage covered in simulation theories.",
        fig=art.side_secrets,
        body="""
  <p>Launch week's <a href="/news/gta-6-easter-eggs-fast-furious-dexter/">first batch of easter eggs</a> was mostly references to films and TV. The newest finds are things you can actually go and do. GamesRadar has tested the first two, and the third comes from a player post that VICE picked up.</p>
  <h2>Cool Dog, the jet ski rescue</h2>
  <p>Get stranded far out at sea, away from the coast and other boats, and you may be picked up by a dog on a jet ski. GamesRadar says the game calls him <b>Cool Dog</b>, and its writer found him by drifting out from <b>Leonida Bay</b>. Players report meeting him in other places too.</p>
  <ul>
    <li>Wait. It can take several minutes. You'll hear barking, then music as he arrives.</li>
    <li>Press <b>Triangle / Y</b> to climb on. Holding <b>L2 / LT</b> lets you try to talk to him, though he doesn't say much.</li>
    <li>He takes you to a beach where other dogs live. You can play fetch with a mini football and throw discs.</li>
    <li>When you're done, Cool Dog knocks some branches off a boat and uncovers a wallet with over $1,200 in it, according to GamesRadar.</li>
  </ul>
  <h2>Missing Persons in Port Gellhorn</h2>
  <p>This is a proper side case with three bodies to find, and GamesRadar has played it through. It opens in Chapter 2. Start at the reception of the <b>Starlet Motel</b> in Port Gellhorn, where there are three missing person posters, then look for a dome-shaped warehouse north-east of Moses' garage. Don't use the shutter. Crawl in through a gap on the north-east side, go through the trophy room, and check the three lockers for photos of the missing people.</p>
  <ul>
    <li><b>Susanne Keeble:</b> in the trunk of a pink car with the plate PRTTYGRL, in the junkyard behind the Port Gellhorn Pay 'N' Spray.</li>
    <li><b>Patrick Murray:</b> under the floor of an abandoned trailer in the trailer park north of the water tower in north-east Port Gellhorn. A dog barks at the door.</li>
    <li><b>Donald Miller:</b> in a sunken car in a lake by a tree stump, on the border of Port Gellhorn and Wild Hog Point, south-west of town.</li>
  </ul>
  <p>Report each one to the Kelly County Missing Persons Tip Line. GamesRadar's call back only came later, at night, after it had played on to the Chapter 2 mission Breakfast Run.</p>
  <details class="spoiler">
    <summary><b>How the case ends</b> (tap to show)</summary>
    <p>The tip line caller asks you to meet at the warehouse. GamesRadar says the killer is <b>Alvan West</b>. If you go alone, he drugs and kidnaps you, and your partner has to rescue you from an old mine near the Kalaga Reservoir in Mount Kalaga National Park, then chase him down. If Jason and Lucia go together, you face him together instead. There's no cash reward, but it improves Jason and Lucia's relationship.</p>
  </details>
  <h2>The man who thinks he's in a simulation</h2>
  <p>VICE reports a house in <b>Belville</b>, a small town near Lake Leonida, whose garage is covered in a corkboard with red string and notes such as "IT'S A SIMULATION" and "WHO IS L, WHO IS J?". Brochures suggest the owner wants to buy a boat and sail past Leonida's edge, which VICE links to Cool Dog. This comes from a player's post on X that VICE relayed. VICE gives no exact address, and we haven't checked it ourselves.</p>
  <h2>On our map</h2>
  <p>We're not adding pins for these yet. The Missing Persons spots are the best documented, and we'll add them once a second source confirms the exact positions. For the full list of things to do, see <a href="/activities/">activities</a>.</p>""",
        sources=[("GamesRadar+: How to find Jet Ski Dog in GTA 6 and get rescued at sea", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-jet-ski-dog/"),
                 ("GamesRadar+: All GTA 6 missing persons locations and how to find the serial killer", "https://www.gamesradar.com/games/grand-theft-auto/all-gta-6-missing-persons-locations-and-how-to-find-the-serial-killer/"),
                 ("VICE: There's an NPC in GTA 6 who knows he's in a video game", "https://www.vice.com/en/article/theres-an-npc-in-gta-6-who-knows-hes-in-a-video-game-heres-how-to-find-his-house/")],
    ),
    dict(
        slug="gta-6-first-patch-01-002-002",
        date="2026-11-23",
        title="GTA 6's first post-launch patch is out: update 01.002.002, with no patch notes yet",
        desc="Rockstar has started rolling out GTA VI's first update since launch on PS5 and Xbox Series X|S. Here's the version, the download size, how the staged rollout works and what we know about what it fixes (not much).",
        fig=art.first_patch,
        body="""
  <p class="note"><b>Update, November 23:</b> Rockstar has now published patch notes for this update. It lists seven fixes and no performance changes. <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">Read the full list.</a></p>
  <p>Four days after launch, GTA VI has its first post-launch update. It started rolling out on November 23 on PS5 and Xbox Series X|S, according to VICE, Geo News and LibertyCity. It's the third update overall, after the two pre-launch patches on November 13 and 16.</p>
  <h2>The basics</h2>
  <ul>
    <li><b>Version:</b> 01.002.002 on PS5. VICE and LibertyCity report the Xbox version as 1.0.2.2.</li>
    <li><b>Download size:</b> about 604 MB on PS5 and about 1.6 GB on Xbox Series X|S, as reported by VICE and LibertyCity. Geo notes it isn't clear whether the sizes are the same in every region.</li>
    <li><b>Platforms:</b> PS5 and Xbox Series X|S. There's still no PC version, so there's no PC patch either.</li>
  </ul>
  <h2>Why you might not have it yet</h2>
  <p>On PS5 the update is going out in waves, not to everyone at once. All three outlets describe the same schedule: about a third of players first, about two thirds roughly three hours later, and everyone about six hours after the start. The outlets think this is to spread the load on PlayStation and Xbox servers, but Rockstar hasn't said why. Reports disagree on whether Xbox is also staged: VICE says only PS5 is, while Geo says both are.</p>
  <p>If it hasn't arrived on PS5, LibertyCity suggests checking by hand: highlight GTA VI on the home screen, press Options and choose Check for Update.</p>
  <h2>What does it fix?</h2>
  <p>We don't know, and neither does anyone outside Rockstar. As VICE put it, Rockstar "hasn't released patch notes" for this update, and it published none for the two pre-launch patches either. Rockstar Support (support.rockstargames.com) is where official notes would appear.</p>
  <p>Geo lists launch-week problems the patch might target, including an Xbox Quick Resume glitch that reportedly unlocks the frame rate but speeds up the whole game, PS5 crash error CE-108255-1, HDR calibration problems and the accidental first-person camera. That's Geo's guess, not a confirmed changelog, so don't assume any of these are fixed until Rockstar says so or players test it. For the bugs reported so far and what to do about them, see <a href="/news/gta-6-launch-bugs-psn-outages/">our launch bugs report</a>.</p>
  <h2>Should you install it?</h2>
  <p>Yes. GTA VI is single-player and you'll need the latest version for future updates anyway. If you're mid-mission, finish it or reach a save point first, since the game has to close to apply the update. Rockstar has since published the notes: <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">here's what it fixes</a>.</p>""",
        sources=[("VICE: GTA 6 patch update 01.002.002 is live on PS5 and Xbox Series X", "https://www.vice.com/en/article/gta-6-update-01-002-002-patch-notes/"),
                 ("Geo News: GTA 6 update patch size revealed, 603 MB on PS5, 1.60 GB on Xbox", "https://www.geo.tv/latest/692298-gta-6-update-patch-size-revealed-603-mb-on-ps5-160-gb-on-xbox"),
                 ("LibertyCity: Rockstar releases first post-launch GTA 6 patch", "https://libertycity.net/news/gta-6/10649-rockstar-releases-first-post-launch-gta.html")],
    ),
    dict(
        slug="gta-6-easter-eggs-fast-furious-dexter",
        date="2026-11-23",
        title="GTA 6 easter eggs found so far: a Fast & Furious car, Dexter's flat and a literal egg",
        desc="Players have spent launch week hunting Leonida for secrets. Here are the GTA VI easter eggs outlets have picked up, what's confirmed, and a first-person camera trick Rockstar didn't add on purpose.",
        fig=art.easter_eggs,
        body="""
  <p>It took players less than a day to start finding Rockstar's in-jokes in Leonida. Most of what's circulating comes from clips on X and Reddit, so we've only listed the finds that outlets have reported, and we say how solid each one is. Rockstar hasn't commented on any of them.</p>
  <h2>Brian O'Conner's 1995 Eclipse</h2>
  <p>The best-supported find so far. GamesRadar and BGR both report that a green 1995 Mitsubishi Eclipse in the style of Paul Walker's car from the first Fast and Furious film sits in a garage on <b>Vespucci Island</b>. BGR, citing Vice, places it in a garage attached to a white house near the middle of the island. GamesRadar says you have to break into the garage to take it, and that it's in every version of the game. The in-game badge isn't Mitsubishi, since GTA uses its own brand names, and we haven't seen a reliable report of what the game calls it.</p>
  <h2>A Dexter-style apartment</h2>
  <p>GamesRadar reports an apartment complex on <b>Washington Island</b> in Vice Beach that recreates Dexter Morgan's home from the TV series, down to a boat called "Slice of Life" and tools on the roof. This one comes from a GamesRadar video and player posts, so treat the exact details as reported rather than tested by us.</p>
  <h2>The egg on the tower</h2>
  <p>IBTimes UK picked up a player video from November 18 showing a bird's nest full of coloured eggs at the top of a communications tower, reached after a climb of about seven minutes. Throw an egg and the game cuts to a short scene of it hitting a car windscreen below. The tower's location hasn't been pinned down, and IBTimes is clear that this is still a player report, not a documented feature.</p>
  <h2>Two nods to George R.R. Martin</h2>
  <p>GamesRadar reports two Game of Thrones jokes that players posted on X. A book on Jason's bedside table, "The Battle for Zantoroth" by "T.D.D. Ewell", has a cover in the style of Martin's novels. And a news ticker reports a man who died after drinking gas to "become a dragon", which GamesRadar links to a death in the Dunk and Egg stories. Both come from player posts that GamesRadar relayed, so they're reported, not tested by us.</p>
  <h2>Comics and films</h2>
  <ul>
    <li><b>RX Men:</b> Reddit players spotted a comic called RX Men, with a Magneto-like villain called Dr. Placebo. GamesRadar reported it.</li>
    <li><b>Hulk:</b> GamesRadar says a side quest about strawberries ends with a character turning into something very Hulk-like.</li>
  </ul>
  <details class="spoiler">
    <summary><b>Film nods in later story missions</b> (tap to show)</summary>
    <p>GamesRadar's writer compares some later missions to the heist and siege set pieces of Heat and Die Hard. That's the writer's own comparison, not something Rockstar has said.</p>
  </details>
  <h2>A first-person camera, by accident</h2>
  <p>GTA VI has no first-person mode. GamesRadar reports a glitch that gives you one anyway: press the camera view button repeatedly while putting the phone away. It works better than you'd expect, with some visual glitches, but the only way back to the normal camera is to reload a save. <i>Update, November 30:</i> update 01.003.000 removed this glitch (<a href="/news/gta-6-update-01-003-000-first-person-glitch-removed-stash-glitch-survives/">details</a>). <i>Update, December 2:</i> players have already found a new garage method (<a href="/news/gta-6-update-01-003-000-first-person-glitch-removed-stash-glitch-survives/">how it works</a>). GamesRadar also points out that GTA V only got its first-person mode in a later re-release, so a proper one could come later. Rockstar hasn't announced one.</p>
  <h2>Found one?</h2>
  <p>We'll add easter eggs to <a href="/map/">our map</a> once their locations are confirmed by more than one source. For now, the Eclipse garage is the only find with a location backed up by more than one outlet.</p>""",
        sources=[("GamesRadar+: GTA 6 is a movie and TV goldmine, from Fast and Furious cars to Dexter's apartment", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-is-a-movie-and-tv-goldmine-as-players-discover-everything-from-fast-and-furious-cars-to-dexters-apartment/"),
                 ("BGR: GTA 6 has a hidden Fast and Furious easter egg", "https://www.bgr.com/2322463/gta-6-hidden-fast-and-furious-paul-walker-car/"),
                 ("IBTimes UK: GTA 6 easter egg is literally an egg", "https://www.ibtimes.co.uk/gta-6-player-discovers-literal-easter-egg-leonida-1833342"),
                 ("GamesRadar+: GTA 6 features two shoutouts to George R.R. Martin", "https://www.gamesradar.com/entertainment/fantasy-shows/we-got-gta-6-before-winds-of-winter-and-now-the-game-features-two-shoutouts-to-game-of-thrones-creator-george-r-r-martin/"),
                 ("GamesRadar+: GTA 6 glitch adds the first-person mode that Rockstar skipped","https://www.gamesradar.com/games/grand-theft-auto/gta-6-glitch-adds-the-first-person-mode-that-rockstar-skipped/")],
    ),
    dict(
        slug="gta-6-rockstar-developer-notes-play-without-guides",
        date="2026-11-23",
        title="Rockstar's GTA 6 developer notes: 1,000 NPC routines, months on one door, and a plea to skip the guides",
        desc="Rockstar gave press a packet of notes from more than 20 GTA VI developers. The highlights, including its design chief asking players to stop chasing completion percentages.",
        fig=art.dev_notes,
        body="""
  <p>Alongside review copies, Rockstar sent press a set of notes in which named developers explain how GTA VI was made. InvenGlobal published a long summary on November 18, and Kotaku wrote about one part of it on November 21. These are Rockstar's own words, so this is about as official as behind-the-scenes detail gets.</p>
  <h2>"Stop thinking in tasks"</h2>
  <p>According to Kotaku, Stephen Donkin, Rockstar's vice president of design, says the team hopes players drop the habit of working through tasks, completion percentages and online guides, and instead "let the game unfold in front of them". Senior design director Ghyan Koehne talks about wanting players to feel a sense of wonder.</p>
  <p>Yes, we see the irony of reporting that on a guide site. We agree with the spirit of it: on a first playthrough, wander off and don't worry about 100%. Our <a href="/walkthrough/">walkthrough</a> and <a href="/collectibles/">collectibles</a> pages will be here when you're stuck or want to clean up later.</p>
  <h2>Other highlights</h2>
  <ul>
    <li><b>Background life:</b> the team made about 1,000 sets of activity animations for the routines of people in the world.</li>
    <li><b>Small things take time:</b> gameplay animation director Mike Jones says the moment Lucia pushes a door open with her hip took months to get right.</li>
    <li><b>Location scouting:</b> John Macpherson, lead director of world and population design, describes the team scouting real Florida locations.</li>
    <li><b>The look of the UI:</b> the classic Pricedown font stays, and the phone is now held in the character's hand rather than floating on screen.</li>
    <li><b>Music:</b> Rockstar's music team describes 1980s Miami influences for the regions of Leonida and a collaboration with French electronic duo Justice.</li>
    <li><b>Cars:</b> physics technology director Ben Lyons says team members raced in the 24 Hours of Nürburgring after GTA V and took a class win.</li>
    <li><b>Sound:</b> the audio team recorded in an anechoic chamber to get speakers and other sounds right.</li>
  </ul>
  <p>The notes also include a foreword from Rockstar founder Sam Houser. Neither summary says anything about a PC version or an online mode, which Rockstar still hasn't announced.</p>""",
        sources=[("Kotaku: Rockstar dev tells GTA 6 players to stop thinking in tasks, completion percentages and online guides", "https://kotaku.com/rockstar-dev-tells-gta-6-players-to-stop-thinking-in-tasks-completion-percentages-online-guides-2000759151"),
                 ("InvenGlobal: GTA 6 developers share insights on the creation of Vice City", "https://www.invenglobal.com/articles/28826/gta-6-developers-share-insights-on-the-creation-of-vice-city")],
    ),
    dict(
        slug="gta-6-official-sales-3-79-billion-day-one",
        date="2026-11-22",
        title="GTA 6 made $3.79 billion on day one, Take-Two confirms",
        desc="Take-Two's first official GTA VI numbers: $3.79 billion in day-one retail sales and 32.5 million copies sold before release, both records. Here's what the figures do and don't include.",
        fig=art.sales_official,
        body="""
  <p class="note"><b>Update, November 26:</b> NielsenIQ says boxed GTA VI copies made £32 million in the UK in launch week, as total UK games retail spending doubled. <a href="/news/gta-6-uk-launch-week-retail-142-million/">See the UK figures.</a></p>
  <p class="note"><b>Update, November 24:</b> Sony says more than 39 million people played GTA VI on PS5 in its first four days, the biggest launch in PlayStation history. <a href="/news/gta-6-biggest-playstation-launch-39-million-players/">Read what Sony announced.</a></p>
  <p>We now have official numbers. On November 20, Take-Two said GTA VI brought in <b>$3.79 billion in retail sales</b> on its first day and sold <b>32.5 million copies before release</b>. The company calls the first figure a record for any entertainment launch, films included.</p>
  <h2>What Take-Two announced</h2>
  <ul>
    <li><b>$3.79 billion</b> in day-one retail sales worldwide, based on company estimates up to the end of November 19.</li>
    <li><b>32.5 million copies</b> sold before launch, which Take-Two says is a record on any platform.</li>
    <li>The game is on sale through the PlayStation Store, the Microsoft Store, the Rockstar Games Store and shops. The announcement says nothing about a PC version or an online mode.</li>
  </ul>
  <h2>What the numbers mean</h2>
  <p>The $3.79 billion is money spent by players at retail. It isn't Take-Two's revenue, since stores and platform holders take their cut. It's also the company's own estimate, not an audited result. The Hollywood Reporter, as cited by Make Tech Easier, says the total includes pre-orders. Take-Two didn't say how much came from digital and how much from boxed copies.</p>
  <h2>How it compares</h2>
  <p>In 2013, Take-Two said GTA V sold more than $800 million on its first day. That makes the GTA VI figure about five times bigger. Earlier this week we reported <a href="/news/gta-6-sales-19-million-estimate/">Sensor Tower's estimate</a> of about 19 million copies by launch morning. Take-Two's 32.5 million is well above that. That estimate was made before launch day ended and was built from market data rather than Take-Two's own sales records, so the two numbers measure different things.</p>
  <h2>What's next</h2>
  <p>Take-Two hasn't said when it will share an updated total, and Rockstar still hasn't announced a PC version, an online mode or the first post-launch patch. We'll report those when they're official. For what's in the game right now, see our <a href="/walkthrough/">mission walkthrough</a>.</p>""",
        sources=[("Take-Two Interactive: Grand Theft Auto VI shatters entertainment box office records with $3.79 billion in day one retail sales", "https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records"),
                 ("ABC News: GTA 6 breaks entertainment box office records with $3.79B in 1st-day sales", "https://abcnews.com/GMA/Culture/grand-theft-auto-vi-breaks-1st-day-sales-record/story?id=138328412"),
                 ("Make Tech Easier: GTA 6 made $3.79 billion on its first day", "https://maketecheasier.com/gta-6-day-one-sales-record/")],
    ),
    dict(
        slug="gta-6-launch-bugs-psn-outages",
        date="2026-11-21",
        title="GTA 6 launch bugs: what players are hitting, and why there's no patch yet",
        desc="Clipping, falls through the map, cars flying off and a couple of PSN outages. Here's what's actually been reported in GTA VI's first days, what's confirmed and what to do if it happens to you.",
        fig=art.launch_bugs,
        body="""
  <p>A 99 Metascore doesn't mean a bug-free game. Since GTA VI unlocked on November 18 and 19, clips of it misbehaving have spread across X and Reddit. Some outlets have compared it to Cyberpunk 2077's launch, but the reports so far are mostly the odd, funny kind rather than anything that stops large numbers of people playing. Here's what we can stand behind.</p>
  <h2>What players are seeing</h2>
  <p>These come from player and streamer clips that several outlets picked up. None has been confirmed by Rockstar, and nobody knows how common each one is.</p>
  <ul>
    <li><b>Clipping:</b> Jason and police officers passing through walls and objects during arrests and shootouts.</li>
    <li><b>Falling through the world:</b> Lucia dropping through the ground during a mission, and a reported phone glitch that sends Jason through the map until you restart.</li>
    <li><b>Physics:</b> cars and even a truck launched into the air after crashes, and a boat behaving strangely near a bridge.</li>
    <li><b>Pop-in:</b> a ship appearing late on a bridge, a plane passing through buildings and textures loading slowly in the opening.</li>
    <li><b>NPCs:</b> pedestrians walking into walls, and people on a boat ignoring a speedboat ramming them.</li>
  </ul>
  <h2>The more serious reports</h2>
  <p>Latin Times rounded up player complaints of crashes during the prologue, screen freezes, audio static and a softlock that stops progress in an early Lucia mission. These are individual reports, not a confirmed widespread problem, and Rockstar hasn't acknowledged them.</p>
  <details class="spoiler">
    <summary><b>One bug report mentions a prologue moment</b> (tap to show)</summary>
    <p>Beebom's bug tracker lists clips of Lucia falling through the map right after the police taser her in the opening flashback.</p>
  </details>
  <h2>PlayStation Network went down twice</h2>
  <p>This part is confirmed. Sony's PSN status page acknowledged a sign-in outage on November 18, as the game unlocked around the world, and a shorter disruption of about 24 minutes to gaming and social services from around 9:34pm Pacific on November 19. Sony didn't give a cause, and it never said GTA VI was to blame. GTA VI is single-player, so the outage mostly mattered for downloads, store access and signing in.</p>
  <h2>Is there a patch?</h2>
  <p class="note"><b>Update, November 23:</b> the first post-launch update, 01.002.002, is now rolling out on PS5 and Xbox Series X|S, and Rockstar has published its notes: seven fixes, including crashes, autosave, story phone calls and wanted levels you couldn't lose. <a href="/news/gta-6-patch-01-002-002-notes-seven-fixes/">See the full list.</a></p>
  <p>As of November 21, not yet. GTA VI got two updates before launch, version 01.002.000 on November 13 and 01.002.001 on November 16, and Rockstar published no patch notes for either. Up to November 19, outlets said Rockstar had not commented on any of the launch bugs, and we haven't found a fix announcement since. We'll report the first post-launch update and what it fixes as soon as it's out.</p>
  <h2>What to do if you hit one</h2>
  <ul>
    <li><b>Stuck in a mission:</b> retry from the last checkpoint first. If that doesn't clear it, close the game fully and reopen it.</li>
    <li><b>Fell through the map:</b> players say a restart puts you back on solid ground.</li>
    <li><b>Crashes:</b> check that you have the latest game version and console system software, and that your console has space around it so it doesn't overheat.</li>
    <li><b>Report it:</b> Rockstar Support takes bug reports, and a video helps.</li>
  </ul>
  <p>Performance is a separate question from bugs. For tested frame rates on every console, see <a href="/frame-rate/">our frame rate guide</a>.</p>""",
        sources=[("PC Guide: GTA 6 bugs draw comparisons to Cyberpunk 2077, but it's far from the same thing", "https://www.pcguide.com/news/gta-6-bugs-draw-comparisons-to-cyberpunk-2077s-messy-launch-but-its-far-from-the-same-thing/"),
                 ("Latin Times: GTA 6 Metacritic record, launch bugs and PSN outage", "https://www.latintimes.com/gta-6-metacritic-record-launch-bugs-psn-outage-601565"),
                 ("Gulf News: GTA 6 glitches go viral", "https://gulfnews.com/technology/gaming/gta-6-glitches-go-viral-flying-cars-disappearing-characters-and-police-encounter-issues-spark-cyberpunk-2077-comparisons-1.500752989"),
                 ("Beebom: GTA 6 bugs tracker", "https://beebom.com/gta-6-bugs-tracker/"),
                 ("Beebom: GTA 6 patch notes and updates tracker", "https://beebom.com/gta-6-patch-notes-updates-tracker/")],
    ),
    dict(
        slug="gta-6-sales-19-million-estimate",
        date="2026-11-19",
        title="GTA 6 sold an estimated 19 million copies by launch morning, but there's no official number yet",
        desc="Market data firm Sensor Tower puts GTA VI at about 19.1 million copies and $1.84 billion by the morning of November 19. Take-Two has not shared figures.",
        fig=art.sales_estimate,
        body="""
  <p class="note"><b>Update, November 22:</b> Take-Two has now released official figures: $3.79 billion in day-one retail sales and 32.5 million copies sold before release. <a href="/news/gta-6-official-sales-3-79-billion-day-one/">Read our report on the official numbers.</a></p>
  <p>The first sales number for GTA VI is out, and it is not from Rockstar. Market data firm Sensor Tower estimates the game had sold about <b>19.1 million copies</b>, worth about <b>$1.84 billion</b>, by the morning of launch day. Reuters reported the figure first.</p>
  <h2>What the estimate says</h2>
  <ul>
    <li><b>About 19.1 million copies</b> sold by the morning of November 19, counting pre-orders.</li>
    <li><b>About $1.84 billion</b> in revenue, more than $1.5 billion of it from pre-orders, according to 80 Level's summary.</li>
    <li><b>Roughly three in four copies were on PlayStation</b>, the rest on Xbox.</li>
  </ul>
  <h2>Is it official?</h2>
  <p>No. Sensor Tower estimates sales from store and market data, and Take-Two and Rockstar have not released a number. Take-Two has only said that pre-orders were tracking far above its expectations. Its CEO, Strauss Zelnick, said on an earnings call earlier in November, "we still aren't ready to declare victory." Some reports suggest official figures could come within days, but Take-Two has not given a date.</p>
  <h2>How it compares with GTA V</h2>
  <p>GTA V sold 11.21 million copies and made $815.7 million in its first 24 hours in September 2013, a Guinness world record at the time. The GTA VI estimate is already well above that, but the two numbers are not measured the same way: GTA V's covers a full day of sales, while GTA VI's is mostly pre-orders counted before most of the world could play.</p>
  <h2>Why it matters</h2>
  <p>If the estimate is close, GTA VI already had the biggest launch on record before most countries had even reached their unlock time. Take-Two has since shared its own numbers (<a href="/news/gta-6-official-sales-3-79-billion-day-one/">see the update above</a>). Still deciding on a console? See <a href="/platforms/">which consoles run GTA VI</a>.</p>""",
        sources=[("Men's Journal: GTA 6 sold an estimated 19 million copies by launch day", "https://www.mensjournal.com/news/gta-6-sales-19-million-copies-gta-v-record"),
                 ("80 Level: Report says GTA 6 generated nearly $2B in sales by launch day", "https://80.lv/articles/report-gta-6-generated-nearly-usd2b-in-sales-by-launch-day")],
    ),
    dict(
        slug="gta-6-trophy-list-platinum-100-percent",
        date="2026-11-19",
        title="GTA 6 trophy list: 55 trophies, and the platinum needs 100% completion",
        desc="GTA VI has 55 trophies and achievements, all single-player, worth 1,000 Gamerscore. The platinum needs 100% completion, which guides put at about 200 hours.",
        fig=art.trophies,
        body="""
  <p>Trophy hunters, clear your calendar. GTA VI's full list of trophies and achievements is now public on PS5 and Xbox, and the platinum asks for everything.</p>
  <h2>The list at a glance</h2>
  <ul>
    <li><b>55 in total:</b> 1 platinum, 2 gold, 6 silver and 46 bronze on PS5. On Xbox the same list is worth 1,000 Gamerscore.</li>
    <li><b>All single-player.</b> There are no online trophies, since GTA VI has no online mode at launch.</li>
    <li><b>About half are hidden.</b> GTABase counts 28 secret entries. GamesRadar+ warns that some of their names give away mild story spoilers, so we're not listing them here.</li>
    <li><b>The platinum needs 100% completion.</b> The trophy for reaching 100% is itself one of the two golds. Push Square's verdict: "Strap in for the long haul."</li>
  </ul>
  <h2>What counts toward 100%</h2>
  <p>GTABase's breakdown is the most detailed so far. Some things must be done in full, others only in part:</p>
  <ul>
    <li><b>All of them:</b> robberies (including the bank vaults), underwater discoveries, a gold medal at every shooting-range challenge, and every drone race.</li>
    <li><b>Most of them:</b> scanning 200 of the vehicles, studying 100 of the animals, a set number of optional missions, stunts and challenges.</li>
  </ul>
  <h2>Side trophies worth knowing about</h2>
  <ul>
    <li><b>Master of None:</b> try each of the 9 activity types once.</li>
    <li><b>Top Fun:</b> win a drone race at all 14 locations.</li>
    <li><b>Positive Mental Attitude:</b> meditate at all 18 spots. GTABase says one of them may be missable early in the story, but hasn't confirmed it.</li>
    <li><b>Whip It Good:</b> discover 100 vehicles.</li>
    <li><b>Cunning Stunts:</b> complete 250 stunts.</li>
    <li><b>Maximum Withdrawal:</b> rob five bank vaults and get away.</li>
    <li><b>Stick Fiddler:</b> beat an arcade game.</li>
  </ul>
  <h2>How long will it take?</h2>
  <p>GTABase estimates about 200 hours for the platinum, in line with Red Bull Gaming's early guess of more than 200 hours for 100%. One more warning: <a href="/news/gta-6-cheats-confirmed-how-to-unlock/">using a cheat</a> turns trophies off for that session. We've added the completion counts to our <a href="/collectibles/">collectibles page</a>, and the <a href="/story-length/">story length guide</a> has the main-story estimates.</p>""",
        sources=[("Push Square: GTA 6 PS5 trophies revealed, 100% completion needed for the platinum", "https://www.pushsquare.com/news/2026/11/gta-6-ps5-trophies-revealed-100percent-completion-needed-for-the-platinum"),
                 ("GamesRadar+: Complete GTA 6 trophy and achievement list", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-trophy-achievement-list/"),
                 ("GTABase: GTA 6 trophy guide and achievements list", "https://www.gtabase.com/articles/gta-6/gta-6-achievements-trophies-list-ps5-xbox-series")],
    ),
    dict(
        slug="gta-6-cheats-confirmed-how-to-unlock",
        date="2026-11-19",
        title="GTA 6 does have cheats: 61 of them, and you have to beat the story first",
        desc="GTA VI's cheats are entered on the phone with a D-pad code, unlock after the main story, and turn off trophies and saving. The 11 codes two guides agree on so far.",
        fig=art.cheats_real,
        body="""
  <p>Good news for anyone who spent launch week typing GTA V codes into the wrong game: GTA VI does have cheats. Bad news for anyone hoping to spawn a tank on day one: you have to finish the main story before any of them work.</p>
  <p>Guides from GamesRadar+ and Red Bull Gaming, both updated since the game unlocked, agree on how the system works. Rockstar itself has not published a list.</p>
  <h2>How cheats work in GTA VI</h2>
  <ul>
    <li><b>61 cheats in five groups:</b> player, combat, vehicle spawns, environment and screen filters.</li>
    <li><b>No phone numbers and no PC-style typing.</b> Press Up on the D-pad to take out the phone, hold L1 and R1 (LB and RB on Xbox), then enter a D-pad sequence. The codes are the same on PS5 and Xbox.</li>
    <li><b>They are earned.</b> Every cheat stays locked until the Jason and Lucia story is complete. Most then need a challenge or stat as well, such as shooting-range medals, workouts or shopping challenges. GamesRadar+ says the Cheats list sits in the pause menu's Progress tab.</li>
    <li><b>There's a price.</b> Activating a cheat turns off trophies and achievements, and saving, for the rest of that session.</li>
  </ul>
  <h2>Codes found so far</h2>
  <p>Most codes are still unknown: GamesRadar+ lists 19 of 61, and its list is still growing. We have added the <b>11 codes that both guides give identically</b> to our <a href="/cheats/">cheats page</a>, including the $250,000 money cheat, Infinite Ammo and Body Armor. We have not tested them ourselves yet, so we mark them as reported rather than verified.</p>
  <h2>Do the GTA V codes work?</h2>
  <p>No. GTA VI uses its own sequences, and the old phone numbers do nothing. That matches what <a href="/news/gta-6-leaked-cheats-explained/">we said about the "leaked" lists</a> last week.</p>
  <h2>Why it matters</h2>
  <p>Locking cheats behind the ending makes them a post-game toy rather than a shortcut. With the main story at 91 missions (see our <a href="/missions/">missions page</a>), most players will not see a single cheat for weeks.</p>""",
        sources=[("GamesRadar+: All GTA 6 cheats and how to unlock them for PS5 and Xbox", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-cheats/"),
                 ("Red Bull Gaming: GTA 6 cheats, all the codes and how to unlock them", "https://www.redbull.com/int-en/gta-6-cheat-codes"),
                 ("IBTimes Australia: GTA 6 cheat codes and how to unlock them", "https://www.ibtimes.com.au/gta-6-cheat-codes-how-unlock-use-cheats-1878899")],
    ),
    dict(
        slug="gta-6-xbox-series-x-s-digital-foundry",
        date="2026-11-19",
        title="GTA 6 on Xbox tested: Series X matches PS5, Series S runs at 720p and drops to 20 fps",
        desc="Digital Foundry's Xbox results are in. Series X looks and runs much like a base PS5. Series S renders at 720p and often sits below 30 fps.",
        fig=art.xbox_fps,
        body="""
  <p>The last gap in the launch performance picture is filled. Digital Foundry has now tested GTA VI on Xbox Series X and Series S, and the two consoles have very different stories.</p>
  <h2>Xbox Series X: about the same as a PS5</h2>
  <ul>
    <li><b>Resolution:</b> about 1440p internally, the same as PS5.</li>
    <li><b>Frame rate:</b> a 30 fps target it mostly holds, with dropped frames in especially busy chases and firefights.</li>
    <li><b>Verdict:</b> VGC sums up DF's view as performing similarly to the standard PS5. PS5 Pro is still the best place to play.</li>
  </ul>
  <h2>Xbox Series S: the weakest version</h2>
  <ul>
    <li><b>Resolution:</b> 720p internally by DF's counts, output at 1080p. Pure Xbox reports Rockstar told Wccftech it uses AMD's FSR 4 upscaling, and DF says the final image looks a lot better than 720p suggests.</li>
    <li><b>Frame rate:</b> cutscenes and walking are usually fine, but slow driving sits in the mid-to-upper 20s for long stretches, typical combat holds in the mid-20s, and the hardest fights fall to about 20 fps.</li>
    <li><b>What's cut:</b> it keeps ray-traced reflections and detailed hair, but lighting is less precise, reflections are softer, shadows messier, and clouds, water and draw distance are lower quality.</li>
    <li><b>Verdict:</b> DF's Oliver Mackenzie said he'd "advise players to play the game on other console platforms for now."</li>
  </ul>
  <h2>What if Series S is all you have?</h2>
  <ul>
    <li><b>It's still playable.</b> DF admires how much of the game survives, and it is the same GTA VI, just rougher.</li>
    <li><b>Turn on VRR if your TV has it.</b> Variable refresh rate can make small dips feel less jarring. That's general advice: DF's results don't cover it.</li>
    <li><b>A fix is not promised.</b> Rockstar has not announced a performance patch, and VGC says it's unclear how much Series S can improve after launch.</li>
  </ul>
  <p>All four consoles side by side are in our <a href="/frame-rate/">frame rate guide</a>. Planning to play on Series S? Check <a href="/storage/">how much space you need</a> too.</p>""",
        sources=[("VGC: GTA 6 Xbox Series S performance analysis says significant frame drops are a problem", "https://www.videogameschronicle.com/news/gta-6-xbox-series-s-performance-analysis-admires-the-effort-but-says-significant-frame-drops-are-a-problem/"),
                 ("Pure Xbox: Three big takeaways from Digital Foundry's GTA 6 analysis for Xbox Series X|S", "https://www.purexbox.com/news/2026/11/three-big-takeaways-from-digital-foundrys-gta-6-analysis-for-xbox-series-xs"),
                 ("Pure Xbox: GTA 6 comparison shows difference between Xbox Series X and Series S", "https://www.purexbox.com/news/2026/11/gta-6-comparison-shows-difference-between-xbox-series-x-and-series-s"),
                 ("TweakTown: GTA 6 drops to 720p and below 30 fps on one console", "https://www.tweaktown.com/news/114779/gta-6-drops-to-720p-and-below-30-fps-on-one-console-gamers-advised-to-play-elsewhere/index.html")],
    ),
    dict(
        slug="gta-6-out-in-new-zealand",
        date="2026-11-18",
        title="GTA 6 is out in New Zealand: what players are finding inside the game",
        desc="Kiwi players got GTA VI first, at 11:00 UTC on November 18. Here's what the first hours show, from the prologue to Snapmatic, with spoilers kept behind a warning.",
        fig=art.nz_first,
        body="""
  <p>The 13-year wait is over in at least one country. GTA VI unlocked at midnight on November 19 in New Zealand, which was 11:00 UTC on November 18 (6am Eastern), and streams from the first players filled X and Twitch within minutes. Everyone else unlocks at their own local midnight. See <a href="/release-time/">your exact unlock time</a>.</p>
  <h2>The basics, now confirmed in the released game</h2>
  <ul>
    <li><b>Platforms:</b> PS5 and Xbox Series X|S. No PC version at launch.</li>
    <li><b>Single-player only.</b> There is no online mode on day one. See <a href="/online/">what we know about online</a>.</li>
    <li><b>Download:</b> up to 212 GB. New Zealand's main broadband network operator, Chorus, called the size unprecedented, and said one download is more than a quarter of what an average home uses in a month.</li>
  </ul>
  <h2>What the opening hours look like (no story spoilers)</h2>
  <ul>
    <li><b>It starts with a prologue.</b> A flashback doubles as the tutorial, teaching you to move, handle a weapon and survive an on-foot police chase.</li>
    <li><b>Jason's first mission covers a lot of ground.</b> It mixes in stealth and puts you at the controls of a boat and then a plane before you ever reach a road and a car.</li>
    <li><b>The game shows how Jason and Lucia met</b> early on, and yes, it involves a stolen car.</li>
  </ul>
  <h2>Snapmatic is huge, and it is laughing at us</h2>
  <p>The phone's Instagram-style app, Snapmatic, holds hundreds of posts, videos and comments, and new ones appear as the story moves on and Leonida reacts to what you have done. One early post has already gone viral: a character complains that a game based on a kids' cartoon came out before "Race and Chase 7". Race'n'Chase was GTA's original working title, so it's Rockstar's joke about everyone who spent years saying they got something before GTA 6.</p>
  <details class="spoiler">
    <summary><b>Story spoilers from the prologue</b> (tap to show)</summary>
    <ul>
      <li>The game opens with Lucia in prison. You can talk to other inmates before she is called to see her counsellor, which leads into the flashback.</li>
      <li>The flashback is the armed convenience-store robbery that put her there. She runs, and the police tackle and taser her.</li>
      <li>The big surprise: Jason and Lucia have a child, who was waiting in a nearby coffee shop during the robbery and has been taken by child protective services. None of the trailers showed this.</li>
    </ul>
  </details>
  <h2>The "New Zealand trick": does it work?</h2>
  <ul>
    <li><b>Xbox:</b> players on Reddit say the game unlocked after they set their console's location to New Zealand. Microsoft and Rockstar have not said whether that will keep working.</li>
    <li><b>PS5:</b> changing settings does not work. You would need a separate New Zealand PlayStation account and a second copy bought from that store.</li>
    <li><b>Bans:</b> posts claim some accounts were suspended, but none has been confirmed. Separately, Twitch reportedly warned a German streamer that using the trick on stream could lead to a ban.</li>
  </ul>
  <h2>What we still don't know</h2>
  <p>Proper performance tests on Xbox, how bad any launch bugs are (<a href="/news/gta-6-launch-bugs-psn-outages/">update: here's what players are reporting</a>), and whether a day-one patch changes anything. Critic reviews and Digital Foundry's PS5 test are already out: <a href="/news/gta-6-reviews-metacritic-99/">here is what they say</a>.</p>
  <h2>What we are updating</h2>
  <p>As GTA VI unlocks around the world, we are checking our <a href="/map/">map</a>, <a href="/cheats/">cheats</a>, <a href="/missions/">missions</a> and <a href="/collectibles/">collectibles</a> against the finished game. Anything we confirm gets marked as verified.</p>""",
        sources=[("PC Guide: GTA 6 launches in NZ, including an early plot surprise", "https://www.pcguide.com/news/gta-6-launches-in-nz-with-millions-of-viewers-tuning-in-to-discover-the-game-including-an-early-plot-surprise/"),
                 ("AP via WRBL: Grand Theft Auto VI finally arrives", "https://www.wrbl.com/news/national/grand-theft-auto-vi-finally-arrives-heres-what-one-early-player-thinks/"),
                 ("Gulf News: GTA 6 early reactions and the New Zealand trick", "https://gulfnews.com/technology/gaming/gta-6-early-reviews-set-internet-alight-first-driving-clips-99-metacritic-claim-fuel-unprecedented-hype-1.500752451"),
                 ("Kotaku: Grand Theft Auto 6 includes a joke about GTA 7", "https://kotaku.com/grand-theft-auto-6-includes-a-joke-about-gta-7-2000755921"),
                 ("Notebookcheck: Streamer faces ban for using GTA 6 early unlock trick", "https://www.notebookcheck.net/Streamer-faces-ban-for-using-GTA-6-early-unlock-time-trick-on-release-date.1451653.0.html")],
    ),
    dict(
        slug="gta-6-reviews-metacritic-99",
        date="2026-11-18",
        title="GTA 6 reviews are in: a 99 on Metacritic, and the complaints worth knowing",
        desc="GTA VI's PS5 Metascore stood at 99 from 98 early reviews. What critics loved, what they didn't, and what Digital Foundry found about 30 fps.",
        fig=art.metascore,
        body="""
  <p>Reviews for GTA VI went live on November 18, the day before launch, and the early numbers are about as high as they go. On the morning of November 18, the PS5 version held a <b>99 Metascore from 98 critic reviews</b>. The Xbox Series X score was also 99, but from only nine reviews. Both will move as more reviews come in.</p>
  <p>For comparison, GTA IV sits at 98 and GTA V at 97, so GTA VI is on course to be the best-reviewed game in the series.</p>
  <h2>Perfect scores so far</h2>
  <p>IGN, VICE, Push Square and Cultured Vultures all gave 10 out of 10, and Creative Bloq gave 5 stars.</p>
  <h2>What critics loved</h2>
  <ul>
    <li><b>Leonida itself.</b> Reviewers describe a dense, handcrafted world full of detail and places to go.</li>
    <li><b>Driving.</b> IGN calls the handling the best in the series, with more weight and more convincing damage.</li>
    <li><b>Jason and Lucia.</b> The writing, the performances and their relationship get wide praise, as does a more grown-up story than past GTAs.</li>
    <li><b>Robberies you plan yourself</b> rather than follow a script, and smarter police. See our <a href="/robberies/">robberies guide</a> and <a href="/wanted-level/">wanted level guide</a>.</li>
  </ul>
  <h2>What they didn't</h2>
  <ul>
    <li><b>Controls.</b> The Guardian says complicated button inputs can start fights you didn't mean to, and Kotaku calls some controls cumbersome.</li>
    <li><b>Guns.</b> GamingBolt finds the smaller firearms clunky, and The Verge found switching weapons in a fight frustrating.</li>
    <li><b>Driving early on.</b> GamingBible found the heavier handling hard at first, especially when crashes cost money to repair.</li>
    <li><b>Pacing.</b> Kotaku says the later chapters of the story drag.</li>
    <li><b>No mission replays.</b> IGN notes you can't replay finished story missions one at a time, which you could in GTA V.</li>
  </ul>
  <h2>Performance: 30 fps everywhere</h2>
  <p>There is no 60 fps mode on any console, including PS5 Pro. Push Square gave the game a 10 but still flagged that. Digital Foundry's tests found:</p>
  <ul>
    <li><b>PS5 Pro:</b> a "near flawless" 30 fps with perfect frame pacing over more than 50 hours. It only fell to 24 fps when the tester set off huge numbers of explosions on purpose.</li>
    <li><b>PS5:</b> small dips throughout, and longer drops below 30 in heavy action.</li>
    <li><b>Xbox Series X|S:</b> not tested yet.</li>
  </ul>
  <p>Full details by console are in our <a href="/frame-rate/">frame rate guide</a>.</p>
  <h2>Should the complaints change your mind?</h2>
  <p>Probably not, if you were already excited. Most of the criticism is about controls and feel, which you get used to. If smooth frame rates matter a lot to you, the 30 fps cap is the one thing that won't change with practice.</p>""",
        sources=[("The PC Enthusiast: GTA 6 reviews hit 99 on Metacritic", "https://thepcenthusiast.com/gta-6-reviews-metascore-critic-reactions/"),
                 ("PlayStationInfo: GTA 6 achieves 99 points (citing Insider Gaming and Push Square)", "https://www.playstationinfo.de/en/2026/11/18/gta-6-achieves-an-incredible-99-points-and-even-the-ps5-pro-has-a-catch/"),
                 ("TweakTown: Digital Foundry on GTA 6 at 30 fps on PS5 and PS5 Pro", "https://www.tweaktown.com/news/114764/gta-6-struggles-to-hold-30-fps-on-base-ps5-more-often-than-expected/index.html"),
                 ("Dexerto: GTA 6's PS5 Pro upgrade", "https://www.dexerto.com/gta/gta-6s-ps5-pro-upgrade-is-bigger-than-you-might-expect-3429387/")],
    ),
    dict(
        slug="gta-6-xbox-one-cloud-gaming",
        date="2026-11-11",
        title="GTA 6 is coming to Xbox One after all, through cloud streaming",
        desc="Microsoft says Xbox One owners can stream GTA VI through Xbox Cloud Gaming from November 19 at 1am ET. You still have to buy the game.",
        fig=art.cloud,
        body="""
  <p>Xbox One owners are not locked out of GTA VI after all. Microsoft announced on November 10 that the game will stream through Xbox Cloud Gaming from launch day, so it plays on the 2013 console even though it was never built for it.</p>
  <h2>The key facts</h2>
  <ul>
    <li><b>When:</b> streaming starts on November 19 at 1am ET.</li>
    <li><b>Where:</b> Xbox One, plus Xbox Series X|S. On Series X|S, Microsoft recommends playing the installed version for the best picture.</li>
    <li><b>You must buy the game.</b> Microsoft says GTA VI is purchased separately, so streaming does not make it free.</li>
    <li><b>Picture quality:</b> the stream uses Xbox Series S graphics settings. Microsoft has not given a resolution or frame rate.</li>
  </ul>
  <h2>Do you need Game Pass?</h2>
  <p>Microsoft's post does not say which subscription GTA VI streaming needs. It does say that from November 11, players in supported markets can buy cloud playtime to stream supported games without Game Pass, but it does not confirm GTA VI is one of them. Check the game's page on your console before launch day.</p>
  <h2>Who this helps</h2>
  <ul>
    <li><b>Xbox One owners</b> who are not ready to buy a new console.</li>
    <li><b>Series S owners short on space.</b> Streaming needs no download, while the installed game needs up to 212 GB. See the <a href="/storage/">storage guide</a>.</li>
  </ul>
  <h2>The catch</h2>
  <p>Streaming depends on your internet connection. A slow or busy connection means a blurrier picture and input lag, which matters in a shooter. On launch night, demand for the servers will also be at its peak.</p>
  <h2>A bonus most people missed</h2>
  <p>Microsoft's post also lists what comes with a pre-order made before November 19 at 23:59:59: the Vintage Vice City Pack and one month of GTA+, which has to be redeemed within 180 days. See <a href="/editions/">Standard vs Ultimate</a> for the full contents.</p>
  <p>We have updated our <a href="/platforms/">platforms guide</a> to include Xbox One streaming.</p>""",
        sources=[("Xbox Wire: Grand Theft Auto VI comes to Xbox Cloud Gaming", "https://news.xbox.com/en-us/2026/11/10/grand-theft-auto-6-comes-to-xbox-cloud-gaming-november-19/")],
    ),
    dict(
        slug="gta-6-preload-live",
        date="2026-11-11",
        title="GTA 6 preload is live: start times, 212 GB and how to make room",
        desc="Digital GTA VI pre-orders can download now on PS5 and Xbox Series X|S, and boxed copies follow on November 12. What to do before launch.",
        fig=art.preload_bar,
        body="""
  <p>You can now download GTA VI ahead of launch. Digital preloading opened on November 10, two days earlier than an early pre-order listing suggested.</p>
  <h2>When preload opened</h2>
  <div class="scroll"><table>
    <tr><th>Version</th><th>Preload starts</th></tr>
    <tr><td><b>PS5, digital</b></td><td>November 10, midnight in your local time zone</td></tr>
    <tr><td><b>Xbox Series X|S, digital</b></td><td>November 10, midnight GMT everywhere (7pm ET on November 9)</td></tr>
    <tr><td><b>Boxed copies</b></td><td>November 12, once you redeem the download code inside</td></tr>
  </table></div>
  <p>Preloading does not let you play early. The game stays locked until it unlocks in your region. See <a href="/release-time/">what time GTA 6 unlocks</a>.</p>
  <h2>212 GB, and that is before the patch</h2>
  <p>Rockstar says the download needs up to 212 GB depending on your console. A day-one update will add more. On a 512 GB Xbox Series S, that is well over half of the usable space.</p>
  <h2>Do these three things tonight</h2>
  <ul>
    <li><b>Check your free space</b> and clear room. The <a href="/storage/">storage guide</a> shows how much each console really has.</li>
    <li><b>Start the download early.</b> At these sizes, a slow connection can take a full day. Step-by-step instructions are in the <a href="/preload/">preload guide</a>.</li>
    <li><b>Leave the console in rest mode</b> with internet access on, so it keeps downloading and grabs the patch.</li>
  </ul>
  <h2>No space at all?</h2>
  <p>Xbox One and Xbox Series owners can also stream GTA VI through Xbox Cloud Gaming from launch day, with no download. <a href="/news/gta-6-xbox-one-cloud-gaming/">Here is how that works</a>.</p>""",
        sources=[("GamesRadar+: Rockstar confirms GTA 6 is 212GB", "https://gamesradar.com/games/grand-theft-auto/rockstar-confirms-gta-6-is-212gb-pre-loading-opens-earlier-than-previously-announced-for-digital-orders"),
                 ("Xbox Wire: Grand Theft Auto VI comes to Xbox Cloud Gaming", "https://news.xbox.com/en-us/2026/11/10/grand-theft-auto-6-comes-to-xbox-cloud-gaming-november-19/")],
    ),
    dict(
        slug="gta-6-leaked-cheats-explained",
        date="2026-11-11",
        title="Those \"leaked\" GTA 6 cheat codes are GTA V's. Here's what we know",
        desc="Viral posts claim GTA 6 cheat codes have leaked. The lists are GTA V's codes, and Rockstar has not confirmed any cheats for GTA VI.",
        fig=art.cheats_check,
        body="""
  <p>If your feed is full of "GTA 6 cheat codes may have just leaked" posts this week, here is the short answer: the codes in them are from GTA V, and none has been confirmed for GTA VI.</p>
  <h2>What the viral lists actually show</h2>
  <p>The posts going around show familiar names: PAINKILLER for invincibility, BUZZOFF for an attack helicopter, phone numbers starting 1-999. Those are GTA V's cheats, released in 2013. Even the posts themselves usually admit in the caption that nothing is confirmed.</p>
  <h2>What Rockstar has said</h2>
  <p>Nothing. Rockstar has not said whether GTA VI has cheat codes at all, or how you would enter them.</p>
  <h2>Will GTA V's cheats work in GTA VI?</h2>
  <p>Probably not as they are. Rockstar usually changes cheats between games, and GTA VI changes things the old codes relied on. There is no weapon wheel, for example, which makes a "give all weapons" cheat work differently. What could return is the idea: an in-game phone exists, and Rockstar used phone numbers for cheats in GTA V.</p>
  <h2>How we will handle it on launch day</h2>
  <ul>
    <li>From November 19, we test GTA V's codes in GTA VI and mark each one as working or not.</li>
    <li>Any real GTA VI cheat gets added with the button inputs for PS5 and Xbox.</li>
    <li>Nothing goes on the list until we have seen it work.</li>
  </ul>
  <p>Until then, every GTA V code with PS5, Xbox and PC inputs is on our <a href="/cheats/">cheats page</a>, ready to try.</p>""",
        sources=[],
    ),
]


def nice_date(iso):
    y, m, d = iso.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    return f"{months[int(m) - 1]} {int(d)}, {y}"


def post_page(p):
    srcs = ""
    if p["sources"]:
        srcs = "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for t, u in p["sources"]) + "</ul>"
    more = "".join(f'<a class="tile" href="/news/{q["slug"]}/"><em>{nice_date(q["date"])}</em><h3>{e(q["title"])}</h3></a>' for q in [q for q in POSTS if q is not p][:18])
    return f"""
  <article class="prose news">
  <span class="eyebrow">News</span><h1>{e(p["title"])}</h1>
  <p class="byline">By <a href="/about/#adrian">{AUTHOR}</a> · <time datetime="{p["date"]}">{nice_date(p["date"])}</time></p>
  <p class="lede">{e(p["desc"])}</p>
  {p["fig"]()}
  {p["body"]}
  {srcs}
  </article>
  <div class="stack"><h2>More news</h2><div class="tiles">{more}</div><p><a class="btn ghost" href="/news/">All news</a></p></div>"""


def tile(p):
    return f'<a class="tile" href="/news/{p["slug"]}/"><em>{nice_date(p["date"])}</em><h3>{e(p["title"])}</h3><span>{e(p["desc"])}</span></a>'


def listing():
    return f"""
  <div class="stack"><span class="eyebrow">News</span><h1>GTA 6 news</h1>
  <p class="lede">The GTA VI stories that matter to players, and what each one means for you.</p></div>
  <div class="tiles">{"".join(tile(p) for p in POSTS)}</div>
  <p class="note"><a href="/news/feed.xml">Subscribe to the news feed</a></p>"""


def home_block():
    return f'<div class="stack"><h2>Latest news</h2><div class="tiles">{"".join(tile(p) for p in POSTS[:3])}</div><p><a class="btn ghost" href="/news/">All news</a></p></div>'


def pages(brand):
    out = [("/news/", "GTA 6 News: Latest Updates for Players" + brand, "The latest GTA VI news and what it means for players: launch, preload, platforms, cheats and more.", listing())]
    for p in POSTS:
        out.append((f"/news/{p['slug']}/", p["title"] + brand, p["desc"], post_page(p)))
    return out


def meta(path):
    """Extra structured-data fields for news posts."""
    for p in POSTS:
        if path == f"/news/{p['slug']}/":
            return {"@type": "NewsArticle", "headline": p["title"], "datePublished": p["date"] + "T09:00:00-05:00",
                    "dateModified": p["date"] + "T09:00:00-05:00",
                    "author": {"@type": "Person", "name": AUTHOR, "url": "https://leonidalogbook.com/about/#adrian"}}
    return None


def feed(site):
    items = "".join(
        f"<item><title>{e(p['title'])}</title><link>{site}/news/{p['slug']}/</link><guid>{site}/news/{p['slug']}/</guid>"
        f"<pubDate>{rfc822(p['date'])}</pubDate><description>{e(p['desc'])}</description></item>" for p in POSTS)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Leonida Logbook news</title><link>{site}/news/</link>'
            f"<description>GTA VI news for players</description><language>en</language>{items}</channel></rss>\n")


def rfc822(iso):
    import datetime
    d = datetime.datetime.strptime(iso, "%Y-%m-%d").replace(hour=14)
    return d.strftime("%a, %d %b %Y %H:%M:%S +0000")
