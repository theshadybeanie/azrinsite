#!/usr/bin/env python3
"""Builds azrin.me static pages into /home/claude/site."""
import os, html, json, hashlib
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

BEH = 'https://www.behance.net/azrinhilmi'
_HERE = os.path.dirname(os.path.abspath(__file__))
def _asset_hash():
    h = hashlib.sha1()
    for f in ('site.css', 'site.js'):
        h.update(open(os.path.join(_HERE, '..', 'assets', f), 'rb').read())
    return h.hexdigest()[:10]
ASSET_V = _asset_hash()
IG1 = 'https://www.instagram.com/theshadybeanie/'
IG2 = 'https://www.instagram.com/azrinclips/'
YT1 = 'https://www.youtube.com/@azrin'
YT2 = 'https://www.youtube.com/@theshadybeanie'
ART = 'https://www.artstation.com/azrinhilmi'
SPOT = 'https://open.spotify.com/artist/5kXXfUbkkZ1rOuRJvo94XW'
APPLE = 'https://music.apple.com/artist/azrin-hilmi/1237812102'
REEL = 'ihfukjl8ANg'
EMAIL = os.environ.get('AZ_EMAIL', 'theshadybeanie@gmail.com')
BEHOLD = {'theshadybeanie': os.environ.get('BEHOLD_1', ''), 'azrinclips': os.environ.get('BEHOLD_2', '')}

M = 'assets/media/'
W = 'assets/work/'
D = 'assets/deck/s-{:02d}.jpg'

def vid(name):  # name of a converted gif clip
    return {'type': 'video', 'src': M + name + '.mp4', 'poster': M + name + '.jpg'}
def img(path, half=False):
    return {'type': 'img', 'src': path, 'half': half}
def hl(name, time, cap, vert=False, half=False):  # a highlight clip of Azrin's part, with its timestamp in the original
    return {'type': 'video', 'src': M + name + '.mp4', 'poster': M + name + '.jpg', 'time': time, 'cap': cap, 'vert': vert, 'half': half}
def film(name, cap='', vert=False, half=False):
    return {'type': 'film', 'src': f'assets/video/{name}.mp4', 'poster': f'assets/video/{name}.jpg', 'time': 'Full film', 'cap': cap, 'vert': vert, 'half': half}
def deck(n, half=False):
    return img(D.format(n), half)
def embed(ccv):  # self-hosted copy of the Behance (Adobe CCV) film
    return {'type': 'film', 'src': f'assets/video/{ccv}.mp4', 'poster': f'assets/video/{ccv}.jpg'}

