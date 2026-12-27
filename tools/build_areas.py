#!/usr/bin/env python3
"""都県LP・市のページ・都県の記事・全国の入口・サイトマップをまとめて作る。

    python3 tools/build_areas.py

中身は tools/areas/ の prefs.py（都県と市）、articles.py（記事）、climate.json（気象庁の平年値）。
作られた HTML は直接直さず、中身のファイルを直して作り直す。
商品・画像・JS・CSS は chiba/ の下を全都県で共用する。
"""
import datetime, html, json, re, sys, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/areas"))
from prefs import PREFS, ORDER, FAQ_COMMON, KIND, CITY, VENUES  # noqa: E402
from articles import ARTICLES, CHECKED  # noqa: E402

SITE = "https://rent.pavilitas.co.jp"
A = "/chiba/"
LEARNED = json.loads((ROOT / "tools/areas/climate.json").read_text())
CITIES = {c["id"]: c for c in json.loads((ROOT / "chiba/data/areas.json").read_text())["areas"]}
CONF = json.loads(re.search(r"window\.SITE = (\{.*?\n\});", (ROOT / "chiba/assets/js/site-config.js").read_text(), re.S)[1])
TODAY = datetime.date.today().isoformat()
PUBLISHED = "2026-12-26"
SINGLE = {"shizuoka"}  # 県と市が同じ名前。市のページは作らず都県LPにまとめる
e = html.escape
BY_PREF = {v["pref"]: k for k, v in PREFS.items()}
GUIDES = [("event-tent-guide", None), ("generator-capacity", None), ("rain-plan", None), ("winter-kotatsu-fes", None),
          ("marche-booth-plan", None), ("natsumatsuri-checklist", None), ("christmas-market-hutte", None)]
GUIDE_PICK = {"tokyo": ["marche-booth-plan", "generator-capacity"], "kanagawa": ["event-tent-guide", "winter-kotatsu-fes"], "chiba": ["christmas-market-hutte", "marche-booth-plan"],
              "saitama": ["natsumatsuri-checklist", "generator-capacity"], "ibaraki": ["event-tent-guide", "marche-booth-plan"], "tochigi": ["winter-kotatsu-fes", "generator-capacity"],
              "gunma": ["event-tent-guide", "generator-capacity"], "yamanashi": ["natsumatsuri-checklist", "event-tent-guide"], "nagano": ["christmas-market-hutte", "winter-kotatsu-fes"], "shizuoka": ["rain-plan", "event-tent-guide"]}

MOTIF = {  # 題材の柄。色は都県の色、薄さは stroke-opacity で決める
 "ichimatsu": (56, "<path d='M0 0h28v28H0zM28 28h28v28H28z' fill='C' fill-opacity='.055'/>"),
 "seigaiha": (60, "<g fill='none' stroke='C' stroke-opacity='.09'><circle cx='30' cy='30' r='28'/><circle cx='30' cy='30' r='19'/><circle cx='30' cy='30' r='10'/><path d='M2 30a28 28 0 0 0-28 30M58 30a28 28 0 0 1 28 30M0 32a28 28 0 0 1 28 28M60 32a28 28 0 0 0-28 28M0 41a19 19 0 0 1 19 19M60 41a19 19 0 0 0-19 19'/></g>"),
 "asanoha": (64, "<g fill='none' stroke='C' stroke-opacity='.13'><path d='M32 0v64M0 16l64 32M64 16 0 48M0 16v32M64 16v32M32 0 0 16l32 16L64 16zM32 64 0 48l32-16 32 16zM0 16l21 16L0 48M64 16 43 32l21 16'/></g>"),
 "ume": (76, "<g fill='C' fill-opacity='.10'><circle cx='20' cy='12' r='6'/><circle cx='28' cy='18' r='6'/><circle cx='25' cy='27' r='6'/><circle cx='15' cy='27' r='6'/><circle cx='12' cy='18' r='6'/><circle cx='58' cy='50' r='5'/><circle cx='65' cy='55' r='5'/><circle cx='62' cy='63' r='5'/><circle cx='54' cy='63' r='5'/><circle cx='51' cy='55' r='5'/></g>"),
 "inazuma": (72, "<path d='M22 6 10 26h9l-5 16 16-22h-9l5-14zM58 38 46 58h9l-5 12 16-20h-9l5-12z' fill='C' fill-opacity='.10'/>"),
 "daruma": (76, "<g fill='C' fill-opacity='.11'><path d='M20 6c10 0 15 7 15 15S29 37 20 37 5 29 5 21 10 6 20 6zm0 6c-6 0-9 3-9 7s4 6 9 6 9-2 9-6-3-7-9-7z' fill-rule='evenodd'/><circle cx='16' cy='18' r='2'/><circle cx='24' cy='18' r='2'/><circle cx='56' cy='56' r='4'/></g>"),
 "budou": (76, "<g fill='C' fill-opacity='.10'><circle cx='14' cy='16' r='5'/><circle cx='25' cy='16' r='5'/><circle cx='36' cy='16' r='5'/><circle cx='19' cy='25' r='5'/><circle cx='31' cy='25' r='5'/><circle cx='25' cy='34' r='5'/><circle cx='55' cy='54' r='4'/><circle cx='64' cy='54' r='4'/><circle cx='59' cy='61' r='4'/></g>"),
 "yama": (90, "<g fill='none' stroke='C' stroke-opacity='.14' stroke-width='1.5'><path d='M0 40 20 14l12 15 10-9 18 20 10-10 20 10M14 22l6 4 5-5M0 84l18-20 14 14 12-18 16 22 12-8 18 10'/></g>"),
 "fuji": (96, "<g fill='none' stroke='C' stroke-opacity='.14' stroke-width='1.5'><path d='M8 42 36 12h14l28 30M31 18l5 5 6-4 6 5 6-6M0 60q12-8 24 0t24 0 24 0 24 0M0 72q12-8 24 0t24 0 24 0 24 0'/></g>"),
 "nanohana": (72, "<g fill='#e3b530' fill-opacity='.26'><circle cx='16' cy='12' r='4'/><circle cx='22' cy='18' r='4'/><circle cx='16' cy='24' r='4'/><circle cx='10' cy='18' r='4'/><circle cx='54' cy='46' r='4'/><circle cx='60' cy='52' r='4'/><circle cx='54' cy='58' r='4'/><circle cx='48' cy='52' r='4'/></g>"),
 "chochin": (84, "<g fill='#c80014' fill-opacity='.07'><ellipse cx='20' cy='22' rx='11' ry='13'/><path d='M14 6h12v3H14zM14 35h12v3H14z'/><ellipse cx='62' cy='60' rx='11' ry='13'/><path d='M56 44h12v3H56zM56 73h12v3H56z'/></g>"),
}


