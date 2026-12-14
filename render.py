import re
from html import escape as h


def speak(key, label="", title="朗读例句"):
    kind = "has-label" if label else "ex-speak"
    return (f'<a class="speak speak-sm {kind}" href="sound://{key}.mp3" title="{title}">'
            '<span class="speak-icon"><img src="volume-2.png" width="15" height="15" alt="▶"></span>'
            f'{label}</a>')


def segment(kind, text, target):
    if kind == "mark":
        return f"<mark>{h(text)}</mark>"
    if kind == "word":
        return f'<a class="lookup-word" href="entry://{h(target)}">{h(text)}</a>'
    return h(text)


def relations(row, words):
    def link(raw):
        base = re.sub(r"\s*\(.*\)\s*$", "", raw)
        target = words.get(raw.lower()) or words.get(base.strip().lower())
        if target and target != row["w"]:
            return f'<a class="link" href="entry://{h(target)}">{h(raw)}</a>'
        return f'<span>{h(raw)}</span>'

    groups = []
    for key, name in (("fam","词族"),("syn","近义"),("ant","反义")):
        if row[key]:
            links = "".join(map(link,row[key]))
            groups.append(f'<div><h3 class="eyebrow">{name}</h3><p>{links}</p></div>')
    return '<div class="block relations">' + "".join(groups) + '</div>' if groups else ""


def render(row, topic, highlights, words, recordings):
    uid, word, level = row["id"], h(row["w"]), h(row["cefr"])
    result = [f'''<link rel="stylesheet" type="text/css" href="WordAtlas.css">
    <div class="wa"><div class="wa-detail">
    <div class="entry-body"><div class="wa-heading"><div class="wa-term">
    <div class="entry-head"><div class="entry-tags">
    <span class="chip chip-level lv-{level}">{level}</span><span class="chip">{h(topic)}</span></div></div>
    <h2 class="headword" lang="en">{word}</h2><div class="pron">''']
    for key, name in (("uk","英"),("us","美")):
        if key not in recordings:
            continue
        ipa = h(row[key] or row["uk"] or row["us"])
        label = f'<span class="speak-label"><em>{name}</em><span class="ipa">{ipa}</span></span>'
        result.append(speak(f"{key}/{uid}", label, name+"音"))
    result.append(f'''</div></div>
    <details class="wa-art"><summary aria-label="放大或收起{word}插画">
    <img src="img/{uid}.webp" alt="{word} 插画" width="200"></summary></details>
    </div><ol class="senses">''')
    for sense in row["senses"]:
        result.append(f'<li><span class="pos">{h(sense["pos"])}</span><span class="zh">{h(sense["zh"])}</span>')
        if sense["en"]:
            result.append(f'<span class="en" lang="en">{h(sense["en"])}</span>')
        result.append('</li>')
    result.append('</ol><div class="block"><h3 class="eyebrow">例句</h3><ul class="examples">')
    for i, ex in enumerate(row["ex"]):
        text = "".join(segment(*part) for part in highlights[i])
        tag = '<span class="ex-tag is-ielts">雅思语境</span>' if i else '<span class="ex-tag">日常</span>'
        kind = "ex2" if i else "ex"
        audio = speak(f"{kind}/{uid}") if kind in recordings else ""
        result.append(f'<li>{tag}<p class="ex-en" lang="en">{text}{audio}</p><p class="ex-zh">{h(ex["zh"])}</p></li>')
    result.append('</ul></div>')
    if row["col"]:
        result.append('<div class="block"><h3 class="eyebrow">常用搭配</h3><ul class="collocations">')
        for pair in row["col"]:
            en, _, zh = pair.replace("｜","|").partition("|")
            result.append(f'<li><span lang="en">{h(en.strip())}</span><small>{h(zh.strip())}</small></li>')
        result.append('</ul></div>')
    result.append(relations(row,words))
    if row["tip"]:
        result.append(f'<div class="tip"><img src="lightbulb.png" width="17" height="17" alt="提示"><p>{h(row["tip"])}</p></div>')
    if row["note"]:
        result.append(f'<p class="usage-note">用法提醒：{h(row["note"])}</p>')
    result.append('<div class="wa-credit"><a href="https://github.com/designfuchen/word-atlas">Word Atlas contributors</a> — '
                  '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> · MDX 改编 '
                  '<a href="https://github.com/ooking/word-atlas-mdx">'
                  '<img class="wa-github" src="github.png" width="14" height="14" alt="">'
                  'ooking/word-atlas-mdx</a></div>')
    return "".join(result) + '</div></div></div>'