PROJECTS = [
  dict(slug='dakar-2027', title='Dakar 2027', sub='Challenge the Impossible. A fully AI cinematic concept film',
       client='Dakar 2027 opening-ceremony pitch', year='2026', role='AI film · Direction · Edit · Music', cat='client', tag='AI Film / Seedance',
       cover=W + 'dakar_40.jpg', hover=M + 'dakar_loop.mp4',
       lede='What if the Dakar opening began the way every great driver started, by imagining a machine doing something it shouldn’t be able to do?',
       body=['A 72-second cinematic concept film for a Dakar 2027 opening-ceremony proposal, built around the platform “Challenge the Impossible”: imagine it, build it, push it, unleash it.',
             'Kids in a Saudi classroom build an impossible dune out of books, cardboard and sand. Their toy Dakar buggy launches off the ramp and, through a match cut, becomes the real machine. Bike, car and truck join in, tearing across the desert into a live feat in front of the crowd.',
             'Every shot was generated with Seedance and then directed, sequenced and cut by me, from the first prompt to the final edit. I worked on the music too.'],
       gallery=[{'type': 'film', 'src': 'assets/video/dakar-film.mp4', 'poster': 'assets/video/dakar-film.jpg'},
                img(W + 'dakar_8.jpg', True), img(W + 'dakar_12.jpg', True), img(W + 'dakar_24.jpg'),
                img(W + 'dakar_28.jpg', True), img(W + 'dakar_36.jpg', True), vid('dakar_loop'),
                img(W + 'dakar_48.jpg', True), img(W + 'dakar_52.jpg', True), img(W + 'dakar_56.jpg'), img(W + 'dakar_64.jpg')],
       funfact=dict(title='Fun fact: that kid is me.',
                    text='The other kids in the film are AI. This one is me. I took 23-year-old photos of myself from 2004 and brought that kid to life as a cameo in a film made for 2027. Blink and you miss him at 0:29.',
                    items=[('img', 'assets/img/azrin-2004-a.jpg', '2004'), ('img', 'assets/img/azrin-2004-b.jpg', '2004'),
                           ('vid', M + 'dakar_cameo', '0:29 in the film, 2027')])),
  dict(slug='far-cry-6-twitch', title='Far Cry 6 × Twitch', sub='The Lion’s Den, an interactive escape room',
       client='Ubisoft × Twitch', year='2023', role='3D · Motion · UI animation', cat='client', tag='3D / Interactive',
       cover=W + 'fc_cover.jpg', hover=M + 'fc_g1.mp4',
       lede='A point-and-click digital escape room set in the world of Far Cry 6 and played live on Twitch, where the audience solves the puzzles together with the streamer.',
       body=['The Lion’s Den uses Twitch as more than a broadcast channel: chat becomes a co-op controller, so viewers collaborate on clues, inventory items and story beats in real time.',
             'I built and animated interactive 3D props, environment beats and in-game UI moments, from the ornate lion doors and El Presidente’s desk to inspectable inventory objects.'],
       link='https://www.behance.net/gallery/183390135/Far-Cry-6-x-Twitch-Interactive-Escape-Room-Experience',
       gallery=[embed('UhmPZ4iUrc7'), vid('fc_g1'), vid('fc_9d43fd183390135.65532b18b06b1'), vid('fc_4991a5183390135.65532b18ae3fc'),
                vid('fc_98998b183390135.65532b18aefbc'), vid('fc_9cea0b183390135.65532b18afa81'),
                img(W + 'fc_874751183390135.65532b684a1aa.jpg', True), img(W + 'fc_5d0ef8183390135.65532b684af68.jpg', True),
                vid('fc_a00e2b183390135.6555e0f8bffb5'), vid('fc_6a8bb9183390135.65570f3949727'), vid('fc_8d3132183390135.65570f394a15e'),
                img(W + 'fc_45a556183390135.65532b1cbf949.jpg'), img(W + 'fc_48016b183390135.6553299735af9.jpg', True), img(W + 'fc_7876ae183390135.6553299737390.jpg', True)]),
  dict(slug='lego-star-wars-ar', title='LEGO Star Wars', sub='Return of the Jedi 40th AR experience',
       client='LEGO', year='2023', role='3D · AR · Motion', cat='client', tag='AR / 3D',
       cover=W + 'lg_cover.jpg', hover=M + 'lg_018088182013277.652fe4edeaa5f.mp4',
       lede='To celebrate 40 years of Return of the Jedi, LEGO invited fans to step inside the film’s most famous moments through a multi-experience augmented reality campaign.',
       body=['From the Emperor’s Throne Room to lightsaber duels and an X-Wing fly-by, each AR moment drops a buildable LEGO set into the fan’s real world, ready to film and share.',
             'I worked on the 3D set turntables, AR scene animation and campaign motion assets.'],
       link='https://www.behance.net/gallery/182013277/Lego-Star-Wars-AR-Experience',
       gallery=[embed('CpWYK5yCvcU'), vid('lg_018088182013277.652fe4edeaa5f'), vid('lg_c9cf5c182013277.652fe4eadf522'),
                vid('lg_40af28182013277.653b2fb464720'), vid('lg_a6183f182013277.653b2fb2852a9'), vid('lg_f4d989182013277.653b2fb285f8b'),
                embed('Q2hacfqrKh2'), embed('DxSjUzuHS5H'), embed('9W8yrItX2W4'), embed('7jndyytD-yr'),
                img(W + 'lg_77355a182013277.653a87e547a0d.jpg', True), img(W + 'lg_94a2c3182013277.653a87e546ba0.jpg', True),
                img(W + 'lg_fccc17182013277.653a87e591814.jpg', True), img(W + 'lg_37ed0b182013277.653a87e5926b0.jpg', True)]),
  dict(slug='nike-member-days', title='Nike Member Days', sub='FA23: a sense of belonging',
       client='Nike', year='2023', role='Motion · 3D characters', cat='client', tag='Motion',
       cover=W + 'nk_cover.jpg', hover=M + 'nk_cc0342183381457.65421018da361.mp4',
       lede='Nike Member Days are the brand’s semi-annual celebration of its community. For August 2023, the brief was simple: make members feel they truly belong.',
       body=['Working alongside Nike’s internal team, we created a playful cast of 3D characters and in-app motion moments that brought the Member Days story to life across mobile touchpoints.'],
       link='https://www.behance.net/gallery/183381457/Nike-FA23-Nike-Member-Days',
       gallery=[vid('nk_34e202183381457.692da60730768'), vid('nk_cc0342183381457.65421018da361'), vid('nk_237d10183381457.65421018d981e'),
                vid('nk_256f02183381457.65421019ec6f4'), vid('nk_e71a2f183381457.65421019ed1d9'),
                img(W + 'nk_ee8002183381457.692da6072f425.jpg'), img(W + 'nk_c6c60b183381457.653f323e4c37c.jpg', True), img(W + 'nk_a164b6183381457.653f323e4b8e0.jpg', True),
                img(W + 'nk_8d2ce2183381457.653f5649a9993.jpg', True), img(W + 'nk_ba6e5b183381457.653f5649ab222.jpg', True),
                img(W + 'nk_774b99183381457.653f5649abe8e.jpg', True), img(W + 'nk_9bed24183381457.653f5649aa4df.jpg', True),
                img(W + 'nk_d6a905183381457.653f5e96a2d51.jpg'), img(W + 'nk_5b5f6e183381457.692da607310e5.jpg')]),
  dict(slug='mitsubishi-xpander', title='Mitsubishi XPANDER', sub='Walkaround film with hologram VFX',
       client='Mitsubishi Motors Malaysia', year='2024', role='3D · Hologram VFX', cat='client', tag='VFX / Automotive',
       cover=W + 'xpander_cover.jpg', hover=M + 'xp_scan.mp4',
       lede='A Mandarin-language walkaround for the new XPANDER, shot in a dark studio ringed with light tubes. The car gets scanned, highlighted and unpacked as a hologram.',
       body=['My part was the hologram work: the scan that sweeps over the whole car at the start, the glowing highlight on the door as the host walks through keyless entry, and the cargo hologram that fills the 837L boot with luggage, a bike and lifestyle gear.'],
       gallery=[hl('xp_scan', '0:04 to 0:08', 'Hologram scan over the car'), hl('xp_cargo', '3:03 to 3:18', 'Storage items hologram in the boot'),
                hl('xp_door', '1:32 to 1:33', 'Door highlight', half=True), img(W + 'xpander_cargo.jpg', True),
                film('xpander-film')]),
  dict(slug='mitsubishi-xforce', title='Mitsubishi XFORCE', sub='Family walkaround for social, with light VFX',
       client='Mitsubishi Motors', year='2026', role='VFX · Light trails', cat='client', tag='VFX / Social',
       cover=W + 'xforce_cover.jpg', hover=M + 'xf_neon.mp4',
       lede='A playful vertical walkaround where a family shows off the XFORCE, from its T-shape LED lights to how it holds the road.',
       body=['I added the neon trace that draws along the T-shape LED headlight and rear light, and the glowing trail that follows the car down the road to show off its traction and stability.'],
       gallery=[hl('xf_neon', '0:32 to 0:37', 'Neon trace on the T-shape LED lights', vert=True, half=True),
                hl('xf_trail', '2:51 to 2:54', 'Trail effect on the road', vert=True, half=True),
                film('xforce-film', vert=True)]),
  dict(slug='samsung-galaxy-race-day', title='Samsung Galaxy S26 Ultra × F1', sub='Race Day Crew at Sepang',
       client='Samsung', year='2026', role='VFX · Seamless transitions', cat='client', tag='VFX / Social',
       cover=W + 'samsung_cover.jpg', hover=M + 'sam_trans1.mp4',
       lede='A vertical race-day film at the F1 at Sepang International Circuit, where a crew uses their Galaxy S26 Ultra phones to find each other in the crowd.',
       body=['I built the seamless transitions that carry the story from one scene to the next without a visible cut, so the film plays like one continuous ride.'],
       gallery=[hl('sam_trans1', '0:10 to 0:13', 'Seamless transition', vert=True, half=True),
                hl('sam_trans2', '0:46 to 0:50', 'Seamless transition', vert=True, half=True),
                film('samsung-film', vert=True)]),
  dict(slug='despicable-me-4', title='Despicable Me 4', sub='Fake out-of-home social campaign',
       client='Universal Pictures', year='2024', role='3D · VFX · Compositing', cat='pitch', tag='FOOH / VFX',
       cover=D.format(11), lede='A series of fake out-of-home (FOOH) social films that let the Minions loose on the streets of London, each built around a hook designed to stop the scroll.',
       body=['Jr. Gru Statue Reveal: Minions unveil a larger-than-life statue of baby Gru. “Is this Gru’s baby?”',
             'Gru’s Family On The Run: a red double-decker packed with Gru’s family, luggage and stowaway Minions. “Where are they going?”',
             'Mega Minion Test Tube: a classic red telephone box transformed into a giant test tube with a squished Mega Minion inside.'],
       gallery=[deck(11), deck(12, True), deck(13, True), deck(10)]),
  dict(slug='ibm-watsonx', title='IBM watsonx', sub='Multiply the Power: a generative AI showcase',
       client='IBM', year='2023', role='Motion · Generative visuals', cat='pitch', tag='Motion / Experiential',
       cover=D.format(14), lede='An immersive showcase for IBM’s generative AI platform, guided by a subject-matter expert through a sequence of animated states.',
       body=['Attract: a rhythmic, glowing resting animation that represents contained energy and power, underscored by an ambient soundtrack.',
             'Start: a tap releases that energy: the form scales, zooms and resolves into the watsonx logo, marking the start of the conversation.'],
       gallery=[deck(14), deck(16, True), deck(15, True)]),
  dict(slug='hrb-x-nba', title='HRB × NBA', sub='IMC Think Big 2024',
       client='HRB × NBA', year='2024', role='Motion · UI animation', cat='pitch', tag='Motion / AI',
       cover=D.format(6), lede='An integrated campaign concept pairing the NBA with an AI-powered experience, where even the loading screen becomes part of the show.',
       body=['“AI Can Show Up”: while users wait for AI processing, interactive animation turns the loading step into an engaging, entertaining moment that showcases the magic of the tech.'],
       gallery=[deck(6), deck(7)]),
  dict(slug='the-batman', title='The Batman', sub='AR activation: enter Gotham',
       client='Warner Bros.', year='2022', role='AR · Motion', cat='pitch', tag='AR',
       cover=D.format(23), lede='An AR portal that drops fans into Gotham City, where the lucky ones might just meet Batman in the scene.',
       body=['Flip to the front camera and a series of Batman face filters put fans directly into the new film, ready to share across Instagram, Snapchat and TikTok.'],
       gallery=[deck(23), deck(24)]),
  dict(slug='john-wick-caravaggio', title='John Wick: Chapter 4', sub='“Caravaggio” NFT ticket activation',
       client='Lionsgate', year='2023', role='3D · Motion', cat='pitch', tag='Web3 / 3D',
       cover=D.format(19), lede='Pre-purchase a film ticket, receive an NFT ticket and unlock a microsite to generate your own bespoke assassin avatar.',
       body=['Fans share their assassin on social and unlock exclusive clips, turning a ticket purchase into a collectible piece of the John Wick world.'],
       gallery=[deck(19), deck(20)]),
  dict(slug='7up-india', title='7UP India', sub='Super Refresher',
       client='PepsiCo × 7UP', year='2022', role='AR · Motion', cat='pitch', tag='AR',
       cover=D.format(17), lede='Scan a 7UP bottle to unlock the Anirudh party AR face filter. A refresh for your look, set to Anirudh’s music.',
       body=[], gallery=[deck(17), deck(18)]),
  dict(slug='pepsi-eafc', title='Pepsi × EA FC', sub='AR celebration add-on',
       client='Pepsi', year='2023', role='AR · 3D', cat='pitch', tag='AR',
       cover=D.format(27), lede='Scan the new Pepsi can and watch football stars perform their iconic celebrations in AR, with the latest EA FC tracks and new kits in action.',
       body=['Scan → watch & enjoy → snap & share: a simple three-step journey designed for stories.'],
       gallery=[deck(27), deck(28), deck(29)]),
  dict(slug='mountain-dew-penalty-shooter', title='Mountain Dew', sub='Penalty Shooter, a Web AR game',
       client='Mountain Dew', year='2022', role='AR · Game visuals', cat='pitch', tag='Web AR',
       cover=D.format(30), lede='How many penalties can you score in 60 seconds? A one-thumb Web AR game on a Mountain Dew-branded pitch.',
       body=['Tap to aim, hold and release to shoot. Leaderboards, friend challenges, power-ups and daily challenges keep players coming back.'],
       gallery=[deck(30), deck(31)]),
  dict(slug='united-green-nfts', title='United Airlines', sub='Green NFTs in the Metaforest',
       client='United Airlines', year='2022', role='3D · Motion', cat='pitch', tag='3D / Web3',
       cover=D.format(25), lede='United customers turn their mileage into digital trees in a shared Metaforest and claim them as unique NFTs.',
       body=['Each tree doubles as a ticket to an exclusive Forest Gig.'],
       gallery=[deck(25), deck(26)]),
  dict(slug='spatial-audio', title='Spatial Audio', sub='In-store AR experience',
       client='Apple × Beats', year='2022', role='AR · Motion', cat='pitch', tag='AR',
       cover=D.format(32), lede='An in-store AR moment that makes spatial audio something you can see.',
       body=[], gallery=[deck(32), deck(33)]),
  dict(slug='vans-classics', title='Vans', sub='This is Classics AR portal hunt',
       client='Vans', year='2022', role='AR · Motion', cat='pitch', tag='AR',
       cover=D.format(34), lede='Hidden Vans stickers around the Classics Heritage room open AR portals into the history of each iconic model. No app needed.',
       body=[], gallery=[deck(34), deck(35)]),
  dict(slug='twitch-uber-eats', title='Twitch × Uber Eats', sub='Custom activation and influencer program',
       client='Twitch × Uber Eats', year='2024', role='Motion · Stream graphics', cat='pitch', tag='Gaming / Stream',
       cover=D.format(36), lede='A custom in-stream activation and influencer program bringing Uber Eats into the games streamers already play.',
       body=[], gallery=[deck(36), deck(37)]),
  dict(slug='personal-3d-motion', title='Personal Work', sub='Stills, shorts and scenes',
       client='Self-initiated', year='Ongoing', role='3D · Motion · VFX', cat='personal', tag='3D / Motion',
       cover=D.format(39), lede='Environments, landmarks, animation and VFX. The playground where new tools and ideas get tested first.',
       body=['Featured here: “There’s Always A City” (Unreal Engine, Blender, DaVinci Resolve) and “Spider-Verse Basketball” (Blender, After Effects).', 'Built mostly in Blender and Unreal Engine, finished in After Effects and DaVinci Resolve. Browse the full archive below or on Behance.'],
       link=BEH, gallery=[embed('EzeyGWHUYcE'), embed('9kCX7dVDF7m'), embed('U4fez29DE6S'), deck(39), embed('Pbtc6umecWy'), embed('VDFsypyrTMC'), deck(40)]),
]
PITCH_NOTE = 'Creative-approach visuals produced at UNIT9 / partner studios. The ideas belong to the wider creative team. My part was bringing them to life visually.'