def shade(c, k):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(int(x * k) for x in (r, g, b))


def theme(color, motif):
    size, body = MOTIF[motif]
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}' viewBox='0 0 {size} {size}'>{body.replace('C', color) if motif not in ('nanohana', 'chochin') else body}</svg>"
    # 'C' の置き換えはパス命令の C（この柄では使わない）と衝突しない
    return (f"<style>:root{{--navy:{color};--navy-d:{shade(color, .62)};--navy-dd:{shade(color, .36)};--msize:{size}px;"
            f"--motif:url(\"data:image/svg+xml,{urllib.parse.quote(svg, safe=chr(39) + ' =:/')}\")}}</style>")


def head(title, desc, path, slug, ld, th, image="", kind="website", robots="", base=""):
    url = SITE + path
    img = SITE + (image or "/chiba/assets/img/fes/hub.jpg")
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
{f'<base href="{base}">' if base else ''}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{f'<meta name="robots" content="{robots}">' if robots else ''}<link rel="icon" href="{A}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Noto+Sans+JP:wght@400;500;700&family=Zen+Maru+Gothic:wght@700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}assets/css/style.css">
<script src="{A}assets/js/loader.js"></script>
{th}
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="フェスのレンタル">
<meta property="og:locale" content="ja_JP">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5NEP48GN3W"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-5NEP48GN3W",{{site_slug:"{slug}"}});gtag("config","G-K5C8WQFP3G",{{site_slug:"{slug}"}});</script>
<script defer src="{A}assets/js/track.js"></script>
</head>
"""


def tail(slug):
    cfg = A + "assets/js/site-config.js" if slug == "chiba" else f"/{slug}/site-config.js"
    return f"""<div id="site-footer"></div>
