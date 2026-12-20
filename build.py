#!/usr/bin/env python3
"""Build the NOM Yogurt static site into ./docs (GitHub Pages: branch main, folder /docs).

Run:  python3 build.py
Then: sh download-images.sh   (fetches the photos into docs/assets/)
"""
import html
import json
import os

SITE = "https://www.thenomyogurt.com"
# Path prefix for links. "/nom-site" while previewing at tonghiuting-hash.github.io/nom-site/.
# Set to "" once the thenomyogurt.com domain points at GitHub Pages, then rebuild.
BASE = "/nom-site"
NAME = "NOM Yogurt & Home Ideas"
ADDRESS = "臺北市中正區杭州南路一段11巷4號1樓"
HOURS = "週三～週日 11:00–19:00（週一、週二公休）"
PHONE_SHOW = "0979-806-330"
PHONE_TEL = "+886979806330"
EMAIL = "thenomyogurt@gmail.com"
RESERVE = "https://shop.ichefpos.com/store/EyvFV6Qw/reserve"
MAP = "https://share.google/BB1dP94f59fX98z4n"
LINE = "https://line.me/R/ti/p/@415fircn"
FB = "https://www.facebook.com/thenomyogurt"
IG = "https://www.instagram.com/thenomyogurt"

M = "https://static.wixstatic.com/media/ca8525_"
# local name -> (wix media id, extension)
IMAGES = {
    "hero.jpg": ("8792fd463c48434cbe1620d7b97c4d92", "jpeg"),
    "bowl.jpg": ("16a6bebcfaeb494ea67d8f29734f65e5", "jpeg"),
    "smoothie.jpg": ("847b622e68814857b1872f1563f82fcc", "jpg"),
    "bagel.jpg": ("dea4705f2ac149308c6cf8e5b6c32f49", "jpeg"),
    "croissant.jpg": ("dfbe3863280f451b948b17012f930699", "jpeg"),
    "sourdough.png": ("7d55ac2c6554469ea10aaf5cddea62db", "png"),
    "seasonal.jpg": ("021c3516cd124145832e1d8234d0c5dd", "jpeg"),
    # photos used elsewhere on the old site; not placed yet, kept for later use
    "extra-1.jpg": ("ed4cc10d0f9a40949ba6f49fe88d83ac", "jpeg"),
    "extra-2.png": ("7114a1bc0d8443f6b1367fb3fa52be52", "png"),
    "extra-3.jpg": ("c0b02a9ac69748278832a20d342be243", "jpeg"),
    "extra-4.jpg": ("d9fa20ec6e2745178e1a6e2aef1ab222", "jpeg"),
    "extra-5.jpg": ("917cfd34cddf44149fe8a8c7dbbf894d", "jpeg"),
    "extra-6.png": ("50c4aaf0e6de456b9c626a124a6533ff", "png"),
    "extra-7.jpg": ("f87054f8b68b4973b7cc65f22cfd837b", "jpg"),
    "extra-8.png": ("1d0fe5e132054ee8a56daea7f2890270", "png"),
    "extra-9.png": ("78744cf275954e3bb0039b5199279235", "png"),
    "extra-10.png": ("575b50f44b8f47a08a38f99eea8d8b05", "png"),
    "extra-11.jpg": ("bf7fb81784bc408a95a6a0719556b96c", "jpeg"),
}

NAV = [("/", "首頁"), ("/about/", "關於 NOM"), ("/menu/", "菜單"),
       ("/space/", "探索空間"), ("/contact/", "聯繫與預訂"), ("/faq/", "FAQ")]

E = html.escape


def blocks_html(blocks):
    out = []
    for kind, val in blocks:
        if kind == "h2":
            out.append(f"<h2>{E(val)}</h2>")
        elif kind == "h3":
            out.append(f"<h3>{E(val)}</h3>")
        elif kind == "p":
            out.append(f"<p>{E(val)}</p>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{E(i)}</li>" for i in val) + "</ul>")
        elif kind == "cta":
            out.append('<p class="cta">' + " ".join(
                f'<a class="btn" href="{E(h)}">{E(l)}</a>' for l, h in val) + "</p>")
        elif kind == "cards":
            cards = []
            for img, title, text in val:
                im = f'<img src="/assets/{img}" alt="{E(title)}" loading="lazy">' if img else ""
                cards.append(f'<article class="card">{im}<h3>{E(title)}</h3><p>{E(text)}</p></article>')
            out.append('<div class="cards">' + "".join(cards) + "</div>")
        elif kind == "faq":
            out.append("".join(
                f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in val))
    return "\n".join(out)