# Caps keep the site from getting overwhelming as projects are added:
# home shows FEATURED (max HOME_CAP), the Work page shows WORK_CAP big cards, the rest become a compact list.
HOME_CAP = 8
WORK_CAP = 12
ARCHIVE_PREVIEW = 10
FEATURED = ['dakar-2027', 'lego-star-wars-ar', 'nike-member-days', 'far-cry-6-twitch', 'despicable-me-4', 'ibm-watsonx', 'hrb-x-nba', 'the-batman']
# Work page order: the first WORK_CAP get big cards. Projects not listed here follow in PROJECTS order.
WORK_ORDER = ['dakar-2027', 'far-cry-6-twitch', 'lego-star-wars-ar', 'nike-member-days', 'mitsubishi-xpander',
              'samsung-galaxy-race-day', 'despicable-me-4', 'ibm-watsonx', 'hrb-x-nba', 'the-batman', 'personal-3d-motion',
              'john-wick-caravaggio',
              # below the card cap: shown in the compact "More projects" list
              'mitsubishi-xforce', 'pepsi-eafc', 'mountain-dew-penalty-shooter']
# (file, alt, treatment): 'mono' = white silhouette, 'gray' = greyscale keeps inner detail; colour on hover
CLIENTS = [('deutschetelekom', 'Deutsche Telekom', 'mono'), ('deutschebahn', 'Deutsche Bahn', 'mono'), ('samsung', 'Samsung', 'mono wide'),
           ('mitsubishi', 'Mitsubishi Motors', 'mono'), ('petronas', 'Petronas', 'mono'), ('astro', 'Astro', 'mono'), ('lego', 'LEGO', 'gray'),
           ('nike', 'Nike', 'mono'), ('ubisoft', 'Ubisoft', 'mono'), ('twitch', 'Twitch', 'mono'), ('universal', 'Universal Pictures', 'mono'),
           ('ibm', 'IBM', 'mono'), ('warnerbros', 'Warner Bros.', 'inv'), ('pepsi', 'Pepsi', 'gray'), ('mountaindew', 'Mountain Dew', 'gray'),
           ('unitedairlines', 'United Airlines', 'mono'), ('apple', 'Apple', 'mono'), ('beats', 'Beats', 'mono'), ('vans', 'Vans', 'gray'),
           ('ubereats', 'Uber Eats', 'mono'), ('nba', 'NBA', 'mono')]