<script src="{cfg}"></script>
<script src="{A}data/products.js"></script>
<script src="{A}assets/js/icons.js"></script>
<script src="{A}assets/js/app.js"></script>
</body>
</html>
"""


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Pavilitas株式会社", "url": "https://pavilitas.co.jp/", "logo": SITE + "/chiba/assets/img/logo-h.png", "email": "biz@pavilitas.co.jp"}


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq) + "</div>"


def city_url(cid):
    p = BY_PREF[CITIES[cid]["pref"]]
    return f"/{p}/" if cid in SINGLE else f"/{p}/fes-{cid}.html"


def cities_of(slug):
    return [c for c in CITIES.values() if BY_PREF[c["pref"]] == slug]


def rec_table(rows, fold=5):
    def tr(r):
        return f'<tr><td>{e(r[0])}</td><td>{e(r[1])}<span class="v">{e(r[2])}</span></td></tr>'
    out = f'<table class="rec"><tbody>{"".join(map(tr, rows[:fold]))}</tbody></table>'
    if len(rows) > fold:
        out += f'<details class="recmore"><summary>ほか{len(rows) - fold}件の開催を見る</summary><table class="rec"><tbody>{"".join(map(tr, rows[fold:]))}</tbody></table></details>'
    return out


def climate(station):
    c = LEARNED[station]
    hi, lo, ra = max(c["high"]), min(c["low"]), sorted(c["rain"])[-2]
    row = lambda name, v, f: f"<tr><th>{name}</th>" + "".join(f'<td{f(x)}>{round(x)}</td>' for x in v) + "</tr>"
    t = '<table class="clim"><thead><tr><th>月</th>' + "".join(f"<th>{m}</th>" for m in range(1, 13)) + "</tr></thead><tbody>"
    t += row("最高℃", c["high"], lambda x: ' class="hot"' if x >= hi - 1.5 else "")
    t += row("最低℃", c["low"], lambda x: ' class="cold"' if x <= lo + 1 else "")
    t += row("雨mm", c["rain"], lambda x: ' class="wet"' if x >= ra else "") + "</tbody></table>"
    return t + f'<p class="src">{station}の平年値（1991〜2020年）。<a href="{e(c["url"])}" target="_blank" rel="noopener">気象庁</a>のデータから作成</p>'


def venue_table(ids):
    rows = [(v, cid) for cid in ids for v in VENUES.get(cid, [])]
    if not rows:
        return ""
    return ('<div class="tw"><table class="rec"><thead><tr><th>会場</th><th>受付の時期</th><th>申し込み方</th></tr></thead><tbody>' +
            "".join(f'<tr><td style="white-space:normal;min-width:7em"><a href="{e(v[3])}" target="_blank" rel="noopener" style="text-decoration:underline">{e(v[0])}</a></td><td style="min-width:8em">{e(v[1])}</td><td style="min-width:11em">{e(v[2])}</td></tr>' for v, _ in rows) + "</tbody></table></div>")


def col_meta(slug):
    """既存コラムの題名と画像を記事そのものから読む"""
    s = (ROOT / f"column/{slug}/index.html").read_text()
    t = html.unescape(re.search(r"<title>(.*?)</title>", s)[1]).replace("｜フェスのレンタル千葉", "")
    im = re.search(r'og:image" content="([^"]+)"', s)[1].replace(SITE, "")
    return t, im


def ccard(url, img, alt, tag, title, p=""):
    return (f'<a class="ccard" href="{url}"><img src="{img}" alt="{e(alt)}" width="480" height="270" loading="lazy"><div><span class="tag gold">{tag}</span><h2>{e(title)}</h2>' + (f"<p>{e(p)}</p>" if p else "") + "</div></a>")


def art_card(slug):
    a = ARTICLES[slug]
    return ccard(f"/column/{a['slug']}/", f"{A}assets/img/fes/{slug}.webp", PREFS[slug]["photo_alt"], "手続き", a["title"], a["desc"][:60] + "…")


def cards_for(slug):
    out = art_card(slug)
    for g in GUIDE_PICK[slug]:
        t, im = col_meta(g)
        out += ccard(f"/column/{g}/", im, "", "準備ガイド", t)
    return f'<div class="ccards">{out}</div>'


def pref_links(skip):
    return '<div class="arealinks">' + "".join(f'<a href="/{s}/">{PREFS[s]["short"]}</a>' for s in ORDER if s != skip) + "</div>"


FLOW = """<ol class="flow">
<li><b>商品を選ぶ</b><p>必要な備品を見積リストへ追加します。</p></li>
<li><b>見積を依頼</b><p>日程と会場を入力。レンタル料の概算はその場で出ます。</p></li>
<li><b>正式見積・ご予約</b><p>在庫と配送を確かめ、担当者から正式なお見積をお送りします。</p></li>
<li><b>お届け・設営</b><p>前日か当日の朝にお届け。設営スタッフも手配できます。</p></li>
<li><b>回収・お支払い</b><p>終了後に回収します。請求書払いに対応します。</p></li>
</ol>"""


def cta(name):
    return f"""<section class="cta"><div class="wrap">
  <div><h2>{e(name)}で開くイベントの備品、まとめてご相談ください。</h2><p>会場と来場の見込み、出店の数だけ決まっていれば、必要な備品をこちらで数えます。</p></div>
  <div class="cta-b"><a class="btn btn-gold" href="products.html">商品を選んで見積</a><a class="btn btn-line" href="contact.html">メールで相談する</a></div>
</div></section>
"""


def photo_credit(text):
    return f'<div class="ft" style="padding:0"><div class="wrap"><p class="photo-c">写真：{e(text)}（撮影 Pavilitas）</p></div></div>\n'


def build_lp(slug):
    p, a = PREFS[slug], ARTICLES[slug]
    chiba = slug == "chiba"
    cs = cities_of(slug)
    nven = sum(len(c["venues"]) for c in cs)
    faq = p["faq"] + FAQ_COMMON
    path = f"/{slug}/"
    img = f"/chiba/assets/img/fes/{slug}.jpg"
    name = "フェスのレンタル" + p["short"]
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": p["title"], "description": p["desc"], "inLanguage": "ja", "dateModified": TODAY, "primaryImageOfPage": SITE + img, "isPartOf": {"@id": SITE + "/#site"}},
        {"@type": "Service", "name": name, "serviceType": "イベント備品レンタル", "url": SITE + path, "image": SITE + img, "provider": {"@id": SITE + "/#org"},
         "areaServed": [{"@type": "AdministrativeArea", "name": p["pref"]}] + [{"@type": "City", "name": c["city"]} for c in cs]},
        crumbs([("フェスのレンタル", "/"), (name, path)]), faq_ld(faq)]}
    ctx = head(p["title"], p["desc"], path, slug, ld, theme(p["color"], p["motif"]) + f'\n<link rel="preload" as="image" href="{img[:-3]}webp" type="image/webp" fetchpriority="high">', img)
    cityc = "".join(f'<a href="{city_url(c["id"])}" style="--c:{c["color"]}"><b>{e(c["name"])}</b><small>{e("・".join(v[0] for v in c["venues"][:2]))}</small></a>' for c in cs if c["id"] not in SINGLE)
    if not cityc:  # 静岡：会場をそのまま出す
        c = cs[0]
        cityc = f'<div class="txt"><p>{e(c["city"])}の{e(c["venues"][0][0])}で開催しました。広い屋外の会場に、キッチンカーと屋台を並べた2日間です。</p></div>'
    zones = ('<section class="sec" id="area"><div class="wrap"><div class="sec-hd"><h2>千葉県の対応エリアと配送料</h2><p>片道の料金です。お届けと回収の往復で計算し、レンタル料が税別55,000円以上なら無料。店頭引取はレンタル料から10%割引します。</p></div><div class="area" id="zones"></div></div></section>\n'
             if chiba else "")
    deliv = ("" if chiba else f'<p style="text-align:center;font-size:14px;margin-top:18px">{p["pref"]}へは広域便でお届けし、終了後に回収します。配送料は会場と日時をうかがってお見積します。</p>')
    body = f"""<body class="lp" data-page="home">
