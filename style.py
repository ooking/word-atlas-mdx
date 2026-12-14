"""Scope the original EntryView rules and resolve variables for restricted readers."""
import re
from pathlib import Path


def light_variants(light):
    return {
        f"WordAtlas.{name}.css": light + f"\nhtml, body, .wa {{ background: {color} !important; }}\n"
        for name, color in (("white", "#fff"), ("transparent", "transparent"))
    }


def stylesheets(source):
    styles = source / "src/styles"
    css = (styles / "app.css").read_text()
    fonts = (styles / "fonts.css").read_text().replace("@fontsource-variable/fraunces/files/", "")
    fonts = fonts.replace("woff2-variations", "woff2")
    variables = dict(re.findall(r"--([\w-]+):\s*([^;]+);", css.split("@media")[0]))
    dark_section = css.split("@media (prefers-color-scheme: dark)", 1)[1].split("}", 1)[0]
    dark = variables | dict(re.findall(r"--([\w-]+):\s*([^;]+);", dark_section))
    # Reader fallbacks and breakpoints live in entry.css. Keep top-level rules only.
    css = re.sub(r"@media[^{}]*\{(?:[^{}]|\{[^{}]*\})*\}", "", css)
    rules = re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
    names = set("eyebrow ipa link chip chip-level entry-art entry-head entry-tags headword pron speak speak-icon speak-sm speak-label senses pos block examples ex-en ex-speak ex-zh collocations relations tip usage-note ex-tag specimen".split())
    selected = []
    for selectors, body in rules:
        keep = []
        for selector in selectors.strip().split(","):
            selector = selector.strip()
            root = re.match(r"^\.([\w-]+)", selector)
            if selector == ".speak:hover .speak-icon":
                continue  # entry.css supplies the PNG-compatible hover state.
            if root and root[1] in names and not any(x in selector for x in ["is-on", "svg", "chip-level["]):
                keep.append(".wa " + selector)
        if keep:
            selected.append(",".join(keep) + "{" + body + "}")
    base, overrides = Path(__file__).with_name("entry.css").read_text().split("/* source */")
    heading = Path(__file__).with_name("headword.css").read_text()
    text = "\n".join([base, *selected, overrides, heading])

    def resolve(css_text, palette):
        resolved = re.sub(r"var\(--([\w-]+)\)", lambda m: palette[m[1]], css_text)
        return re.sub(r"background:\s*(?!\s*linear-gradient)", "background-color:", resolved)

    def theme(mode, palette):
        sheet = fonts + "\n" + resolve(text, palette)
        sheet += f"\n.wa {{ color-scheme: {mode}; }}\n"
        if mode == "dark":
            sheet += ".wa .speak-icon img, .wa .wa-github { filter: invert(1); }\n"
        return sheet

    light = theme("light", variables)
    return {
        "WordAtlas.css": light,
        **light_variants(light),
        "WordAtlas.dark.css": theme("dark", dark),
    }