YT_PIANO = [('GxfMmX8Ly34', 'I know that I’m so far away.'), ('Vlsdi9NtZTo', 'The Most Emotional Spider-Man Piano Tribute'),
            ('4M2JkXNmKNM', 'the Brand New Day theme is actually genius'), ('oxc3XNJLywk', 'laufey - from the start'),
            ('tFYWM2ZbwoY', 'hope - xavier’s theme (days of future past)'), ('ysVCDYShf2U', 'the most emotional scene in No Way Home'),
            ('bZOZlko-r54', 'Andrew Garfield’s Spider-Man theme'), ('y9uk6aE2H6Y', 'sometimes we all need a little help.')]
YT_GAME = [('gg20VES3AKo', 'i’m still in key lento 🙏'), ('F8HFmNwClY0', 'you can get FINED in GTA6! 😔'),
           ('KQ0yLSCLMiA', 'the Steph Curry shot in GTA 6! 🔥'), ('pNKhP_8gTsg', 'GTA 6 conspiracy theories 😱'),
           ('ViGEs2Mptm0', 'always looking out for the bros 🙏💯'), ('I6EvUabe71o', 'i’m trying to be a better person 🙏'),
           ('vYid0-EtIZI', 'slow motion better than no motion 💯'), ('FH87NMviTFc', 'hate it when this happens')]
IG_POSTS = {
  'theshadybeanie': ['reel/Dan9dfCysFx', 'p/DTpXT6xkffZ', 'p/DdOnoLrkiBf'],
  'azrinclips': ['reel/DgXZUkdoj3w', 'reel/DgVTTvnBu4V', 'reel/DgSuZi2hWah'],
}

# Behance projects to leave off the site (matched by title)
HIDDEN_ARCHIVE = {"What They Don't See", 'Leaning On The Fourth Wall'}

def behance_archive():
    rows = []
    for i, line in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'behance.tsv'), encoding='utf8')):
        h, t, g = line.rstrip('\n').split('\t')
        if t in HIDDEN_ARCHIVE:
            continue
        rows.append(dict(img=f'assets/behance/b{i+1:02d}.jpg', title=t, url='https://www.behance.net/gallery/' + g))
    return rows

# Company names that link out to the company's own site (opens in a new tab)
CO_LINKS = {'UNIT9': 'https://www.unit9.com/', 'Customlytics': 'https://customlytics.com/'}
def colink(s):
    for name, url in CO_LINKS.items():
        s = s.replace(name, f'<a class="co-link" href="{url}" target="_blank" rel="noopener">{name}<span aria-hidden="true">↗</span></a>', 1)
    return s

NAV = [('Home', 'index.html'), ('Work', 'work.html'), ('About', 'about.html'), ('Reel', 'index.html#reel'), ('Side Quests', 'fun.html'), ('Contact', '#contact')]

def head(title, desc, root, active, loader=False, og=None):
    MOBILE_LABELS = {'About': 'Who Am I?'}  # labels used only in the mobile (hamburger) menu
    def lbl(n):
        m = MOBILE_LABELS.get(n)
        return f'<span class="lbl-d">{n}</span><span class="lbl-m">{m}</span>' if m else n
    navs = ''.join(f'<a href="{root}{h}"{" class=on" if n == active else ""}><sup>{i+1:02d}</sup>{lbl(n)}</a>' for i, (n, h) in enumerate(NAV))
    og = og or root + 'assets/img/og.jpg'
    ld = '''<div class="loader" aria-hidden="true"><div class="row mono"><span>Loading assets</span><span>Azrin Hilmi / Portfolio</span></div><div class="count">000</div><div class="bar"><i></i></div><div class="row mono mute"><span>Kuala Lumpur, Malaysia</span><span>Motion · 3D · VFX</span></div></div>''' if loader else ''
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#141414">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://azrin.me/assets/img/og.jpg"><meta property="og:url" content="https://azrin.me/%%CANON%%"><link rel="canonical" href="https://azrin.me/%%CANON%%"><meta property="og:type" content="website"><meta property="og:site_name" content="Azrin Hilmi"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/img/favicon-64.png" type="image/png" sizes="64x64"><link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,300..700;1,300..600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/site.css?v={ASSET_V}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
{ld}
<header class="hdr"><a class="logo" href="{root}index.html" aria-label="Azrin Hilmi, home"><span class="mk" aria-hidden="true"><i>AH</i><i>AH</i><b>AH</b></span><span class="wm">AZRIN HILMI</span></a>
<nav class="nav" aria-label="Primary">{navs}</nav><button class="menu-btn" aria-label="Toggle menu">Menu</button></header>
<main id="main">'''

def contact_block():
    mail = f'<a class="btn solid" href="mailto:{EMAIL}"><span class="dot"></span>{E(EMAIL)}</a>' if EMAIL else ''
    return f'''<section class="sec cta" id="contact">
<div class="rv"><h2>Let’s make<br>something <em>move.</em></h2>
<div class="row">{mail}<a class="btn{'' if EMAIL else ' solid'}" href="{BEH}" target="_blank" rel="noopener">Hire me on Behance <span class="arrow">↗</span></a>
<a class="btn" href="https://ig.me/m/theshadybeanie" target="_blank" rel="noopener">DM on Instagram <span class="arrow">↗</span></a>
<a class="btn" href="{ART}" target="_blank" rel="noopener">ArtStation <span class="arrow">↗</span></a></div></div>
</section>'''

def foot(root):
    return f'''</main>
<footer class="ftr mono mute"><span>© <span data-year>2026</span> Azrin Hilmi</span>
<nav><a href="{BEH}" target="_blank" rel="noopener">Behance</a><a href="{ART}" target="_blank" rel="noopener">ArtStation</a><a href="{IG1}" target="_blank" rel="noopener">Instagram</a><a href="{YT1}" target="_blank" rel="noopener">YouTube</a></nav>
<a class="egg" href="https://www.youtube.com/watch?v=okdI6zZf7SY" target="_blank" rel="noopener">Still not an engineer.</a></footer>
<div class="lb" role="dialog" aria-label="Image viewer"></div>
<script src="{root}assets/site.js?v={ASSET_V}" defer></script>
</body></html>'''

def card(p, i, root, cls='', with_cat=False):
    hv = f'<video muted loop playsinline preload="none" data-src="{root}{p["hover"]}"></video>' if p.get('hover') else ''
    cat = f' data-cat="{p["cat"]}"' if with_cat else ''
    return f'''<a class="card rv {cls}" href="{root}work/{p["slug"]}.html"{cat}>