<div id="site-header"></div>
<section class="fv"><img src="{img[:-3]}webp" alt="{e(p['photo_alt'])}" width="960" height="540" fetchpriority="high"><div class="wrap"><div class="in">
  <h1><small>{e(p['pref'])}のイベント備品レンタル</small>{e(p['catch'])}</h1>
  <p>{e(p['lead'])}</p>
  <div class="ctas"><a class="btn btn-gold" href="products.html">商品を選ぶ</a><a class="btn btn-line" href="#packs">パックを見る</a></div>
  <ul class="nums"><li><b>{len(p['rows'])}</b><i>回</i><br>開催・運営</li><li><b>{nven}</b><i>会場</i><br>公園・駅前など</li><li><b>3</b><i>日間</i><br>まで基本料金</li></ul>
</div></div></section>

<section class="sec"><div class="wrap">
  <div class="sec-hd"><h2>レンタルできる備品</h2><p>料金は税別・3日間まで。人件費は別にお見積します。</p></div>
  <div class="cats" id="cats"></div>
</div></section>

<section class="sec alt" id="record"><div class="wrap">
  <div class="sec-hd"><h2>{e(p['short'])}で開催・運営してきたイベント</h2></div>
  <div class="two"><div>{rec_table(p['rows'], 3 if chiba else 5)}</div><div><h3>会場のある地域から探す</h3>{f'<div class="cityc">{cityc}</div>' if cityc.startswith('<a') else cityc}</div></div>
</div></section>

<section class="sec" id="season"><div class="wrap">
  <div class="sec-hd"><h2>{e(p['season_h'])}</h2></div>
  <div class="two"><div class="txt">{''.join(f'<p>{e(t)}</p>' for t in p['season'])}</div><div>{climate(p['station'])}</div></div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-hd"><h2>{e(p['picks_h'])}</h2><p>{e(p['picks_p'])}</p></div>
  <div class="pgrid top4" data-ids="{','.join(p['picks'])}"></div>
  <p class="more"><a class="btn btn-ghost" href="products.html">すべての商品を見る</a></p>
</div></section>

<section class="sec" id="packs"><div class="wrap">
  <div class="sec-hd"><h2>主催者向けパック</h2><p>会場ひとつ分の備品を規模ごとにまとめました。数量はあとから変えられます。</p></div>
  <div class="packs" id="packs-list"></div>
</div></section>

<section class="sec alt" id="permit"><div class="wrap">
  <div class="sec-hd"><h2>{e(p['short'])}で開く前に出す届出</h2></div>
  <ol class="steps3">{''.join(f'<li><b>{e(h)}</b>{e(t)}</li>' for h, t in p['steps'])}</ol>
  <p class="more"><a class="btn btn-ghost" href="/column/{a['slug']}/">{e(p['short'])}の手続きと期限を見る</a></p>
</div></section>

{zones}<section class="sec" id="flow"><div class="wrap">
  <div class="sec-hd"><h2>ご利用の流れ</h2></div>
  {FLOW}{deliv}
</div></section>

<section class="sec alt" id="columns"><div class="wrap">
  <div class="sec-hd"><h2>主催者向けコラム</h2></div>
  {cards_for(slug)}
  <p class="more"><a class="btn btn-ghost" href="/column/">コラムをすべて見る</a></p>
</div></section>

<section class="sec" id="faq"><div class="wrap">
  <div class="sec-hd"><h2>よくあるご質問</h2></div>
  {faq_html(faq)}
  <h3 style="font-size:15px;color:var(--navy-d);margin:26px 0 10px;text-align:center">ほかの都県のフェスのレンタル</h3>{pref_links(slug).replace('class="arealinks"', 'class="arealinks" style="justify-content:center"')}
</div></section>

{cta(p['short'])}"""
    # 写真の説明はページの最下部にまとめる
    end = tail(slug).replace('<div id="site-footer"></div>\n', '<div id="site-footer"></div>\n' + photo_credit(p["photo_note"]))
    write(path + "index.html", ctx + body + end)


def build_city(c):
    cid, slug = c["id"], BY_PREF[c["pref"]]
    p, k, kind = PREFS[slug], CITY[cid], KIND[c["type"]]
    a = ARTICLES[slug]
    path = city_url(cid)
    rows = [r for r in p["rows"] if r[3] == cid]
    total = sum(v[1] for v in c["venues"])
    vn = "・".join(v[0] for v in c["venues"][:2])
    title = f"フェスのレンタル{c['name']}｜{c['city'] if c['city'] not in c['name'] else p['pref']}のイベント備品レンタル"
    desc = f"{c['pref']}{c['city']}でフェスやお祭り、マルシェを開く主催者向けのイベント備品レンタル。{vn}で開催してきた運営会社が、テント・客席・発電機をお届けします。会場の申し込みと保健所・消防の窓口もまとめました。"
    faq = [(f"{c['name']}の会場まで届けてもらえますか？", ("はい。千葉県内はエリア別の配送料でお届けし、終了後に回収します。" if slug == "chiba" else f"はい。{c['city']}へは広域便でお届けし、終了後に回収します。配送料は会場と日時をうかがってお見積します。")),
           ("食べ物を出すときはどこに相談しますか？", f"{k['food']}が窓口です。店の数と出すものが決まった段階で相談すると、必要な設備も一緒に決まります。"),
           ("設営も頼めますか？", "テント、ゲート、音響は設営スタッフを手配できます。人件費は人数と時間に応じて別にお見積します。")]
    ld = {"@context": "https://schema.org", "@graph": [ORG,
        {"@type": "Service", "name": "フェスのレンタル" + c["name"], "serviceType": "イベント備品レンタル", "url": SITE + path, "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "City", "name": c["city"], "containedInPlace": {"@type": "AdministrativeArea", "name": c["pref"]}}},
        crumbs([("フェスのレンタル", "/"), ("フェスのレンタル" + p["short"], f"/{slug}/"), (c["name"], path)]), faq_ld(faq)]}
    vt = venue_table([cid])
    near = [x for x in cities_of(slug) if x["id"] != cid]
    recs = f'<h2>{e(c["name"])}で開催・運営したイベント</h2>{rec_table(rows, 8)}' if rows else ""
    body = f"""<body class="lp" data-page="area">
