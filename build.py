"""Builds the Taoism digital museum pages. Run: python3 build.py <site_dir>"""
import sys, pathlib

SITE = pathlib.Path(sys.argv[1])

PAGES = [
    # file, number, short nav label, title
    ("index.html", "", "Home", "The Way Through the Land"),
    ("origins.html", "1", "Origins", "Origins & Classification"),
    ("beliefs.html", "2", "Beliefs", "Beliefs & Lived Traditions"),
    ("landscape.html", "3", "Landscape", "Cultural Landscape & Architecture"),
    ("symbols.html", "4", "Symbols", "Symbols & Cultural Meaning"),
    ("diffusion.html", "5", "Diffusion", "Diffusion & World Distribution"),
    ("language.html", "6", "Language", "Language & Cultural Identity"),
    ("case-studies.html", "", "Case Studies", "Two Temples, Two Landscapes"),
    ("artifact.html", "", "Artifact", "The Artifact"),
    ("works-cited.html", "", "Works Cited", "Works Cited"),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,400&family=Noto+Serif+TC:wght@400;600&display=swap" rel="stylesheet">')


def nav(current):
    items = []
    for f, n, label, _ in PAGES:
        if f == "index.html":
            continue
        cur = ' aria-current="page"' if f == current else ""
        num = f'<span class="num">{n}</span>' if n else ""
        items.append(f'<li><a href="{f}"{cur}>{num}{label}</a></li>')
    return "\n".join(items)


def pager(current):
    files = [p[0] for p in PAGES]
    i = files.index(current)
    out = ['<nav class="pager" aria-label="Previous and next">']
    if i > 0:
        p = PAGES[i - 1]
        out.append(f'<a class="prev" href="{p[0]}"><span>Previous</span><strong>{p[3]}</strong></a>')
    if i < len(PAGES) - 1:
        p = PAGES[i + 1]
        out.append(f'<a class="next" href="{p[0]}"><span>Next</span><strong>{p[3]}</strong></a>')
    out.append("</nav>")
    return "\n".join(out)


def page(fname, title, body, head_extra="", scripts="", landing=False):
    progress = "" if landing else '<div class="progress" aria-hidden="true"></div>'
    pager_html = "" if landing else pager(fname)
    body_cls = ' class="landing"' if landing else ""
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | The Way Through the Land</title>
<script>document.documentElement.classList.add("js");</script>
{FONTS}
{head_extra}
<link rel="stylesheet" href="style.css">
</head>
<body{body_cls}>
<header class="masthead">
  <div class="masthead-inner">
    <a class="brand" href="index.html"><span class="seal">道</span><span class="brand-name">The Way Through the Land <em>· Taoism</em></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Sections</button>
    <nav class="nav" id="site-nav" aria-label="Exhibit sections"><ol>
{nav(fname)}
    </ol></nav>
  </div>
  {progress}
</header>
<main>
{body}
{pager_html}
</main>
<footer class="site-foot">A student exhibit for the Unit 3 "Culture in the Landscape" project. Image credits appear under each picture and on the <a href="works-cited.html">Works Cited</a> page. Motion effects inspired by <a href="https://github.com/DavidHDev/vue-bits">vue-bits</a> by DavidHDev (MIT).</footer>
<script src="motion.js"></script>
{scripts}
</body>
</html>
"""
    (SITE / fname).write_text(html, encoding="utf-8")


def head(kicker, title, dek, glyph, glyph_note):
    return f"""<header class="page-head">
  <div>
    <p class="kicker">{kicker}</p>
    <h1>{title}</h1>
    <p class="dek">{dek}</p>
  </div>
  <div class="glyph" aria-hidden="true">{glyph}<small>{glyph_note}</small></div>
</header>"""


def fig(src, alt, n, caption, credit, cls=""):
    return f"""<figure class="{cls}">
  <img src="images/{src}" alt="{alt}" loading="lazy">
  <figcaption><span class="fig">Fig. {n}</span>{caption}<span class="credit">{credit}</span></figcaption>
</figure>"""


# ---------------------------------------------------------------- LANDING
BAND_WORDS = [("道", "dào", "the Way"), ("無為", "wúwéi", "effortless action"), ("氣", "qì", "life energy"),
              ("陰陽", "yīnyáng", "balance of opposites"), ("德", "dé", "virtue, inner power"),
              ("山", "shān", "mountain"), ("洞天", "dòngtiān", "grotto-heaven")]
band_items = "".join(f'<span class="band-item"><span class="h">{h}</span><span class="p">{p}</span><span class="e">{e}</span></span>'
                     for h, p, e in BAND_WORDS)

home = f"""
<section class="cover" aria-label="Exhibit entrance">
  <div class="cover-img" style="background-image:url('images/wudang-zixiao-b.jpg')" role="img" aria-label="Purple Cloud Palace, a red-walled Taoist temple with green tile roofs, set against a forested mountain in the Wudang Mountains"></div>
  <canvas class="threads" aria-hidden="true"></canvas>
  <div class="cover-inner">
    <div>
      <p class="kicker">A digital exhibit · Culture in the Landscape</p>
      <h1>The Way <span class="accent-word">Through</span> the Land</h1>
      <p class="question">How does the Taoist idea of living in harmony with nature shape the places where people worship?</p>
      <p class="byline">Curated by <span class="todo">[Your name]</span></p>
      <div class="cover-actions">
        <a class="btn" href="origins.html" data-magnet>Enter the exhibit</a>
        <a class="btn btn-ghost" href="#intro">Read the introduction</a>
      </div>
    </div>
    <p class="cover-glyph" aria-hidden="true">道<small>dào · the Way</small></p>
  </div>
  <p class="cover-credit">Fig. 1 · Purple Cloud Palace, Wudang Mountains, Hubei. Photo: Gisling, CC BY 3.0, via Wikimedia Commons.</p>
</section>

<div class="band" aria-label="Key Taoist words">
  <div class="band-track">{band_items}{band_items.replace('class="band-item"', 'class="band-item" aria-hidden="true"')}</div>
</div>

<section class="intro" id="intro" aria-labelledby="intro-h">
  <h2 id="intro-h">Curator's introduction</h2>
  <div>
    <p>Taoism teaches people to live in step with the Dao, the natural Way of the universe. This exhibit asks how that idea shapes real places. You will find it in mountain temples built to follow the land, in symbols hung over doorways, and in old words written on temple gates.</p>
    <p>Taoism began in China more than 2,000 years ago. Emperors, priests, and migrants later carried it to Korea, Taiwan, and Southeast Asia. As you walk through the six galleries, watch for two patterns. Taoist sites tend to fit into nature instead of standing apart from it. And the tradition changes as it moves, but its Classical Chinese texts and its symbols stay easy to recognize.</p>
    <p class="sign">Start anywhere. The map in Gallery 5 ties the story together.</p>
  </div>
</section>

<section class="galleries" aria-labelledby="gal-h">
  <div class="galleries-head">
    <h2 id="gal-h">The six galleries</h2>
    <p>Pick a room, or walk through them in order.</p>
  </div>
  <div class="bento">
    <a class="tile t1" href="landscape.html"><img src="images/wudang-zixiao-a.jpg" alt="" loading="lazy"><span class="g" aria-hidden="true">山</span><span class="n">Gallery 3</span><span class="t">Cultural Landscape &amp; Architecture</span><span class="d">How the Wudang Mountains temples climb the slopes instead of flattening them.</span></a>
    <a class="tile t2" href="origins.html"><img src="images/laozi-ox.jpg" alt="" loading="lazy"><span class="g" aria-hidden="true">源</span><span class="n">Gallery 1</span><span class="t">Origins &amp; Classification</span><span class="d">Where and when Taoism began, and what kind of religion it is.</span></a>
    <a class="tile t3" href="beliefs.html"><img src="images/priests-qing.jpg" alt="" loading="lazy"><span class="g" aria-hidden="true">道</span><span class="n">Gallery 2</span><span class="t">Beliefs &amp; Lived Traditions</span><span class="d">Teachings, texts, festivals, and branches.</span></a>
    <a class="tile t4" href="symbols.html"><img class="contain" src="images/bagua.svg" alt="" loading="lazy"><span class="g" aria-hidden="true">象</span><span class="n">Gallery 4</span><span class="t">Symbols &amp; Meaning</span><span class="d">The yin-yang, the trigrams, and a flag.</span></a>
    <a class="tile t5" href="language.html"><img src="images/white-cloud.jpg" alt="" loading="lazy"><span class="g" aria-hidden="true">言</span><span class="n">Gallery 6</span><span class="t">Language &amp; Identity</span><span class="d">Words on a Beijing temple gate.</span></a>
    <a class="tile t6" href="diffusion.html"><img src="images/xingtian-a.jpg" alt="" loading="lazy"><span class="g" aria-hidden="true">流</span><span class="n">Gallery 5 · Interactive map</span><span class="t">Diffusion &amp; World Distribution</span><span class="d">Follow emperors, migrants, and translators as they carry Taoism from China to Korea, Taiwan, Southeast Asia, and beyond.</span></a>
  </div>
  <p class="also"><a href="case-studies.html">Case studies: Wudang and Taipei →</a> <a href="artifact.html">The student-made artifact →</a> <a href="works-cited.html">Works Cited →</a></p>
</section>

<aside class="endnote" aria-label="Closing words">
  <p class="h" lang="zh-Hant">千里之行，始於足下</p>
  <p>"A journey of a thousand miles begins beneath your feet." You made it to the end of the entrance hall, so the journey has started.<small>Daodejing, chapter 64</small></p>
</aside>
"""
page("index.html", "Home", home, landing=True)

# ---------------------------------------------------------------- 1 ORIGINS
origins = head("Gallery 1", "Origins &amp; Classification",
               "A short book, a long journey west, and a religion that is hard to fit into one category.",
               "源", "yuán · source") + f"""
<div class="prose">

<h2>Where and when it began</h2>
<p>Taoism's cultural hearth is the Central Plain of northern China, during the late Zhou dynasty. Tradition says its founder, Laozi, was born in the state of Chu, in what is now Luyi County, Henan. <span class="cite">(Britannica)</span></p>
<p>Scholars date the <i>Daodejing</i>, Taoism's core text, to around the 300s BCE. The oldest known copy is written on bamboo strips and was found in a tomb at Guodian, Hubei. <span class="cite">(Hansen)</span></p>
<p>Taoism as an organized religion came later, in a second hearth to the southwest. In 142 CE, Zhang Daoling founded the Way of the Celestial Masters in Sichuan. This movement added priests, rituals, and communities to the older philosophy. <span class="cite">(Pew Research Center, 2023)</span></p>

<div class="attrib">
  <span class="label">According to tradition</span>
  Laozi kept the archives at the Zhou royal court. When he saw the dynasty falling apart, he rode an ox west toward the frontier. A gatekeeper named Yin Xi asked him to write down his wisdom before he left. Laozi wrote the <i>Daodejing</i>, passed through the gate, and was never seen again.
</div>
<p>Historians treat this story as legend. There is little evidence that Laozi was one real person. Most scholars think several writers shaped the <i>Daodejing</i> over time. <span class="cite">(Hansen)</span></p>

{fig("laozi-ox.jpg", "Ink painting of an old bearded man riding an ox", 2,
     "<i>Laozi Riding an Ox</i>, painted by Zhang Lu during the Ming dynasty (1500s). The painter lived about 2,000 years after Laozi's traditional lifetime, which shows how long the westward-journey story stayed part of Chinese culture.",
     "Zhang Lu, public domain, via Wikimedia Commons.", "inset")}

<h2>What kind of religion is it?</h2>
<dl class="terms">
  <dt>Ethnic religion</dt>
  <dd>Taoism grew out of Chinese culture and is practiced mostly by Chinese people and the Chinese diaspora. It does not try to convert outsiders, which is the mark of an ethnic religion.</dd>
  <dt>View of the divine: debated</dt>
  <dd>Philosophical Taoism is close to nontheistic. The Dao is the natural order of things, not a god. Religious Taoism is polytheistic. Temples honor the Three Pure Ones, the Jade Emperor, and many local gods. So the label depends on which side of Taoism you look at. <span class="cite">(Hansen; Britannica)</span></dd>
</dl>
</div>
"""
page("origins.html", "Origins & Classification", origins)

# ---------------------------------------------------------------- 2 BELIEFS
beliefs = head("Gallery 2", "Beliefs &amp; Lived Traditions",
               "Simple ideas about nature and balance that show up in festivals, exercise, and daily choices.",
               "道", "dào · the Way") + f"""
<div class="prose">

<h2>Three core teachings</h2>
<h3>The Dao</h3>
<p>The Dao, or "Way," is the force behind everything in nature. It cannot be fully named or explained. People should follow it, the way water follows the shape of the land. <span class="cite">(Britannica)</span></p>
<h3>Wu wei</h3>
<p><i>Wu wei</i> means "non-action." It does not mean doing nothing. It means acting without forcing things, like a swimmer who moves with the current instead of fighting it. <span class="cite">(Hansen)</span></p>
<h3>Yin, yang, and qi</h3>
<p>Everything is made of two linked forces, yin and yang, and a life energy called <i>qi</i>. Good health and a good life come from keeping them in balance. This idea is behind tai chi, Chinese medicine, and feng shui.</p>

<h2>Sacred texts</h2>
<p>The <i>Daodejing</i> is a short book of 81 poems about the Dao and how to rule well. The <i>Zhuangzi</i> teaches through funny stories and odd characters. Religious Taoism also has the <i>Daozang</i>, a huge collection of scriptures and ritual guides that was printed in 1445. Priests use it to perform ceremonies, while most ordinary followers know the <i>Daodejing</i> best. <span class="cite">(Britannica)</span></p>

<h2>Two practices</h2>
<h3>The Ghost Festival (Zhongyuan Festival)</h3>
<p>On the 15th day of the seventh lunar month, families leave food and burn paper offerings for wandering spirits. Taoist priests lead rituals to help these spirits find peace. The festival shows the Taoist belief that the living and the dead stay connected and need balance. <span class="cite">(Pew Research Center, 2023)</span></p>
<h3>Jiao renewal rituals</h3>
<p>A <i>jiao</i> is a large community ceremony that can last several days. Priests chant scriptures and make offerings to renew the bond between a neighborhood and its gods. Temples often hold one when they are rebuilt or reach an anniversary, so the whole community takes part. <span class="cite">(Britannica)</span></p>

<h2>Two main branches</h2>
<p><b>Zhengyi</b> ("Orthodox Unity") comes from the Celestial Masters. Its priests can marry, live at home, and perform rituals for their community. It is strongest in southern China and Taiwan.</p>
<p><b>Quanzhen</b> ("Complete Perfection") was founded by Wang Chongyang in northern China in the 1100s. Its monks and nuns live in monasteries, do not marry, and eat a vegetarian diet. Quanzhen borrowed this monastic lifestyle partly from Buddhism, which was strong in the north at the time. Its headquarters is the White Cloud Temple in Beijing. <span class="cite">(Britannica)</span></p>

{fig("priests-qing.jpg", "Black-and-white photo of four Taoist priests in robes standing in a temple courtyard", 3,
     "Taoist priests at the White Cloud Temple in Beijing, late Qing dynasty (before 1912). As Quanzhen monks, they lived inside the temple instead of with families, which shows how the branch's rules shaped daily life.",
     "Unknown photographer, public domain, via Wikimedia Commons.", "side")}
</div>
"""
page("beliefs.html", "Beliefs & Lived Traditions", beliefs)

# ---------------------------------------------------------------- 3 LANDSCAPE
landscape = head("Gallery 3", "Cultural Landscape &amp; Architecture",
                 "In the Wudang Mountains, temples climb the slopes instead of flattening them.",
                 "山", "shān · mountain") + f"""
<div class="prose">

{fig("wudang-zixiao-b.jpg", "Purple Cloud Palace, a red-walled temple with green tile roofs, against a forested mountain", 4,
     "Purple Cloud Palace (Zixiao Gong), Wudang Mountains, Hubei Province, central China. Similar mountain temples appear across China, such as on Mount Qingcheng in Sichuan and Mount Longhu in Jiangxi.",
     "Photo: Gisling, CC BY 3.0, via Wikimedia Commons.", "wide")}

<h2>The site</h2>
<p>The Wudang Mountains have been a Taoist center since the Tang dynasty. In the early 1400s, the Ming emperor Yongle paid for a huge temple complex here. UNESCO added it to the World Heritage List in 1994. It calls the site the largest surviving imperial temple complex of the Ming dynasty. <span class="cite">(UNESCO)</span></p>

<h2>Two features and what they mean</h2>
<h3>1. Buildings follow the mountain</h3>
<p>The palaces and temples are spread among peaks, ravines, and gullies instead of being grouped in one flat area. <span class="cite">(UNESCO)</span> Builders cut terraces into the slopes and linked them with stone stairways. This fits the Taoist idea of working with nature instead of forcing it, which is <i>wu wei</i> applied to architecture.</p>
<h3>2. Long climbs between halls</h3>
<p>To reach the higher temples, visitors must climb steep stone steps. The climb is part of the pilgrimage. In Taoist belief, high mountains are closer to heaven and the immortals, so the walk up has spiritual meaning.</p>

{fig("wudang-zixiao-a.jpg", "Stone stairway leading up through trees to a temple gate", 5,
     "A stone stairway at Purple Cloud Palace. The steep path makes visitors slow down and climb, turning a visit into a small pilgrimage.",
     "Photo: liuzr99, CC BY-SA 2.0, via Wikimedia Commons.", "side")}

<h2>Connection to the environment</h2>
<p>Builders used local stone and timber from the surrounding forests. Because the land is steep, the complex grew as a chain of temples along a pilgrim road, not as a town. That settlement pattern still shapes how people move through the mountains today.</p>
</div>
"""
page("landscape.html", "Cultural Landscape & Architecture", landscape)

# ---------------------------------------------------------------- 4 SYMBOLS
symbols = head("Gallery 4", "Symbols &amp; Cultural Meaning",
               "Two designs about balance and change, one of which now flies over a whole country.",
               "象", "xiàng · image") + f"""
<div class="prose">

<figure class="pair">
  <div>
    <img src="images/taijitu.svg" alt="Black and white yin-yang symbol">
    <figcaption><span class="fig">Fig. 6</span>The taijitu, or yin-yang symbol.<span class="credit">Drawing by the curator.</span></figcaption>
  </div>
  <div>
    <img src="images/bagua.svg" alt="Octagon of eight three-line symbols around a yin-yang">
    <figcaption><span class="fig">Fig. 7</span>The bagua, eight trigrams around a yin-yang, in the "Earlier Heaven" order.<span class="credit">Drawing by the curator.</span></figcaption>
  </div>
</figure>

<h2>The taijitu (yin-yang)</h2>
<p>The dark half is yin: cool, quiet, and receptive. The light half is yang: warm, active, and bright. Each half holds a dot of the other, which means nothing is ever purely one or the other. The curved line shows that the two are always shifting. Taoists use the symbol on priests' robes and temple decorations. It also stands for the balance that tai chi and Chinese medicine try to keep.</p>

<h2>The bagua (eight trigrams)</h2>
<p>Each trigram is a stack of three lines, solid (yang) or broken (yin). The eight trigrams stand for basic forces like heaven, earth, fire, and water. They come from the <i>Yijing</i>, or <i>Book of Changes</i>. People use the bagua on feng shui compasses and hang small bagua mirrors over doors to block bad energy.</p>

<h2>How a symbol spread: Korea's flag</h2>
{fig("korea-flag.svg", "Flag of South Korea: a red and blue yin-yang circle with four black trigrams on a white field", 8,
     "The flag of South Korea, the Taegukgi. Its center is a red-and-blue taegeuk (yin-yang), and its corners hold four of the eight trigrams.",
     "Public domain, via Wikimedia Commons.", "inset")}
<p>Taoist ideas reached Korea from China, including through Tang dynasty contacts in the 600s. Over centuries, the yin-yang became part of Korean thought. In the 1880s, Korea adopted a flag built around it. The symbol changed color, from black and white to red and blue, and its meaning shifted from religion to national identity. Today it tells people "Korea" more than it tells them "Taoism."</p>
</div>
"""
page("symbols.html", "Symbols & Cultural Meaning", symbols)

# ---------------------------------------------------------------- 5 DIFFUSION
diffusion = head("Gallery 5", "Diffusion &amp; World Distribution",
                 "Emperors, migrants, and translators carried Taoism away from its hearth.",
                 "流", "liú · flow") + """
<div class="prose">

<div class="map-wrap">
  <p class="map-title">Map: The Spread of Taoism, 600s CE to Today</p>
  <div class="map-layout">
    <div>
      <div id="map" role="region" aria-label="Interactive map of Taoism's diffusion"></div>
      <p class="map-hint">Click any dot or arrow to learn what happened there. Dashed arrows are historical movement. Shaded areas are where Taoism is practiced today.</p>
    </div>
    <aside class="legend" aria-label="Map legend">
      <h4>Legend</h4>
      <ul>
        <li><span class="swatch-dot hearth"><span></span></span>Hearth</li>
        <li><span class="swatch-dot"><span></span></span>Important site (click)</li>
      </ul>
      <h4>Historical routes (dashed)</h4>
      <ul>
        <li><span class="swatch-line hier"></span>Hierarchical diffusion</li>
        <li><span class="swatch-line reloc"></span>Relocation diffusion</li>
        <li><span class="swatch-line stim"></span>Stimulus diffusion</li>
      </ul>
      <h4>Today (shaded)</h4>
      <ul>
        <li><span class="swatch-area strong"></span>Major area of practice</li>
        <li><span class="swatch-area light"></span>Smaller communities</li>
      </ul>
      <div class="info-panel" id="info" aria-live="polite">
        <span class="type">Select a place</span>
        <p>Click a dot or arrow on the map.</p>
      </div>
    </aside>
  </div>
</div>

<h2>How it spread</h2>
<h3>Tang dynasty emperors (hierarchical diffusion)</h3>
<p>The Tang emperors (618–907) shared Laozi's family name, Li, and claimed him as an ancestor. They paid for temples and gave Taoist texts official status. Ideas moved from the capital at Chang'an down to officials and then to ordinary people. The Tang court also sent Taoist priests and texts to the Korean kingdom of Goguryeo in the 600s. <span class="cite">(Britannica)</span></p>
<h3>Migrants from southern China (relocation diffusion)</h3>
<p>From the 1600s on, settlers from Fujian crossed to Taiwan, bringing their temple gods with them. In the 1800s, more migrants from Fujian and Guangdong settled in Malaysia and Singapore. They built temples in their new neighborhoods, so Taoist landscapes now appear wherever these communities settled. <span class="cite">(Britannica)</span></p>
<h3>Books and exercise (stimulus diffusion)</h3>
<p>Western translators began publishing the <i>Daodejing</i> in the 1800s, and it is now one of the most translated books in the world. Tai chi classes spread across North America and Europe. Many people adopted these ideas without becoming Taoists, which is what makes this stimulus diffusion.</p>

<h2>A cultural interaction that changed the map</h2>
<p>After 1949, mainland China's new government closed many temples, including the White Cloud Temple. During the Cultural Revolution (1966–1976), many more temples were damaged. Taiwan's temples stayed open, so Taiwan became a major center of Taoist practice. Since the 1980s, many mainland temples have reopened and been rebuilt. <span class="cite">(Britannica; Pew Research Center, 2023)</span></p>

<h2>Where Taoism is practiced today</h2>
<p>The main regions are mainland China, Taiwan, Hong Kong, Malaysia, and Singapore. Smaller communities live in Chinese neighborhoods in North America, Europe, and Australia.</p>
<p>In a 2023 survey, about 24% of adults in Taiwan said they were Daoist. <span class="cite">(Pew Research Center, 2024)</span> In mainland China, only a tiny share of adults call themselves believers in Taoism. Far more take part in practices tied to it. <span class="cite">(Pew Research Center, 2023)</span></p>
<p><b>Why there is no good world total:</b> Taoism blends with Chinese folk religion and Buddhism, and many people do not call these traditions a "religion." The number of Taoists changes a lot depending on how a survey asks the question.</p>
</div>
"""
LEAFLET_HEAD = ('<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" '
                'integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">')
LEAFLET_JS = ('<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" '
              'integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>\n'
              '<script src="world.js"></script>\n<script src="map.js"></script>')
page("diffusion.html", "Diffusion & World Distribution", diffusion, LEAFLET_HEAD, LEAFLET_JS)

# ---------------------------------------------------------------- 6 LANGUAGE
language = head("Gallery 6", "Language &amp; Cultural Identity",
                "One written language for the sacred texts, many spoken ones for daily life.",
                "言", "yán · words") + f"""
<div class="prose">

<h2>Focus community: Taipei, Taiwan</h2>
<p>About a quarter of Taiwan's adults identify as Daoist, so Taipei is a good place to see how language and religion meet. <span class="cite">(Pew Research Center, 2024)</span></p>

<h3>Sacred language: Classical Chinese</h3>
<p>The <i>Daodejing</i>, the <i>Zhuangzi</i>, and the ritual texts are written in Classical Chinese. It is a written language from ancient China that nobody speaks in daily life. Priests chant it in ceremonies, and it appears on temple plaques and scrolls.</p>
<h3>Everyday languages: Mandarin and Taiwanese Hokkien</h3>
<p>Most people in Taipei speak Mandarin, and many also speak Taiwanese Hokkien. So the sacred language and the everyday languages are different. Classical Chinese is formal and old, while Mandarin and Hokkien are used at home, at school, and in the market.</p>
<h3>Language family</h3>
<p>Classical Chinese, Mandarin, and Hokkien all belong to the <b>Sino-Tibetan</b> family, in its Sinitic (Chinese) branch.</p>

<h2>Language in the landscape</h2>
<figure class="wide">
  <img src="images/white-cloud.jpg" alt="Painted wooden gateway at the White Cloud Temple in Beijing with a blue plaque of four gold Chinese characters">
  <figcaption><span class="fig">Fig. 9</span>The decorated gateway (<i>pailou</i>) at the White Cloud Temple, Beijing. The blue plaque in the center reads 洞天勝境.<span class="credit">Photo: Gene Zhang, CC BY 2.0, via Wikimedia Commons.</span></figcaption>
</figure>
<div class="label-card">
  <div class="big">洞天勝境</div>
  <p class="rom">dòng tiān shèng jìng · read right to left on the plaque</p>
  <p><b>Language:</b> Classical Chinese, in traditional characters.<br>
  <b>Location:</b> White Cloud Temple, Xicheng District, Beijing.<br>
  <b>Meaning:</b> "Grotto-heaven, a wondrous realm." A <i>dongtian</i>, or grotto-heaven, is a sacred mountain cave that Taoists believed opened into a hidden paradise.</p>
  <p><b>What it shows:</b> Mainland China switched to simplified characters written left to right in the 1950s. This plaque keeps the older traditional characters and right-to-left order. The temple uses its writing to show it belongs to a long, unbroken tradition.</p>
</div>

<h2>How migration shaped language and practice</h2>
<p>Settlers from Fujian brought Hokkien and their local temple gods to Taiwan through relocation diffusion. Taiwan's temple culture grew from that Hokkien-speaking base. Later, many Mandarin speakers arrived after 1949. The two groups spoke differently, but they could read the same temple texts. Written Classical Chinese acted as a shared written language, almost a lingua franca of the temples. A Hokkien speaker and a Mandarin speaker pronounce 道 differently, but both read it as "the Way."</p>

<h2>Three words to know</h2>
<table class="side-by-side">
  <thead><tr><th>Word</th><th>Pinyin</th><th>Meaning and connection</th></tr></thead>
  <tbody>
    <tr><th class="han word">道</th><td>dào</td><td>"The Way." The natural order behind everything. The whole tradition is named after it: Taoism means "the teaching of the Way."</td></tr>
    <tr><th class="han word">無為</th><td>wúwéi</td><td>"Non-action" or "effortless action." Acting in harmony with nature instead of forcing results. It shows up in temple design that follows the land.</td></tr>
    <tr><th class="han word">氣</th><td>qì</td><td>"Breath" or "life energy." The energy that flows through bodies and places. Tai chi and feng shui both aim to keep qi flowing well.</td></tr>
  </tbody>
</table>
<p class="cite">Meanings checked against Hansen, "Daoism," and Britannica, "Daoism."</p>
</div>
"""
page("language.html", "Language & Cultural Identity", language)

# ---------------------------------------------------------------- CASE STUDIES
cases = head("Case studies", "Two Temples, Two Landscapes",
             "A mountain complex in central China and a city temple in Taipei show how Taoist practice adapts to place.",
             "比", "bǐ · compare") + """
<div class="prose">

<div class="compare">
  <figure>
    <h3>Wudang Mountains</h3>
    <p class="where">Hubei Province, China · rural mountains</p>
    <img src="images/wudang-zixiao-a.jpg" alt="Stone stairs through forest up to a temple gate at Wudang">
    <figcaption><span class="fig">Fig. 10</span>Stairway at Purple Cloud Palace.<span class="credit">Photo: liuzr99, CC BY-SA 2.0, via Wikimedia Commons.</span></figcaption>
  </figure>
  <figure>
    <h3>Xingtian Temple</h3>
    <p class="where">Taipei, Taiwan · dense city</p>
    <img src="images/xingtian-a.jpg" alt="Aerial view of Xingtian Temple surrounded by city streets, buses, and apartment towers in Taipei">
    <figcaption><span class="fig">Fig. 11</span>Xingtian Temple seen from above, surrounded by Taipei streets.<span class="credit">Photo: Liang SK, CC BY-SA 2.0, via Wikimedia Commons.</span></figcaption>
  </figure>
</div>

<table class="side-by-side">
  <thead><tr><th></th><th>Wudang Mountains</th><th>Xingtian Temple, Taipei</th></tr></thead>
  <tbody>
    <tr><th>Setting</th><td>Temples spread across steep peaks and valleys.</td><td>One compact temple on a city block, next to busy roads and a metro station.</td></tr>
    <tr><th>Architecture</th><td>Many halls on terraces, linked by long stairways. The climb is part of worship.</td><td>A single courtyard temple with curved roofs and carved dragons, built for crowds who come and go quickly.</td></tr>
    <tr><th>Who is honored</th><td>Zhenwu, the Perfected Warrior, a Taoist god of the north.</td><td>Guan Gong, a third-century general who became a god. Many Taiwanese temples mix Taoist, Buddhist, and folk traditions like this.</td></tr>
    <tr><th>Practice</th><td>Pilgrimage, monastic life, and martial arts training.</td><td>Quick daily visits, prayers, and fortune-telling by city workers.</td></tr>
    <tr><th>Environment</th><td>Builders followed the mountain's shape and used local stone and timber.</td><td>In 2014 the temple stopped incense and food offerings to cut air pollution and waste, the first major temple in Taiwan to do so. <span class="cite">(Lin and Lin)</span></td></tr>
  </tbody>
</table>

<h2>What the comparison shows</h2>
<p>Both sites apply the same idea: live in balance with your surroundings. At Wudang, that meant building with the mountain. In crowded Taipei, it meant changing an old practice to protect the air people breathe. The belief stayed the same, but the place changed how people carried it out.</p>

<figure class="inset">
  <img src="images/xingtian-c.jpg" alt="Front of Xingtian Temple with red doors, stone columns, and a curved roof with dragon figures" loading="lazy">
  <figcaption><span class="fig">Fig. 12</span>The main hall of Xingtian Temple. The courtyard in front once held large incense burners, which the temple removed in 2014.<span class="credit">Photo: Ellery, CC BY-SA 3.0, via Wikimedia Commons.</span></figcaption>
</figure>
</div>
"""
page("case-studies.html", "Case Studies", cases)

# ---------------------------------------------------------------- ARTIFACT
artifact = head("Artifact", "The Student-Made Artifact",
                "An original replica connected to the research in this exhibit.",
                "器", "qì · object") + """
<div class="prose">
<p><span class="todo">Swap the two drawings below for photos of your object, and change the label so it matches what you made.</span></p>

<figure class="pair">
  <div class="photo-slot"><img src="images/bagua.svg" alt="Stand-in drawing of a bagua plaque until the artifact photo is added"><figcaption><span class="fig">Photo 1</span><span class="todo">Replace this drawing with a full view of your artifact.</span></figcaption></div>
  <div class="photo-slot"><img src="images/taijitu.svg" alt="Stand-in drawing of the yin-yang center until the close-up photo is added"><figcaption><span class="fig">Photo 2</span><span class="todo">Replace this drawing with a close-up of one detail.</span></figcaption></div>
</figure>

<div class="museum-label">
  <p class="obj">Bagua Door Plaque</p>
  <p class="meta">Student-created replica · cardboard, paint, and a small mirror · <span class="todo">[year]</span></p>
  <p>This replica shows a bagua plaque, the eight-sided sign that many families hang above their front doors. Plaques like this are common on homes and shops in Taiwan, Hong Kong, and Singapore. The eight trigrams around the edge come from the <i>Book of Changes</i>, and the yin-yang in the center stands for balance. People believe the plaque turns away bad energy before it can enter the home. The design began in China, then traveled with migrants from Fujian and Guangdong to Taiwan and Southeast Asia through relocation diffusion. Today it marks Chinese neighborhoods around the world, so a small object on a doorway becomes part of the cultural landscape. The trigram order follows the "Earlier Heaven" arrangement.</p>
  <p class="src">Design informed by: Little, Stephen. <i>Taoism and the Arts of China</i>. Art Institute of Chicago, 2000.</p>
</div>
<p class="cite">Label word count: 118 words (the assignment asks for 100 to 150).</p>
</div>
"""
page("artifact.html", "The Artifact", artifact)

# ---------------------------------------------------------------- WORKS CITED
works = head("References", "Works Cited", "Sources in MLA format, followed by image credits and a contribution note.",
             "書", "shū · writing") + """
<div class="prose">
<h2>Sources</h2>
<ol class="works">
  <li>"Daoism." <i>Encyclopædia Britannica</i>, www.britannica.com/topic/Daoism. Accessed 8 Dec. 2026.</li>
  <li>Hansen, Chad. "Daoism." <i>The Stanford Encyclopedia of Philosophy</i>, edited by Edward N. Zalta and Uri Nodelman, Stanford University, 2025, plato.stanford.edu/entries/daoism/.</li>
  <li>Lin, Sean, and Lin Yi-chang. "'Green' Move Spurs Debate for Temples." <i>Taipei Times</i>, 26 Aug. 2014, www.taipeitimes.com/News/taiwan/archives/2014/08/26/2003598308.</li>
  <li>Little, Stephen, with Shawn Eichman. <i>Taoism and the Arts of China</i>. Art Institute of Chicago / University of California Press, 2000.</li>
  <li>Pew Research Center. "Confucianism, Taoism and Chinese Folk Religions." <i>Measuring Religion in China</i>, 30 Aug. 2023, www.pewresearch.org/religion/2023/08/30/confucianism-taoism-and-chinese-folk-religions/.</li>
  <li>Pew Research Center. "4 Facts about Religion and Diversity in Taiwan." 29 July 2024, www.pewresearch.org/short-reads/2024/07/29/4-facts-about-religion-and-diversity-in-taiwan/.</li>
  <li>UNESCO World Heritage Centre. "Ancient Building Complex in the Wudang Mountains." <i>UNESCO</i>, whc.unesco.org/en/list/705/. Accessed 8 Dec. 2026.</li>
</ol>

<h2>Image credits</h2>
<ol class="works">
  <li>Gene Zhang. <i>White Cloud Temple gateway</i>. 2006. Wikimedia Commons, CC BY 2.0, commons.wikimedia.org/wiki/File:WhiteCloudpic1.jpg.</li>
  <li>Gisling. <i>Purple Cloud Palace, Wudang Mountains</i>. Wikimedia Commons, CC BY 3.0, commons.wikimedia.org/wiki/File:武当山紫霄宫.JPG.</li>
  <li>liuzr99. <i>Purple Cloud Palace stairway</i>. Wikimedia Commons, CC BY-SA 2.0, commons.wikimedia.org/wiki/File:武当山紫霄宫_(14739988879).jpg.</li>
  <li>Liang SK. <i>Hsing Tian Kong</i>. 2012. Wikimedia Commons, CC BY-SA 2.0, commons.wikimedia.org/wiki/File:Hsing_Tian_Kong_20121003a.jpg.</li>
  <li>Ellery. <i>Xingtian Temple, Taipei</i>. 2006. Wikimedia Commons, CC BY-SA 3.0, commons.wikimedia.org/wiki/File:Xingtian_Temple-Taipei-Taiwan-P1010118.JPG.</li>
  <li>Zhang Lu. <i>Laozi Riding an Ox</i>. Ming dynasty. Wikimedia Commons, public domain, commons.wikimedia.org/wiki/File:Zhang_Lu-Laozi_Riding_an_Ox_(cropped).jpg.</li>
  <li>Unknown photographer. <i>Taoist Priests in White Cloud Temple, Beijing</i>. Qing dynasty. Wikimedia Commons, public domain, commons.wikimedia.org/wiki/File:Taoist_Priests_in_White_Cloud_Temple_Beijing_Qing_Dynasty.jpg.</li>
  <li><i>Flag of South Korea</i>. Wikimedia Commons, public domain, commons.wikimedia.org/wiki/File:Flag_of_South_Korea.svg.</li>
  <li>Map country outlines: Natural Earth, public domain, www.naturalearthdata.com.</li>
</ol>

<h2>Contribution note</h2>
<p><span class="todo">[Write 3 to 5 sentences in your own words about what you did: which sources you read, which sections you drafted or revised, how you built the artifact, and what you checked before submitting.]</span></p>
</div>
"""
page("works-cited.html", "Works Cited", works)

print("built", len(PAGES), "pages")