<div class="media"><img loading="lazy" src="{root}{p["cover"]}" alt="{E(p["title"])}">{hv}<span class="view">View case ↗</span></div>
<div class="meta"><h3><span class="no">{i:02d}</span>{E(p["title"])}</h3><span class="tag mono mute">{E(p["tag"])}</span></div></a>'''

def write(path, s):
    if path.endswith('.html'):
        from cleanurls import clean_links, page_url  # clean URLs: about instead of about.html
        s = clean_links(s)
        s = s.replace('%%CANON%%', page_url(path))
        if path == '404.html':
            s = s.replace('<meta name="theme-color"', '<meta name="robots" content="noindex"><meta name="theme-color"', 1)
        if path in ('index.html', 'about.html'):
            s = s.replace('</head>', person_jsonld() + '\n</head>', 1)
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf8').write(s)

# ---------- index ----------
def build_index():
    by = {p['slug']: p for p in PROJECTS}
    layout = ['w8', 'w4 tall', 'w4 tall', 'w8', 'w6', 'w6', 'w6', 'w6']
    feat = FEATURED[:HOME_CAP]
    cards = ''.join(card(by[s], i + 1, '', layout[i % len(layout)]) for i, s in enumerate(feat))
    marquee = ''.join(f'<span class="logo-item {t}"><img src="assets/logos/{f}.svg" alt="{E(a)}" loading="lazy"></span>' for f, a, t in CLIENTS) * 2
    services = [('Motion Design', 'Campaign films, social cut-downs, UI and product animation, from storyboard to final render.'),
                ('3D & Environments', 'Hero props, product shots and full environments built in Blender and Unreal Engine.'),
                ('VFX & Compositing', 'FOOH, anamorphic billboards, CG integration and clean-up that holds up on a phone screen and a billboard.'),
                ('AR & Interactive', 'Face filters, portals and Web AR moments designed for scanning, playing and sharing.'),
                ('Pitch Visuals', 'Creative-approach decks, key visuals and moving mock-ups that help ideas win the room.'),
                ('Music & Sound Design', 'Original music, sound design and mixes that are built for the cut: every whoosh, hit and riser lands on the frame it should.'),
                ('Editing', 'Showreels, case-study films and edits with rhythm, cut by someone who also makes music.')]
    svc = ''.join(f'<li><span class="idx">{i+1:02d}</span><div><h4>{a}</h4><p>{b}</p></div></li>' for i, (a, b) in enumerate(services))
    tools = ['After Effects', 'Premiere Pro', 'Photoshop', 'Blender', 'Unreal Engine', 'DaVinci Resolve', 'Adobe Audition', 'FL Studio']
    plats = ['Social', 'AR / Web', 'Experiential', 'Broadcast & OOH', 'Gaming & Streaming', 'Pitch', 'Music releases']
    tl = [('2019', 'Graduated, B.Eng. Petroleum Engineering', 'Didn’t become an engineer'),
          ('2019 to 2021', 'Freelance VFX artist', 'Malaysian brands & clients'),
          ('2021 to 2024', 'Motion designer / video editor', 'UNIT9, global production company'),
          ('Now', 'Motion designer', 'Customlytics, app marketing agency, Berlin')]
    tlh = ''.join(f'<li><span class="mono acc">{a}</span><h4>{b}</h4><span class="mono mute">{colink(c)}</span></li>' for a, b, c in tl)
    s = head('Azrin Hilmi | Motion Designer, 3D & VFX Artist, Sound Designer', 'Portfolio of Azrin Hilmi, a motion designer, 3D/VFX artist, music producer and sound designer in Kuala Lumpur creating campaign visuals for LEGO, Nike, Ubisoft, Twitch, Universal and more.', '', 'Home', loader=True)
    s += f'''
<section class="hero">
<video class="loop" muted loop playsinline autoplay preload="auto" poster="assets/media/hero.jpg" src="assets/media/hero.mp4"></video>
<div class="eyebrow mono"><span class="acc">●</span><span>Motion Designer</span><span class="mute">/</span><span>3D &amp; VFX Artist</span><span class="mute">/</span><span>Kuala Lumpur, Malaysia</span></div>
<h1>I make <span class="scr" data-scramble>brands, games</span> and campaigns <span class="scr" data-scramble>move.</span></h1>
<div class="hero-foot"><p>Motion, 3D, VFX and sound for global brands. From AR filters and fake out-of-home films to interactive game worlds streamed live on Twitch.</p>
<a class="btn solid" href="#reel"><span class="dot"></span>Watch showreel</a></div>
<span class="scroll-cue mono mute">Scroll ↓</span>
</section>

<section class="clients" aria-label="Brands">
<p class="lbl mono mute">Brands I’ve made things move for</p>
<div class="marquee">{marquee}</div>
</section>

<section class="sec intro">
<div class="intro-grid"><span class="idx rv">( 01 ) Intro</span>
<p class="big rv">A petroleum engineer who never became one. <em>Instead I spent the last seven years turning big ideas into motion, 3D, VFX and sound that people stop scrolling for.</em></p></div>
<div class="stats">
<div class="stat rv"><div class="n"><span class="cnt" data-to="7">7</span><sup>+</sup></div><div class="l mono mute">Years in motion &amp; VFX</div></div>
<div class="stat rv"><div class="n"><span class="cnt" data-to="20">20</span><sup>+</sup></div><div class="l mono mute">Global brands</div></div>
<div class="stat rv"><div class="n"><span class="cnt" data-to="60">60</span><sup>+</sup></div><div class="l mono mute">Personal projects</div></div>
<div class="stat rv"><div class="n"><span class="cnt" data-to="4.6">4.6</span><sup>K</sup></div><div class="l mono mute">YouTube subscribers</div></div>
</div></section>

<section class="sec" id="work" style="padding-top:0">
<div class="sec-head rv"><h2>Selected work<sup>({len(feat):02d})</sup></h2><a class="btn" href="work.html">All projects <span class="arrow">↗</span></a></div>
<div class="grid">{cards}</div>
</section>

<section class="sec" id="reel" style="padding-top:0">
<div class="sec-head rv"><h2>Showreel<sup>(▶)</sup></h2><span class="idx">( 03 ) 2024</span></div>
<div class="reel-frame rv" data-yt="{REEL}" role="button" tabindex="0" aria-label="Play showreel"><img src="assets/img/reel.jpg" alt="Azrin Hilmi showreel"><span class="play">Play</span></div>
</section>

<section class="sec" style="padding-top:0">
<div class="sec-head rv"><h2>How can I help?</h2><span class="idx">( 04 ) Services</span></div>
<div class="help-grid">
<div class="rv"><p class="mono mute">Tools of the trade</p><div class="tags">{''.join(f'<span>{t}</span>' for t in tools)}</div>
<p class="mono mute" style="margin-top:36px">Made for</p><div class="tags">{''.join(f'<span>{t}</span>' for t in plats)}</div>
<p class="mono mute" style="margin-top:36px">Path so far</p><ul class="tl" style="margin-top:14px">{tlh}</ul></div>
<ul class="services rv">{svc}</ul>
</div></section>