def cafe_ld():
    return {
        "@context": "https://schema.org",
        "@type": "CafeOrCoffeeShop",
        "name": NAME,
        "url": SITE + "/",
        "image": SITE + "/assets/hero.jpg",
        "telephone": PHONE_TEL.replace("+886", "+886-", 1),
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "杭州南路一段11巷4號1樓",
                    "addressLocality": "中正區", "addressRegion": "臺北市", "addressCountry": "TW"},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "11:00", "closes": "19:00"}],
        "servesCuisine": ["Brunch", "Yogurt", "Coffee"],
        "hasMenu": SITE + "/menu/",
        "sameAs": [FB, IG],
    }


def page(path, title, desc, h1, lead, blocks, ld=None, hero=False):
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == path else ""}>{E(l)}</a>' for h, l in NAV)
    ld_tags = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in (ld or []))
    hero_html = ('<img class="hero" src="/assets/hero.jpg" alt="NOM Yogurt 優格碗與早午餐" '
                 'width="2500" height="1330">') if hero else ""
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(NAME)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld_tags}
</head>
<body>
<header class="top"><a class="brand" href="/">NOM <span>Yogurt</span></a>
<nav>{nav}</nav><a class="btn small" href="{RESERVE}">預約訂位</a></header>
<main>
{hero_html}
<h1>{E(h1)}</h1>
<p class="lead">{E(lead)}</p>
{blocks_html(blocks)}
</main>
<footer>
<h2>Visit {E(NAME)}</h2>
<p>{E(ADDRESS)}<br>營業時間：{E(HOURS)}<br>
<a href="tel:{PHONE_TEL}">{PHONE_SHOW}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a href="{MAP}">地圖</a> · <a href="{LINE}">LINE</a> · <a href="{FB}">Facebook</a> · <a href="{IG}">Instagram</a></p>
<p class="small">© 2026 {E(NAME)}. 版權所有。</p>
</footer>
</body>
</html>
"""


FAQ = [
    ("NOM Yogurt & Home Ideas 位於哪裡？", "位於台北市中正區杭州南路一段11巷4號1樓，鄰近捷運善導寺站，步行約5分鐘。"),
    ("NOM Yogurt 有什麼特色餐點？", "提供特色優格碗、巴西莓優格碗、優格抹醬貝果、可頌烤蛋、酸種開放式三明治、鮮果優格果昔、咖啡及季節限定飲品。"),
    ("NOM Yogurt 的餐點價格是多少？", "自製優格碗 NT$195 起、優格果昔 NT$160 起、優格抹醬貝果 NT$280 起、可頌烤蛋 NT$310 起。實際價格以最新菜單為準。"),
    ("NOM Yogurt 有低消嗎？", "內用每人低消 NT$150，110 公分以下孩童免低消，另酌收10%服務費。"),
    ("NOM Yogurt 有用餐時間限制嗎？", "平日不限時；週末、國定假日及現場客滿時，用餐時間為120分鐘。"),
    ("NOM Yogurt 是寵物友善餐廳嗎？", "是的，歡迎攜帶寵物，店內採寵物不落地方式。"),
    ("NOM Yogurt 可以線上訂位嗎？", "可以透過線上訂位系統預約座位。六人以上的聚餐，歡迎致電 0979-806-330 洽詢。"),
    ("NOM Yogurt 的營業時間是什麼？", "週三至週日 11:00–19:00，週一及週二公休。特殊營業時間請留意官方最新公告。"),
    ("NOM Yogurt 可以舉辦私人聚會嗎？", "歡迎洽詢生日派對、好友小聚、手作工作坊、品牌活動及生活社群聚會。相關費用及安排依活動需求確認。"),
    ("NOM Yogurt 有提供家具選購服務嗎？", "NOM Home Ideas 結合店內家具展示與生活選物，歡迎透過官方 LINE 洽詢家具選購及代購服務。"),
]

PAGES = []

PAGES.append(dict(
    path="/", title="台北善導寺早午餐・優格咖啡廳｜NOM Yogurt & Home Ideas",
    desc="台北早午餐又有新選擇！善導寺站附近質感咖啡廳，提供招牌巴西莓優格碗、優格果昔、貝果、可頌烤蛋及全日早午餐。享受寬敞舒適空間，立即查看菜單及訂位。",
    h1="台北早午餐・優格咖啡廳", hero=True, ld=[cafe_ld()],
    lead="位於台北中正區，鄰近捷運善導寺站。從特色優格碗、全日早午餐到鮮果優格果昔，探索美食與生活選物的美好日常。",
    blocks=[
        ("cta", [("探索菜單", "/menu/"), ("查看地圖", MAP), ("預約訂位", RESERVE)]),
        ("h2", "探索我們的台北早午餐菜單"),
        ("cards", [
            ("bowl.jpg", "NOM Yogurt 特製優格碗", "濃郁滑順的優格，搭配繽紛水果、堅果與香脆配料。從招牌巴西莓、莓果花園到抹茶焙茶，多款特色風味及自由配搭選擇。"),
            ("smoothie.jpg", "NOM Yogurt 招牌優格果昔", "濃郁滑順的優格，搭配繽紛水果與自然果香。從單一口味、雙拼到三拼，自由調配喜愛的水果組合。"),
            ("croissant.jpg", "可頌烤蛋系列", "金黃酥香的可頌內藏柔嫩烤蛋，搭配香烤雞排、煙燻牛肉或煙燻鮭魚。"),
            ("seasonal.jpg", "季節限定", "以當季食材與創意靈感，打造期間限定的特色餐點與飲品。"),
        ]),
        ("h2", "在城市裡，找到屬於自己的生活節奏"),
        ("p", "藏身於台北市中正區杭州南路的巷弄裡，NOM Yogurt & Home Ideas 是一間結合特色優格、質感早午餐、咖啡與家居生活選物的風格咖啡廳。"),
        ("p", "我們相信，美好的生活不一定需要特別的理由。有時候，一份用心準備的餐點、一杯喜愛的咖啡，或是與朋友自在相聚的午後，就足以讓平凡的日常變得不一樣。"),
        ("p", "從招牌優格碗、優格果昔、特製優格抹醬貝果，到可頌烤蛋、酸種開放式三明治與特色義大利麵，我們希望以豐富而細膩的美味，陪伴你的每一個日常時刻。"),
        ("h2", "精選家居設計"),
        ("p", "探索我們精心挑選的家具與生活用品，將舒適空間與美味飲食完美結合，為您的家注入溫馨與藝術感。"),
        ("cta", [("探索空間與設計", "/space/")]),
        ("h2", "讓美好日常，從 NOM Yogurt 開始"),
        ("p", "不只是一間咖啡廳，更是一個分享美食、生活與靈感的地方。收藏 NOM Yogurt，約上好友，下一次的美食約會就從這裡開始。"),
        ("cta", [("預約訂位", RESERVE), ("加入 LINE", LINE), ("聯繫我們", "/contact/")]),
    ]))

PAGES.append(dict(
    path="/about/", title="關於 NOM Yogurt & Home Ideas｜台北生活風格優格咖啡廳",
    desc="認識 NOM Yogurt & Home Ideas，一個結合特色優格美食、全日早午餐、咖啡、設計家具及生活社群的台北中正區生活空間。從美食出發，探索家居設計與人之間的美好連結。",
    h1="認識 NOM Yogurt｜Who We Are",
    lead="不只是一間咖啡廳，更是一個讓人與人相遇的生活空間。",
    blocks=[
        ("p", "NOM Yogurt & Home Ideas 是一間位於台北市中正區、鄰近捷運善導寺站的生活風格咖啡廳，結合特色優格美食、質感早午餐、咖啡、家居生活選物與社群交流。"),
        ("p", "我們相信，美食不只是日常所需，空間不只是停留的地方，它們更是連結人與人、分享想法與創造美好回憶的媒介。"),
        ("p", "在 NOM，我們希望透過共同的生活興趣，讓喜愛美食、咖啡、設計、家居美學及不同生活文化的人們相遇。從美食開始，因共同的熱愛而相遇，讓生活有更多可能。"),
        ("h2", "品牌故事｜Our Story"),
        ("h3", "Good Food. Thoughtful Living. Meaningful Connections."),
        ("p", "在忙碌的城市生活中，我們有許多與世界保持聯繫的方式，卻不一定有足夠的時間與身邊的人真正交流。NOM 的誕生，源自我們對美食、空間設計、生活美學及人與人之間真誠連結的喜愛。"),
        ("p", "透過一頓美食、一杯咖啡或一次不經意的對話，讓原本陌生的人有機會認識彼此、交換想法、分享經驗。在這裡，你可以享受一個人的自在，也可以與志同道合的人分享生活中的熱愛。"),
        ("h2", "三大品牌理念｜Three Concepts, One Lifestyle"),
        ("cards", [
            (None, "建立連結 Connect More", "讓擁有共同興趣與相似生活態度的人們相遇，透過交流、分享與相互啟發，建立有溫度、有歸屬感的生活社群。"),
            (None, "感受生活 Live Well", "將家具、空間設計與家居生活選物融入咖啡廳，分享對生活美學的熱愛。"),
            (None, "享受美食 Eat Well", "以優格為靈感，從特色優格碗、優格抹醬貝果、可頌烤蛋、義大利麵延伸到咖啡飲品，讓每個日常都值得期待。"),
        ]),
    ]))

PAGES.append(dict(
    path="/menu/", title="NOM Yogurt 全日菜單｜台北優格碗、早午餐、貝果與咖啡",
    desc="探索台北中正區 NOM Yogurt 菜單，提供巴西莓優格碗、特製優格抹醬貝果、可頌烤蛋、酸種三明治、鮮果優格果昔及特色咖啡飲品。",
    h1="NOM Yogurt 台北中正區特色早午餐與優格輕食菜單",
    lead="從清爽的特色優格碗、豐盛的早午餐，到一杯喜愛的咖啡，每一款餐點都為不同的生活時刻而準備。",
    blocks=[
        ("h2", "全日菜單 All Day Menu"),
        ("p", "位於台北市中正區善導寺站附近，提供全日早午餐、招牌巴西莓優格碗、優格抹醬貝果、可頌烤蛋、酸種開放式三明治、特色義大利麵及咖啡飲品。價格範例：自製優格碗 NT$195 起、優格果昔 NT$160 起、優格抹醬貝果 NT$280 起、可頌烤蛋 NT$310 起（實際價格以店內最新菜單為準）。"),
        ("cards", [
            ("bowl.jpg", "特製優格碗 Yogurt Bowl", "以滑順濃郁的優格為基底，搭配繽紛水果、香脆燕麥、可可脆與精選堅果。從清新莓果、楓糖堅果、濃郁巧克力、雙重茶香，到招牌巴西莓優格碗；也可自由選擇優格基底及配料。"),
            ("bagel.jpg", "優格抹醬貝果 Bagel with Yogurt Spread", "以特製優格抹醬取代傳統抹醬，搭配帶有嚼勁的貝果及豐富鹹食內餡，有煙燻鮭魚、雞胸肉、煙燻牛肉起司。"),
            ("croissant.jpg", "可頌烤蛋 Croissant Baked Eggs", "金黃酥香的可頌包裹著香嫩烤蛋，有香烤雞排、煙燻牛肉、煙燻鮭魚可選。"),
            ("sourdough.png", "酸種開放式三明治 Sourdough Open Sandwich", "帶有獨特麥香與微微酸韻的酸種麵包，搭配帕瑪火腿、或煙燻鮭魚與酪梨等精選食材與時令水果。"),
            ("smoothie.jpg", "招牌優格果昔 Yogurt Smoothie", "優格與不同水果的自然果香融合，從酸甜莓果、香濃芒果到柔滑酪梨與香蕉，可選單一或自由混搭。"),
            ("seasonal.jpg", "季節限定 Seasonal Drinks", "隨季節更迭推出期間限定的特色飲品，從濃郁甜蜜的咖啡風味到清新果香與細緻茶韻。"),
        ]),
        ("cta", [("預約訂位", RESERVE)]),
    ]))

PAGES.append(dict(
    path="/space/", title="探索 NOM Yogurt 空間｜台北聚餐咖啡廳、包場與手作工作坊",
    desc="探索善導寺站附近的 NOM Yogurt 台北聚餐咖啡廳，結合設計家具、寬敞舒適座位及特色優格早午餐。適合朋友聚餐、下午茶、約會、生日聚會及手作工作坊，歡迎線上訂位或洽詢活動。",
    h1="探索 NOM Yogurt 空間｜台北聚餐咖啡廳",
    lead="位於台北中正區杭州南路巷弄中，結合寬敞用餐空間、設計家具與特色早午餐，提供不同於傳統咖啡廳的生活風格體驗。",
    blocks=[
        ("p", "無論是朋友聚餐、午後約會、生日小聚，或一個人享受咖啡時光，都能在 NOM 找到自在舒適的角落。店內提供寵物不落地的友善用餐環境，並歡迎私人聚會及品牌合作洽詢。"),
        ("h2", "不只是一間咖啡廳｜Find Your Moment"),
        ("cards", [
            (None, "一個人的自在時光", "一本喜愛的書、一杯香醇咖啡，或是一碗清爽優格，為自己留下一點時間，好好享受當下。"),
            (None, "與好友相聚的午後", "寬敞舒適的座位、多元的餐點選擇，讓好友聚餐、生日小聚與午後聊天都更加自在。"),
            (None, "兩個人的美好約會", "從悠閒早午餐到午後咖啡，與喜歡的人分享美食與生活中的小故事。"),
            (None, "志同道合的美好相遇", "從美食、藝術、旅行到生活設計，在 NOM 分享想法、認識新朋友並探索更多生活可能。"),
        ]),
        ("h2", "私人聚會與包場活動｜Plan ahead your event"),
        ("cards", [
            (None, "手作體驗與創意工作坊", "我們歡迎獨立品牌、藝術創作者、設計師與社群組織，一起探索跨界合作，包括品牌快閃、藝術展覽、手作工作坊與新品發表。"),
            (None, "小型私人聚會", "無論是生日派對、好友聚餐、家庭聚會，還是值得紀念的特別日子，NOM 都希望成為承載美好回憶的空間。"),
            (None, "社群聚會與主題交流", "美食探索、閱讀分享、旅行故事、藝術設計、語言交流，歡迎在 NOM 發起屬於你的社群活動。"),
        ]),
        ("cta", [("預約包場／洽詢", "/contact/"), ("LINE 洽詢", LINE)]),
    ]))

PAGES.append(dict(
    path="/contact/", title="NOM Yogurt 訂位・營業時間・交通資訊｜善導寺咖啡廳",
    desc="立即預約 NOM Yogurt 台北中正區早午餐及咖啡廳座位。鄰近捷運善導寺站，週三至週日11:00–19:00營業，提供寵物友善用餐空間。查看門市地址、交通資訊、用餐須知及線上訂位服務。",
    h1="網上預約訂位，於 NOM Yogurt 享受美好時光",
    lead="正在尋找台北中正區早午餐或善導寺附近的質感咖啡廳？立即訂位前往 NOM Yogurt。",
    blocks=[
        ("cta", [("前往預訂座位", RESERVE)]),
        ("h2", "用餐小提醒"),
        ("ul", ["低消：每人 NT$150，110 公分以下孩童免低消。",
                "用餐時間：平日不限時；週末、國定假日及現場客滿時，用餐時間為120分鐘。",
                "服務費：酌收10%服務費。",
                "寵物友善：歡迎攜帶寵物，店內採寵物不落地方式。",
                "多人聚餐：六人以上歡迎來電預約。"]),
        ("h2", "門市地址 Our Location"),
        ("p", "NOM Yogurt & Home Ideas，台北市中正區杭州南路一段11巷4號1樓。藏在城市巷弄中的質感咖啡廳，享受美食與慢生活的日常角落。"),
        ("h2", "營業時間 Opening Hours"),
        ("p", "週三至週日 11:00–19:00；週一、週二公休。"),
        ("h2", "交通資訊 Getting Here"),
        ("ul", ["捷運：搭乘台北捷運板南線至善導寺站，步行約5分鐘即可抵達。",
                "自行開車：建議使用 Google Maps 規劃路線，並查詢周邊停車場。"]),
        ("h2", "聯絡與點餐｜Let's Connect"),
        ("p", f"有關菜單、用餐安排、好友聚會或家居選物的任何疑問，歡迎來電 {PHONE_SHOW}、寄信至 {EMAIL}，或透過 LINE 聯繫我們。"),
        ("cta", [("撥打電話", "tel:" + PHONE_TEL), ("寄送 Email", "mailto:" + EMAIL), ("LINE 洽詢", LINE)]),
    ]))

PAGES.append(dict(
    path="/faq/", title="常見問題｜NOM Yogurt & Home Ideas 善導寺優格咖啡廳",
    desc="關於 NOM Yogurt 餐點、空間與相聚的日常小事，讓每一次來訪，都多一點自在與美好。",
    h1="NOM Yogurt 日常小指南",
    lead="關於餐點、空間與相聚的日常小事，讓每一次來訪，都多一點自在與美好。",
    blocks=[("faq", FAQ)],
    ld=[{"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]))

# Old Wix URLs -> new paths (stub pages so old links and search results keep working
# once the domain points here; GitHub Pages has no server-side 301)
OLD = {"/aboutNOMYogurt/": "/about/", "/home-1-1/": "/menu/", "/contactandbooking/": "/contact/",
       "/nomspace/": "/space/", "/moreaboutnomyogurt/": "/faq/"}

CSS = """:root{--bg:#fbf8f3;--ink:#2b2622;--mute:#6b625a;--accent:#7a4e8a;--line:#e6ded3}
*{box-sizing:border-box}body{margin:0;font:16px/1.75 system-ui,"Noto Sans TC","PingFang TC",sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--accent)}img{max-width:100%;height:auto}
.top{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;padding:14px 5vw;border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
.brand{font-weight:800;font-size:1.3rem;letter-spacing:.06em;text-decoration:none;color:var(--ink)}.brand span{color:var(--accent)}
nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-left:auto}nav a{text-decoration:none;color:var(--ink)}nav a[aria-current]{color:var(--accent);font-weight:700}
.btn{display:inline-block;background:var(--accent);color:#fff;padding:.55em 1.2em;border-radius:999px;text-decoration:none;margin:.2em .4em .2em 0}
.btn.small{padding:.35em 1em;font-size:.9rem}
main{max-width:980px;margin:0 auto;padding:32px 5vw 56px}
.hero{width:100%;border-radius:16px;margin-bottom:24px;aspect-ratio:2500/1330;object-fit:cover;background:var(--line)}
h1{font-size:clamp(1.7rem,4vw,2.5rem);line-height:1.3;margin:.2em 0}.lead{font-size:1.15rem;color:var(--mute)}
h2{margin-top:2.2em;font-size:1.5rem}h3{margin:.4em 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px}.card img{border-radius:10px;aspect-ratio:4/3;object-fit:cover;width:100%;background:var(--line)}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}summary{cursor:pointer;font-weight:700}
footer{border-top:1px solid var(--line);background:#fff;padding:28px 5vw;text-align:center}footer h2{margin-top:0;font-size:1.1rem}.small{color:var(--mute);font-size:.85rem}
"""


def write(rel, text):
    if BASE and rel.endswith(".html"):
        for a in ('href="/', 'src="/', 'url=/'):
            text = text.replace(a, a[:-1] + BASE + "/")
    p = os.path.join("docs", rel.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    urls = []
    for pg in PAGES:
        path = pg["path"]
        write(path + "index.html" if path.endswith("/") else path,
              page(path, pg["title"], pg["desc"], pg["h1"], pg["lead"], pg["blocks"],
                   pg.get("ld"), pg.get("hero", False)))
        urls.append(SITE + path)
    for old, new in OLD.items():
        write(old + "index.html", f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<title>已移至新網址</title><meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}">
</head><body><p>此頁已移至 <a href="{new}">{SITE}{new}</a></p></body></html>
""")
    write("/style.css", CSS)
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    write("/.nojekyll", "")
    os.makedirs("docs/assets", exist_ok=True)
    lines = ["#!/bin/sh", "# Downloads the site photos from the old Wix media host into docs/assets/",
             "set -e", "cd \"$(dirname \"$0\")\"", "mkdir -p docs/assets"]
    for name, (mid, ext) in IMAGES.items():
        lines.append(f'curl -fsSL -o "docs/assets/{name}" "{M}{mid}~mv2.{ext}" || echo "FAILED: {name}"')
    lines.append('echo "done"')
    with open("download-images.sh", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("built", len(PAGES), "pages +", len(OLD), "redirect stubs")


if __name__ == "__main__":
    main()