<div id="site-header"></div>
<div class="phd"><div class="wrap"><p class="crumb"><a href="/">フェスのレンタル</a> ＞ <a href="/{slug}/">{p['short']}</a> ＞ {e(c['name'])}</p>
<h1 class="alogo"><img src="{A}assets/img/logos/fes-{cid}.png" alt="フェスのレンタル{e(c['name'])}" width="1200" height="156" style="height:clamp(26px,4.4vw,44px)"></h1><p style="color:var(--gray);margin-top:6px;font-size:14px">{e(c['pref'])}{e(c['city'])}のフェス・お祭り・マルシェの備品を、配送から回収まで</p></div></div>
<div class="wrap doc" style="max-width:1000px">
  <div class="area-hero"><div><span class="big">{total}</span><small>回</small><p>{e(c['city'])}内の会場での<br>開催・運営</p></div>
  <div><p style="margin:0 0 10px">{e(k['intro'])}</p><ul class="vlist">{''.join(f'<li><b>{e(v[0])}</b><span>{v[1]} 回</span></li>' for v in c['venues'])}</ul></div></div>
  <h2>{e(c['name'])}の会場づくりで気をつけること</h2>
  <p>{e(k['point'])}</p>
  <h2>{e(kind[0])}</h2>
  <p>{e(kind[1])}</p>
  <div class="pgrid" data-ids="{','.join(kind[2])}"></div>
  <p style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-gold" href="products.html">商品を選んで見積する</a><a class="btn btn-ghost" href="contact.html">{e(c['name'])}のイベントを相談する</a></p>
  {f'<h2>{e(c["name"])}の会場の申し込み</h2>{vt}' if vt else ''}
  <h2>食品と消防の窓口</h2>
  <table><tbody><tr><th>食品</th><td>{e(k['food'])}</td></tr><tr><th>消防</th><td>{e(k['fire'])}</td></tr></tbody></table>
  <p>{e(p['short'])}全体の期限と書類は「<a href="/column/{a['slug']}/" style="color:var(--navy);text-decoration:underline">{e(a['title'])}</a>」にまとめています。</p>
  <h2>{e(p['station'])}の気温と雨</h2>
  {climate(p['station'])}
  {recs}
  <h2>よくあるご質問</h2>
  {faq_html(faq)}
  <h2>近くの地域</h2>
  <div class="arealinks"><a href="/{slug}/">フェスのレンタル{p['short']}</a>{''.join(f'<a href="{city_url(x["id"])}">フェスのレンタル{e(x["name"])}</a>' for x in near)}<a href="/">すべての地域</a></div>
</div>
"""
    write(path, head(title, desc, path, slug, ld, theme(p["color"], p["motif"]), f"/chiba/assets/img/fes/{slug}.jpg") + body + tail(slug))


def build_article(slug):
    a, p = ARTICLES[slug], PREFS[slug]
    path = f"/column/{a['slug']}/"
    img = f"{A}assets/img/fes/{slug}.jpg"  # 自社イベントの実写
    cs = [c["id"] for c in cities_of(slug)]
    secs = a["body"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["title"], "description": a["desc"], "image": [SITE + img], "datePublished": PUBLISHED, "dateModified": TODAY, "inLanguage": "ja", "about": {"@type": "AdministrativeArea", "name": p["pref"]},
         "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path, "citation": [u for _, u in a["sources"]]}, ORG,
        crumbs([("フェスのレンタル", "/"), ("主催者向けコラム", "/column/"), (a["title"], path)]), faq_ld(a["faq"])]}
    y, m, d = CHECKED.split("-")
    body = f"""<body class="lp" data-page="column">