<section class="sec" style="padding-top:0">
<div class="sec-head rv"><h2>Off the clock</h2><a class="btn" href="fun.html">Side Quests <span class="arrow">↗</span></a></div>
<div class="grid">
<a class="card w6 rv" href="fun.html#piano"><div class="media"><img loading="lazy" src="assets/yt/Vlsdi9NtZTo.jpg" alt="Piano channel"></div><div class="meta"><h3><span class="no">♪</span>Piano</h3><span class="tag mono mute">@azrin · 4.3K subs</span></div></a>
<a class="card w6 rv" href="fun.html#gaming"><div class="media"><img loading="lazy" src="assets/yt/KQ0yLSCLMiA.jpg" alt="Gaming channel"></div><div class="meta"><h3><span class="no">◎</span>Gaming</h3><span class="tag mono mute">@theshadybeanie</span></div></a>
</div></section>
'''
    s += contact_block() + foot('')
    write('index.html', s)

# ---------- work ----------
def build_work():
    counts = {c: sum(1 for p in PROJECTS if p['cat'] == c) for c in ('client', 'pitch', 'personal')}
    by = {p['slug']: p for p in PROJECTS}
    ordered = [by[s] for s in WORK_ORDER if s in by] + [p for p in PROJECTS if p['slug'] not in WORK_ORDER]
    top, rest = ordered[:WORK_CAP], ordered[WORK_CAP:]
    cards = ''.join(card(p, i + 1, '', 'w4' if i >= 3 else 'w4 tall', with_cat=True) for i, p in enumerate(top))
    more = ''.join(f'<li data-cat="{p["cat"]}"><a href="work/{p["slug"]}.html"><span class="mono acc">{i + 1 + WORK_CAP:02d}</span><b>{E(p["title"])}</b><span class="mute">{E(p["sub"])}</span><span class="mono mute">{E(p["tag"])}</span><span class="mono mute">{E(p["year"])}</span><span class="arrow">↗</span></a></li>' for i, p in enumerate(rest))
    more_html = f'<div class="more-work"><p class="mono mute">More projects</p><ul class="more-list">{more}</ul></div>' if rest else ''
    arch_rows = behance_archive()[3:]
    arch = ''.join(f'<a class="rv" href="{r["url"]}" target="_blank" rel="noopener"><div class="media"><img loading="lazy" src="{r["img"]}" alt="{E(r["title"])}"></div><p><span class="mono">{i+1:02d}</span>{E(r["title"])}</p></a>' for i, r in enumerate(arch_rows))
    s = head('Work | Azrin Hilmi', 'Selected motion, 3D, VFX and AR projects by Azrin Hilmi.', '', 'Work')
    s += f'''
<section class="phero"><h1>Work<sup>({len(PROJECTS):02d})</sup></h1>
<p>Client campaigns, creative-approach visuals for pitches, and the personal projects where I try things first. <span class="mute">Disclaimer: the big ideas aren’t always mine. I help bring them to life visually.</span></p></section>
<section class="wrap">
<div class="filters"><button class="on" data-f="all">All<sup>{len(PROJECTS)}</sup></button><button data-f="client">Client work<sup>{counts["client"]}</sup></button><button data-f="pitch">Pitch visuals<sup>{counts["pitch"]}</sup></button><button data-f="personal">Personal<sup>{counts["personal"]}</sup></button></div>
<div class="grid">{cards}</div>
{more_html}</section>
<section class="sec">
<div class="sec-head rv"><h2>Archive<sup>({len(arch_rows)})</sup></h2><a class="btn" href="{BEH}" target="_blank" rel="noopener">Behance <span class="arrow">↗</span></a></div>
<div class="archive collapsed" style="--cap:{ARCHIVE_PREVIEW}">{arch}</div>
<div style="margin-top:28px"><button class="btn archive-toggle" type="button" data-more="Show all {len(arch_rows)}" data-less="Show fewer">Show all {len(arch_rows)}</button></div></section>
'''
    s += contact_block() + foot('')
    write('work.html', s)

# ---------- project pages ----------
def gal_item(g):
    cls = ' '.join(c for c in ['half' if g.get('half') else '', 'vert' if g.get('vert') else ''] if c)
    cap = f'<figcaption><span class="mono acc">{E(g["time"])}</span> {E(g["cap"])}</figcaption>' if g.get('cap') else ''
    if g['type'] == 'video':
        return f'<figure class="{cls}"><video class="loop" muted loop playsinline preload="none" poster="../{g["poster"]}" data-src="../{g["src"]}"></video>{cap}</figure>'
    if g['type'] == 'film':
        return f'<figure class="film {cls}"><video controls playsinline preload="none" poster="../{g["poster"]}" src="../{g["src"]}"></video>{cap}</figure>'
    if g['type'] == 'embed':
        return f'<div class="embed"><iframe loading="lazy" src="{g["src"]}" allow="autoplay; fullscreen" allowfullscreen title="Project video"></iframe></div>'
    return f'<div class="{"half" if g.get("half") else ""}"><img loading="lazy" src="../{g["src"]}" alt=""></div>'

def funfact_html(p):
    ff = p.get('funfact')
    if not ff:
        return ''
    cells = ''
    for kind, src, cap in ff['items']:
        media = (f'<img loading="lazy" src="../{src}" alt="Azrin as a kid, {E(cap)}">' if kind == 'img'
                 else f'<video class="loop" muted loop playsinline preload="none" poster="../{src}.jpg" data-src="../{src}.mp4" aria-label="Azrin’s AI cameo in the film"></video>')
        cells += f'<figure class="rv">{media}<figcaption class="mono">{E(cap)}</figcaption></figure>'
    return f'<section class="funfact"><div class="ff-copy rv"><p class="mono acc">Easter egg</p><h3>{E(ff["title"])}</h3><p>{E(ff["text"])}</p></div><div class="ff-grid">{cells}</div></section>'

def build_projects():
    for i, p in enumerate(PROJECTS):
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        body = ''.join(f'<p>{E(b)}</p>' for b in p['body'])
        note = f'<p class="note">{PITCH_NOTE}</p>' if p['cat'] == 'pitch' else ''
        link = f'<a class="btn" style="margin-top:12px" href="{p["link"]}" target="_blank" rel="noopener">View on Behance <span class="arrow">↗</span></a>' if p.get('link') else ''
        gal = ''.join(gal_item(g) for g in p['gallery'])
        s = head(f'{p["title"]} | Azrin Hilmi', p['lede'], '../', 'Work')
        s += f'''
<section class="phero"><p class="mono mute" style="margin:0 0 20px">( {i+1:02d} ) {E(p["tag"])}</p><h1>{E(p["title"])}</h1><p>{E(p["sub"])}</p></section>
<div class="proj-meta mono mute"><div>Client<b>{E(p["client"])}</b></div>{f'<div>Year<b>{E(p["year"])}</b></div>' if p.get("year") else ''}<div>Role<b>{E(p["role"])}</b></div><div>Type<b>{ {"client":"Client work","pitch":"Creative approach","personal":"Personal"}[p["cat"]] }</b></div></div>
<section class="proj-body"><p class="lede rv">{E(p["lede"])}</p><div class="txt rv">{body}{note}{link}</div></section>
<section class="gallery">{gal}</section>
{funfact_html(p)}
<a class="next" href="{nxt["slug"]}.html"><p class="mono mute">Next project →</p><h3>{E(nxt["title"])}</h3></a>
'''
        if p['slug'] == 'personal-3d-motion':
            arch = ''.join(f'<a class="rv" href="{r["url"]}" target="_blank" rel="noopener"><div class="media"><img loading="lazy" src="../{r["img"]}" alt="{E(r["title"])}"></div><p><span class="mono">{j+1:02d}</span>{E(r["title"])}</p></a>' for j, r in enumerate(behance_archive()[3:]))
            s = s.replace('<a class="next"', f'<section class="sec"><div class="sec-head rv"><h2>The archive</h2></div><div class="archive">{arch}</div></section><a class="next"', 1)
        s += foot('../')
        write(f'work/{p["slug"]}.html', s)

# ---------- about ----------
def build_about():
    facts = ['Bachelor’s in Petroleum Engineering, 2019. Didn’t become an engineer.',
             'Met the cast of The Avengers after winning a random contest (receipts below ↓).',
             'Two years freelancing as a VFX artist for Malaysian brands.',
             'Three years as a motion designer & editor at UNIT9, an award-winning global production company.',
             'Now a motion designer at Customlytics, working with German brands like Telekom and Deutsche Bahn.',
             'Into sound and music. Mostly found on YouTube, playing piano.',
             'Plays piano for 4.3K people on YouTube and GTA for slightly fewer.',
             'Still not an engineer.']
    fl = ''.join(f'<li><span class="mono acc">{i+1:02d}</span><span>{colink(E(f))}</span></li>' for i, f in enumerate(facts))
    s = head('About | Azrin Hilmi', 'About Azrin Hilmi, motion designer, 3D and VFX artist, music producer and sound designer from Kuala Lumpur.', '', 'About')
    s += f'''
<section class="phero"><h1>Who’s<br>this guy?</h1></section>
<section class="wrap" style="padding-bottom:clamp(80px,10vw,140px)"><div class="about-grid">
<figure class="about-photo rv"><img src="assets/img/azrin-paris.jpg" alt="Azrin Hilmi holding a phone game controller in front of the Eiffel Tower"><figcaption class="mono">Eiffel Tower, Paris. Gaming, obviously</figcaption></figure>
<div class="about-copy">
<p class="lead rv">Hi, I’m Azrin, a motion designer and 3D/VFX artist from Kuala Lumpur who studied to drill for oil and ended up <em>making pixels move</em> instead.</p>
<p class="rv">I graduated in Petroleum Engineering in 2019, then took a hard left into visual effects. A random contest win that put me on a video call with Chris Evans, Sebastian Stan and Anthony Mackie didn’t hurt either. It reminded me that the stuff I loved watching was made by people, and I wanted to be one of them.</p>
<p class="rv">I spent two years freelancing as a VFX artist for Malaysian brands, then three years as a motion designer and editor at {colink('UNIT9')}, an award-winning global production company. There I worked alongside strategists, product designers, engineers, game experts, art directors and film directors on work for LEGO, Nike, Ubisoft, Twitch, Universal, Warner Bros., IBM and more: AR experiences, fake out-of-home films, interactive game worlds and a lot of pitch visuals that had to sell an idea in seconds.</p>
<p class="rv">Today I’m a motion designer at {colink('Customlytics')}, a Berlin app-marketing agency, animating campaigns and app-store creative for brands like Deutsche Telekom and Deutsche Bahn. On the side I’m pushing into AI filmmaking. My Dakar 2027 concept film was generated entirely with Seedance, then directed and cut like any other spot.</p>
<p class="rv">I’m also a big sound and music nerd. Sound design is half of what makes motion feel right to me, and when I’m not working I’m usually at the piano. Most of that ends up on my <a class="acc" href="{YT1}" target="_blank" rel="noopener">YouTube</a>.</p>
<p class="rv">I care about the boring-sounding parts that make motion feel right: timing, weight, and an edit that breathes. I build in Blender and Unreal, finish in After Effects and Resolve, and I’m happiest when a project mixes all of it.</p>
<p class="rv">Off the clock you’ll find me at the piano, in Vice City, or travelling with a controller clipped to my phone.</p>
<div class="trophy rv" role="note" aria-label="Bucket list trophy earned: Play 2025’s Game of the Year, Clair Obscur: Expedition 33, in front of the Eiffel Tower"><img class="tr-art" src="assets/img/e33-art.jpg" alt="" width="64" height="64"><span class="tr-txt"><span class="tr-title"><svg class="tr-cup" viewBox="0 0 16 20" width="13" height="16" aria-hidden="true"><defs><linearGradient id="trPlat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#cfd9e6"/><stop offset="1" stop-color="#8fa6c2"/></linearGradient></defs><path d="M3 1h10v3h2.2v1.6A3.4 3.4 0 0 1 12 9.1 4.6 4.6 0 0 1 9 11.6V14h2.4v1.8H4.6V14H7v-2.4A4.6 4.6 0 0 1 4 9.1 3.4 3.4 0 0 1 .8 5.6V4H3V1zm0 4.4H2.3v.3A1.9 1.9 0 0 0 3.2 7.3 5 5 0 0 1 3 6V5.4zm10 0V6a5 5 0 0 1-.2 1.3 1.9 1.9 0 0 0 .9-1.6v-.3H13z" fill="url(#trPlat)"/><rect x="3" y="17" width="10" height="2.2" rx=".6" fill="url(#trPlat)"/></svg>Bucket list trophy earned!</span><span class="tr-sub">Play 2025’s Game of the Year, Clair Obscur: Expedition 33, in front of the Eiffel Tower</span></span></div>
<div class="rv" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:8px"><a class="btn solid" href="#contact"><span class="dot"></span>Work with me</a><a class="btn" href="index.html#reel">Watch the reel</a></div>
<ul class="facts rv">{fl}</ul>
</div></div></section>
<section class="sec" id="avengers" style="padding-top:0">
<div class="sec-head rv"><h2>That time I met<br>the Avengers<sup>(true story)</sup></h2><span class="idx">( 02 ) Hollywood cameo</span></div>
<p class="rv avg-lede">I entered a random #TeamCap contest for <em>Captain America: Civil War</em> and somehow ended up on a video call with Chris Evans, Sebastian Stan and Anthony Mackie. Marvel even posted it. Proof below, because nobody believes me otherwise.</p>
<div class="avg-grid">
<figure class="rv"><div class="reel-frame" data-yt="4kbQjmiDgls" role="button" tabindex="0" aria-label="Play: Chris Evans, Sebastian Stan and Anthony Mackie win fans’ hearts"><img loading="lazy" src="assets/yt/4kbQjmiDgls.jpg" alt=""><span class="play">Play</span></div>
<figcaption><span class="mono acc">01</span> Chris Evans, Sebastian Stan &amp; Anthony Mackie Win Fans’ Hearts <span class="mono mute">via Marvel Entertainment</span></figcaption></figure>
<figure class="rv"><div class="reel-frame" data-yt="lBc9WQT732g" role="button" tabindex="0" aria-label="Play: Chris Evans video calls a Malaysian fan"><img loading="lazy" src="assets/yt/lBc9WQT732g.jpg" alt=""><span class="play">Play</span></div>
<figcaption><span class="mono acc">02</span> Chris Evans Video Calls A Malaysian Fan <span class="mono mute">via Mamak Sessions</span></figcaption></figure>
</div></section>
'''
    s += contact_block() + foot('')
    write('about.html', s)

# ---------- fun ----------
def vids_html(lst):
    return ''.join(f'<a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener"><div class="t"><img loading="lazy" src="assets/yt/{v}.jpg" alt=""></div><p>{E(t)}</p></a>' for v, t in lst)

def ig_html(user):
    if BEHOLD.get(user):
        return f'<div class="ig-grid" data-behold="{BEHOLD[user]}"></div>'
    items = ''.join(f'<blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/{p}/" data-instgrm-version="14"><a href="https://www.instagram.com/{p}/">View on Instagram</a></blockquote>' for p in IG_POSTS[user])
    return f'<div class="ig-grid">{items}</div>'

def build_fun():
    s = head('Side Quests | Azrin Hilmi', 'Piano covers, gaming clips and Instagram from Azrin Hilmi.', '', 'Side Quests')
    s += f'''