<div id="site-header"></div>
<div class="phd"><div class="wrap"><p class="crumb"><a href="/">フェスのレンタル</a> ＞ <a href="/column/">主催者向けコラム</a> ＞ <a href="/{slug}/">{p['short']}</a></p>
<h1 style="font-size:clamp(21px,3.4vw,30px);line-height:1.5">{e(a['title'])}</h1><p class="col-meta">手続き｜公開 {PUBLISHED}｜フェスのレンタル{p['short']} 編集部</p></div></div>
<article class="wrap doc">
<p style="font-weight:500;margin-top:0">{e(a['lead'])}</p>
<h2 id="ans">だれが、いつまでに、どこへ出すか</h2>
<div class="tw"><table class="rec ans"><thead><tr><th>手続き</th><th>出す人</th><th>時期</th><th>窓口</th></tr></thead><tbody>{''.join('<tr><td style="white-space:normal;min-width:8em">' + '</td><td style="min-width:6.5em">'.join(map(e, r)) + '</td></tr>' for r in a['table'])}</tbody></table></div>
<img class="col-hero" src="{img[:-3]}webp" alt="{e(p['photo_alt'])}" width="960" height="540" loading="lazy">
<div class="toc"><b>この記事の内容</b><ol>{''.join(f'<li><a href="{path}#s{i + 1}">{e(h)}</a></li>' for i, (h, _) in enumerate(secs))}<li><a href="{path}#items">用意する備品</a></li></ol></div>
{''.join(f'<h2 id="s{i + 1}">{e(h)}</h2>{t.replace("{venues}", venue_table(cs))}' for i, (h, t) in enumerate(secs))}
<h2 id="items">届出の図面に書き込む備品</h2>
<p>手洗い、テント、電源の位置と数は、保健所と消防署のどちらの図面にも書きます。借りるものが決まっていれば、寸法もそのまま写せます。</p>
<div class="pgrid" data-ids="{','.join(a['picks'])}"></div>
<p style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-gold" href="/{slug}/">フェスのレンタル{p['short']}を見る</a><a class="btn btn-ghost" href="contact.html">備品の数を相談する</a></p>
<h2 id="faq">よくある質問</h2>
{faq_html(a['faq'])}
<h2>あわせて読みたい</h2>
<ul>{''.join(f'<li><a href="/column/{g}/">{e(col_meta(g)[0])}</a></li>' for g in GUIDE_PICK[slug])}</ul>
<h2>出典</h2>
<ul style="font-size:13px">{''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in a['sources'])}</ul>
<p class="src">{y}年{int(m)}月{int(d)}日に確認した内容です。</p>
</article>
"""
    write(path + "index.html", head(a["title"], a["desc"], path, slug, ld, theme(p["color"], p["motif"]), img, "article", base=f"/{slug}/") + body + tail(slug).replace('<div id="site-footer"></div>\n', '<div id="site-footer"></div>\n' + photo_credit(p["photo_note"])))


FUNC = ["products", "product", "quote", "contact", "guide", "thanks", "company", "tokushoho"]


def build_config(slug):
    p = PREFS[slug]
    s = dict(CONF, slug=slug, pref=p["pref"], prefShort=p["short"], prefEn=p["en"], siteName="フェスのレンタル" + p["short"], siteNameEn="FES RENTAL " + p["en"], catch=p["catch"], lead=p["lead"],
             domain="rent.pavilitas.co.jp/" + slug, assetBase=A, office={"name": CONF["company"]["name"], "address": "", "hours": CONF["office"]["hours"]}, deliveryZones=[], venues=[], freeShippingThreshold=0, pickupDiscount=0,
             theme={"accent": "#e3b530", "primary": p["color"]}, checkoutEndpoint="", logo=f"{A}assets/img/logos/{p['logo']}.png")
    s["legal"] = dict(CONF["legal"], price="各商品ページに表示（税別表示、別途消費税10%）。配送料と、設営・撤去・運営スタッフの人件費は別途見積。", extra="配送料、延長料金、設営・撤去費（希望時）、燃料・消耗品、銀行振込の手数料。",
                      payment="銀行振込（請求書払い）", timing="請求書記載の期日まで。")
    write(f"/{slug}/site-config.js", "/* tools/build_areas.py が作る。直接直さない */\nwindow.SITE = " + json.dumps(s, ensure_ascii=False, indent=1) + ";\n")


def build_func(slug):
    """商品一覧・見積・問い合わせなど。千葉のページを元に、都県名と配送の説明だけを替える（検索には千葉版を出す）"""
    p = PREFS[slug]
    for f in FUNC:
        s = (ROOT / f"chiba/{f}.html").read_text()
        s = re.sub(r'(href|src)="(assets|data)/', rf'\1="{A}\2/', s)
        s = s.replace(f"{A}assets/js/site-config.js", f"/{slug}/site-config.js")
        s = s.replace("フェスのレンタル千葉", "フェスのレンタル" + p["short"]).replace("千葉県", p["pref"]).replace('site_slug:"chiba"', f'site_slug:"{slug}"')
        s = s.replace("例：千葉市美浜区", "例：" + cities_of(slug)[0]["city"])
        s = re.sub(r'<meta name="robots"[^>]*>\n', "", s)
        s = s.replace("</title>", '</title>\n<meta name="robots" content="noindex,follow">', 1)
        s = s.replace(f'content="{SITE}/chiba/{f}.html"', f'content="{SITE}/{slug}/{f}.html"')
        s = re.sub(r"<style>:root\{--navy.*?</style>", lambda _: theme(p["color"], p["motif"]), s)
        if f == "guide":
            s, n = re.subn(r'<p>配送料はエリア別.*?</p>\s*<div class="area" id="zones"[^>]*></div>', f'<p>{p["pref"]}へは広域便でお届けし、終了後に回収します。配送料は会場の場所と搬入の時間をうかがってお見積します。</p>', s, flags=re.S)
            assert n == 1
            s = s.replace("（配送料無料・店頭引取割引の対象外）", "")
        if f == "company":
            s, n = re.subn(r"\s*<tr><th>営業拠点</th>.*?</tr>", "", s)
            assert n == 1
        if f == "quote":
            s = s.replace("この内容で見積を依頼する（請求書払い）", "この内容で見積を依頼する")
        assert "千葉" not in s, (slug, f)
        write(f"/{slug}/{f}.html", s)


def patch_existing():
    """手で書かれた千葉の機能ページと既存コラムに、ローディング・canonical・OGPを足す（何度実行しても同じ結果）"""
    files = [ROOT / f"chiba/{f}.html" for f in FUNC] + [f for f in sorted((ROOT / "column").glob("*/index.html")) if f.parent.name not in {a["slug"] for a in ARTICLES.values()}] + [ROOT / "column/index.html"]
    for f in files:
        s = f.read_text()
        rel = "/" + str(f.relative_to(ROOT)).replace("index.html", "")
        if "loader.js" not in s:
            s = re.sub(r'(<link rel="stylesheet" href="(\S*?)assets/css/style\.css">)', rf'\1\n<script src="{A}assets/js/loader.js"></script>', s, count=1)
        if "--motif" not in s:
            s = s.replace("</head>", theme(PREFS["chiba"]["color"], "nanohana") + "\n</head>", 1)
        s = re.sub(r'<body data-page', '<body class="lp" data-page', s)
        if f.name == "product.html":  # 商品ごとの URL（?id=）は app.js が canonical を入れる
            s = re.sub(r'<link rel="canonical"[^>]*>\n?|<meta property="og:url"[^>]*>\n?', "", s)
        elif 'rel="canonical"' not in s:
            s = s.replace("</title>", f'</title>\n<link rel="canonical" href="{SITE}{rel}">', 1)
        if "og:url" not in s and f.name != "product.html":
            s = s.replace("</title>", f'</title>\n<meta property="og:url" content="{SITE}{rel}">', 1)
        if "og:image" not in s:
            s = s.replace("</title>", f'</title>\n<meta property="og:image" content="{SITE}/chiba/assets/img/fes/chiba.jpg">\n<meta name="twitter:card" content="summary_large_image">', 1)
        if f.stem in ("quote", "thanks") and 'name="robots"' not in s:
            s = s.replace("</title>", '</title>\n<meta name="robots" content="noindex,follow">', 1)
        f.write_text(s)


def patch_column_index():
    f = ROOT / "column/index.html"
    s = f.read_text()
    block = ('<!-- areas:start -->\n<h2 style="margin-top:0">都県別の手続き</h2>\n<div class="ccards" style="margin-bottom:36px">' + "".join(ccard(f"/column/{ARTICLES[k]['slug']}/", f"{A}assets/img/fes/{k}.webp", PREFS[k]["photo_alt"], PREFS[k]["short"], ARTICLES[k]["title"]) for k in ORDER) +
             '</div>\n<h2>備品と会場づくり</h2>\n<!-- areas:end -->\n')
    if "<!-- areas:start -->" in s:
        s = re.sub(r"<!-- areas:start -->.*?<!-- areas:end -->\n", lambda _: block, s, flags=re.S)
    else:
        i = s.index('<div class="ccards">')
        s = s[:i] + block + s[i:]
    f.write_text(s)


def build_hub():
    total = sum(len(v["rows"]) for v in PREFS.values())
    ncity = len(CITIES)
    title = "フェスのレンタル｜東京・関東近郊のイベント備品レンタル"
    desc = f"フェス・お祭り・マルシェの主催者向けイベント備品レンタル。テント・テーブル・発電機・音響・こたつ・ヒュッテを会場単位でお届けします。東京・神奈川・千葉・埼玉・茨城・栃木・群馬・山梨・長野・静岡の1都9県、{ncity}地域で開催してきた運営会社です。"
    faq = [("どの地域まで届けてもらえますか？", "東京、神奈川、千葉、埼玉、茨城、栃木、群馬、山梨、長野、静岡の1都9県にお届けしています。千葉県内はエリア別の配送料、そのほかの都県は会場をうかがってお見積します。"),
           ("都県によって料金は変わりますか？", "商品のレンタル料は同じです。会場までの距離で配送料だけが変わります。")] + FAQ_COMMON
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "name": "フェスのレンタル", "url": SITE + "/", "inLanguage": "ja", "publisher": {"@id": SITE + "/#org"}},
        {"@type": "ItemList", "name": "対応する都県", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": "フェスのレンタル" + PREFS[s]["short"], "url": f"{SITE}/{s}/"} for i, s in enumerate(ORDER)]}, faq_ld(faq)]}
    cards = "".join(f'<a class="prefc" href="/{s}/"><img class="im" src="{A}assets/img/fes/{s}.webp" alt="{e(PREFS[s]["photo_alt"])}" width="480" height="240" loading="lazy"><div><img class="lg" src="{A}assets/img/logos/{PREFS[s]["logo"]}.png" alt="フェスのレンタル{PREFS[s]["short"]}" loading="lazy"><p>{len(PREFS[s]["rows"])}回開催｜{e("・".join(c["name"] for c in cities_of(s)))}</p></div></a>' for s in ORDER)
    guide = "".join(ccard(f"/column/{g}/", col_meta(g)[1], "", "準備ガイド", col_meta(g)[0]) for g in ["event-tent-guide", "generator-capacity", "marche-booth-plan", "rain-plan"])
    price = [("ワンタッチテント 3m×3m", "9,900円"), ("ビアテーブル", "1,100円"), ("丸椅子", "220円"), ("発電機 2500W", "16,500円"), ("こたつセット", "5,500円"), ("ポータブルPAセット", "22,000円")]
    body = f"""<body class="lp" style="padding-bottom:0">