<section class="phero"><h1>Side<br>Quests<sup>(extra)</sup></h1><p>When the render queue is running, I’m at the piano or in a game. Here’s where that ends up.</p></section>
<section class="wrap">
<div class="chan" id="piano">
<div class="rv"><p class="mono mute">01 / Piano</p><h3>I like pressing<br>keys <span class="handle">@azrin</span></h3>
<p>Cinematic piano. Marvel themes, Laufey, X-Men and whatever’s stuck in my head at 3 a.m.</p>
<div class="stats2 mono mute"><div><b>4.35K</b>Subscribers</div></div>
<a class="btn solid" href="{YT1}?sub_confirmation=1" target="_blank" rel="noopener"><span class="dot"></span>Subscribe</a></div>
<div class="player rv"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/videoseries?list=UUgX8-X3Hy9neQsCcz_3EDEQ&rel=0" title="Latest piano uploads" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
<div class="vids rv">{vids_html(YT_PIANO)}</div>
</div>
<div class="chan" id="gaming">
<div class="rv"><p class="mono mute">02 / Gaming</p><h3>I like games<br><span class="handle">@theshadybeanie</span></h3>
<p>GTA chaos, Resident Evil first-timers and short clips of things going wrong.</p>
<a class="btn solid" href="{YT2}?sub_confirmation=1" target="_blank" rel="noopener"><span class="dot"></span>Subscribe</a></div>
<div class="player rv"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/videoseries?list=UUAc9lAX4KEHYfmTqNOiOThw&rel=0" title="Latest gaming uploads" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
<div class="vids rv">{vids_html(YT_GAME)}</div>
</div>
<div id="instagram">
<div class="ig-head rv"><h3>@theshadybeanie</h3><a class="btn" href="{IG1}" target="_blank" rel="noopener">Follow on Instagram <span class="arrow">↗</span></a></div>
{ig_html('theshadybeanie')}
<div class="ig-head rv"><h3>@azrinclips</h3><a class="btn" href="{IG2}" target="_blank" rel="noopener">Follow on Instagram <span class="arrow">↗</span></a></div>
{ig_html('azrinclips')}
</div>
<div class="chan chan-side" id="music">
<div class="rv"><p class="mono mute">03 / Stuff I wrote</p><h3>From the<br><span class="handle">archives</span></h3>
<p>Some things I wrote a while back.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn solid" href="{SPOT}" target="_blank" rel="noopener"><span class="dot"></span>Spotify</a><a class="btn" href="{APPLE}" target="_blank" rel="noopener">Apple Music <span class="arrow">↗</span></a></div></div>
<div class="rv music-embeds"><iframe loading="lazy" src="https://open.spotify.com/embed/artist/5kXXfUbkkZ1rOuRJvo94XW?theme=0" title="Azrin Hilmi on Spotify" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>
<iframe loading="lazy" src="https://embed.music.apple.com/us/album/elementary/1809824569" title="Elementary on Apple Music" allow="autoplay *; encrypted-media *; fullscreen *; clipboard-write" sandbox="allow-forms allow-popups allow-same-origin allow-scripts allow-storage-access-by-user-activation allow-top-navigation-by-user-activation"></iframe></div>
</div>
</section>
<script async src="https://www.instagram.com/embed.js"></script>
'''
    s += contact_block() + foot('')
    write('fun.html', s)

def person_jsonld():
    data = [{
        '@context': 'https://schema.org', '@type': 'Person', '@id': 'https://azrin.me/#azrin',
        'name': 'Azrin Hilmi', 'url': 'https://azrin.me/', 'image': 'https://azrin.me/assets/img/azrin-paris.jpg',
        'jobTitle': 'Motion Designer, 3D and VFX Artist',
        'worksFor': {'@type': 'Organization', 'name': 'Customlytics', 'url': 'https://customlytics.com/'},
        'homeLocation': {'@type': 'Place', 'name': 'Kuala Lumpur, Malaysia'},
        'email': 'mailto:' + EMAIL,
        'knowsAbout': ['Motion design', '3D', 'VFX', 'AR', 'AI filmmaking', 'Sound design', 'Video editing'],
        'sameAs': [BEH, ART, IG1, IG2, YT1, YT2, SPOT, APPLE]},
        {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Azrin Hilmi', 'url': 'https://azrin.me/',
         'author': {'@id': 'https://azrin.me/#azrin'}}]
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

def build_seo():
    import glob, datetime
    today = datetime.date.today().isoformat()
    pages = sorted(os.path.relpath(f, OUT) for f in glob.glob(os.path.join(OUT, '*.html')) + glob.glob(os.path.join(OUT, 'work', '*.html')))
    pages = [p for p in pages if p != '404.html']
    pri = {'index.html': '1.0', 'work.html': '0.9', 'about.html': '0.9', 'fun.html': '0.6'}
    urls = ''.join(f'<url><loc>https://azrin.me/{"" if p == "index.html" else p[:-5]}</loc><lastmod>{today}</lastmod><priority>{pri.get(p, "0.7")}</priority></url>' for p in pages)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: https://azrin.me/sitemap.xml\n')

def build_misc():
    write('CNAME', 'azrin.me\n')
    write('.nojekyll', '')
    write('assets/img/favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#141414"/><g font-family="Inter Tight, Inter, Arial, sans-serif" font-weight="800" font-size="27" letter-spacing="-1.6"><text x="9" y="41" fill="#ff4d1f" fill-opacity=".25">AH</text><text x="12.5" y="41" fill="#ff4d1f" fill-opacity=".5">AH</text><text x="16" y="41" fill="#efede8">AH</text></g></svg>')
    write('404.html', head('Not found | Azrin Hilmi', 'Page not found', '/', '') + '<section class="phero"><h1>404</h1><p>This frame didn’t render. <a class="acc" href="/">Back home →</a></p></section>' + foot('/'))
    write('README.md', '# azrin.me\n\nPortfolio of Azrin Hilmi. Static site served by GitHub Pages.\n\nAdding a project: add it to PROJECTS in build/build.py. HOME_CAP (6) limits the home page, WORK_CAP (12) limits big cards on the Work page and the rest become a compact list, ARCHIVE_PREVIEW (10) limits the Behance archive before Show all.\n\nRebuild pages: `python3 build/build.py` (set `AZ_EMAIL`, `BEHOLD_1`, `BEHOLD_2` env vars to add an email and live Instagram feeds).\n')

if __name__ == '__main__':
    build_index(); build_work(); build_projects(); build_about(); build_fun(); build_misc(); build_seo()
    print('built', len(PROJECTS), 'projects')