<header class="hd hubhd"><div class="wrap in"><a class="brand" href="/"><img class="slogo" src="{A}assets/img/logos/fes.png" alt="フェスのレンタル" width="900" height="156"><small class="by">by Pavilitas</small></a>
<nav style="margin-left:auto;display:flex;gap:18px;font-size:14px;font-weight:500"><a href="#prefs">地域</a><a href="/column/">コラム</a><a href="{A}company.html">会社案内</a></nav></div></header>
<section class="fv"><img src="{A}assets/img/fes/hub.webp" alt="夕暮れの会場に灯る赤い提灯と入口のトラス" width="960" height="540" fetchpriority="high"><div class="wrap"><div class="in">
  <h1><small>東京・関東近郊のイベント備品レンタル</small>フェスを開いてきた会社が、フェスの備品を貸しています。</h1>
  <p>テント、客席、電源、音響、こたつ、木の小屋まで。1都9県の会場に、必要な数を考えてお届けします。</p>
  <div class="ctas"><a class="btn btn-gold" href="#prefs">開催する都県を選ぶ</a></div>
  <ul class="nums"><li><b>{total}</b><i>回</i><br>開催・運営したイベント</li><li><b>{ncity}</b><i>地域</i><br>1都9県の会場</li></ul>
</div></div></section>
<section class="sec" id="prefs"><div class="wrap"><div class="sec-hd"><h2>開催する都県から選ぶ</h2><p>気候、会場、届出の決まりを都県ごとにまとめています。</p></div><div class="prefs">{cards}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-hd"><h2>レンタル料の例</h2><p>税別・3日間まで。全都県で同じ料金です。</p></div>
<table class="rec" style="max-width:560px;margin:0 auto"><tbody>{''.join(f'<tr><td style="white-space:normal;color:inherit;font-weight:500">{n}</td><td style="text-align:right;font-weight:700">{v}</td></tr>' for n, v in price)}</tbody></table></div></section>
<section class="sec"><div class="wrap"><div class="sec-hd"><h2>地域から探す</h2></div><div class="arealinks" style="justify-content:center">{''.join(f'<a href="{city_url(c["id"])}">{e(c["name"])}</a>' for s in ORDER for c in cities_of(s))}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-hd"><h2>都県ごとの届出と期限</h2></div><div class="arealinks" style="justify-content:center">{''.join(f'<a href="/column/{ARTICLES[s]["slug"]}/">{PREFS[s]["short"]}の手続き</a>' for s in ORDER)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-hd"><h2>主催者向けコラム</h2></div><div class="ccards">{guide}</div><p class="more"><a class="btn btn-ghost" href="/column/">コラムをすべて見る</a></p></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-hd"><h2>よくあるご質問</h2></div>{faq_html(faq)}</div></section>
<footer class="ft"><div class="wrap"><p>Pavilitas株式会社<br><a href="mailto:biz@pavilitas.co.jp">biz@pavilitas.co.jp</a></p><p style="margin-top:12px;display:flex;gap:16px;flex-wrap:wrap"><a href="{A}company.html">会社案内</a><a href="{A}company.html#privacy">個人情報の取り扱い</a><a href="{A}tokushoho.html">特定商取引法に基づく表記</a><a href="https://pavilitas.co.jp/" target="_blank" rel="noopener">Pavilitas 公式サイト</a></p><p class="photo-c">写真：当社が開催・運営したイベント（撮影 Pavilitas）</p></div></footer>
</body>
</html>
"""
    write("/index.html", head(title, desc, "/", "hub", ld, theme("#8c1c24", "chochin")) + body)


def stub(path, to, title):
    write(path, f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{e(title)}</title><link rel="canonical" href="{SITE}{to}"><meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to}"+location.search+location.hash)</script></head><body><p><a href="{to}">{e(title)}</a></p></body></html>\n')


def sitemap():
    old = {}
    f = ROOT / "sitemap.xml"
    if f.exists():
        old = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", f.read_text()))
    urls = ["/"] + [f"/{s}/" for s in ORDER] + [city_url(c["id"]) for s in ORDER for c in cities_of(s) if c["id"] not in SINGLE]
    urls += ["/column/"] + [f"/column/{ARTICLES[s]['slug']}/" for s in ORDER]
    urls += [f"/column/{d.parent.name}/" for d in sorted((ROOT / "column").glob("*/index.html")) if d.parent.name not in {a["slug"] for a in ARTICLES.values()}]
    urls += [f"/chiba/{x}.html" for x in ("products", "guide", "company", "contact")]
    body = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{old.get(SITE + u, TODAY) if u.startswith('/column/') and SITE + u in old else TODAY}</lastmod></url>\n" for u in urls)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f.write_text(xml + body + "</urlset>\n")
    # 以前に登録した /chiba/sitemap.xml も千葉の分だけで残す
    ch = "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls if u.startswith("/chiba/"))
    (ROOT / "chiba/sitemap.xml").write_text(xml + ch + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    return urls


def write(path, s):
    f = ROOT / path.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(re.sub(r"\n\n+", "\n\n", s))


def main():
    patch_existing()
    for s in ORDER:
        build_lp(s)
        build_article(s)
        if s != "chiba":
            build_config(s)
            build_func(s)
    for c in CITIES.values():
        old = f"/chiba/fes-{c['id']}.html"
        if c["id"] not in SINGLE:
            build_city(c)
        if city_url(c["id"]) != old:
            stub(old, city_url(c["id"]), "フェスのレンタル" + c["name"])
    stub("/chiba/areas.html", "/", "フェスのレンタル 地域から探す")
    patch_column_index()
    build_hub()
    print(len(sitemap()), "URLs in sitemap")


if __name__ == "__main__":
    main()
