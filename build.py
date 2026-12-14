from pathlib import Path
import json
import os
import subprocess
import tempfile

from mdict_utils.writer import MDictWriter
from render import render
from style import stylesheets

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
DESCRIPTION = ("MDX adaptation by ooking https://github.com/ooking/word-atlas-mdx · "
               "Word Atlas contributors — CC BY 4.0 "
               "https://creativecommons.org/licenses/by/4.0/ "
               "https://github.com/designfuchen/word-atlas 离线 MDX 改编版，调整排版，保留原始 WebP 插画。")


def write(path, records, media=False):
    writer = MDictWriter(records, "Word Atlas · 词光", DESCRIPTION, is_mdd=media,
                         record_size=256*1024 if media else 65536)
    with path.open("wb") as stream:
        writer.write(stream)


def pack(source, stage, *, text_only=False):
    atlas = source / "public/atlas"
    data = json.loads((source/"data/word-atlas.json").read_text())
    index = json.loads((atlas/"index.json").read_text())
    topics = dict(index["topics"])
    parts = json.loads((stage/"parts.json").read_text())
    words = {row["w"].lower():row["w"] for row in data}
    records, assets = [], []
    audio_count = 0

    def asset(name, path):
        assets.append(dict(key="\\"+name.replace("/","\\"), path=str(path),
                           size=path.stat().st_size, pos=0))

    with (stage/"entries").open("wb") as stream:
        for row in data:
            uid = row["id"]
            recordings = set()
            for kind in ("uk","us","ex","ex2"):
                name = f"{kind}/{uid}.mp3"
                path = atlas/"audio"/name
                if not path.is_file():
                    continue
                recordings.add(kind)
                audio_count += 1
                if not text_only:
                    asset(name,path)
            html = render(row,topics[row["topic"]],parts[uid],words,recordings)
            content = html.encode("utf-8")
            records.append(dict(key=row["w"],path=stream.name,size=len(content)+1,pos=stream.tell()))
            stream.write(content)
            image = f"img/{uid}.webp"
            if not text_only:
                asset(image, atlas/image)

    if text_only:
        write(stage/"WordAtlas.mdx", records)
        (stage/"WordAtlas.mdx").replace(DIST/"WordAtlas.mdx")
        print(f"Generated {len(records)} entries using existing MDD")
        return

    themes = stylesheets(source)
    for name, content in themes.items():
        (stage/name).write_text(content)
    icons = ROOT / "assets"
    for name in ("volume-2.png", "lightbulb.png", "github.png"):
        asset(name, icons / name)
    fonts = ROOT/"node_modules/@fontsource-variable/fraunces"
    for kind in ("normal","italic"):
        name = f"fraunces-latin-opsz-{kind}.woff2"
        asset(name,fonts/"files"/name)
    notices = [ROOT/"NOTICE", ROOT/"LICENSE", ROOT/"LICENSE-Word-Atlas",
               source/"CONTENT_LICENSE.md", fonts/"LICENSE",
               icons / "LICENSE-Lucide"]
    if (source/"LICENSE").read_text() != (ROOT/"LICENSE-Word-Atlas").read_text():
        notices.insert(3, source/"LICENSE")
    (stage/"NOTICE.txt").write_text("\n\n".join(p.read_text() for p in notices))
    asset("NOTICE.txt",stage/"NOTICE.txt")
    print(f"Writing {len(records)} entries and {len(assets)} resources including {audio_count} original recordings",flush=True)
    write(stage/"WordAtlas.mdx",records)
    write(stage/"WordAtlas.mdd",assets,True)
    for name in ("WordAtlas.mdd","WordAtlas.mdx","NOTICE.txt", *themes):
        size = (stage/name).stat().st_size
        (stage/name).replace(DIST/name)
        print(f"{name}: {size:,} bytes", flush=True)


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--css-only", action="store_true", help="Regenerate all external stylesheets")
    modes.add_argument("--text-only", action="store_true", help="Reuse existing MDD for layout changes")
    args = parser.parse_args()
    source = args.source.resolve()
    if args.text_only and not (DIST/"WordAtlas.mdd").is_file():
        parser.error("--text-only requires dist/WordAtlas.mdd")
    os.chdir(ROOT)
    DIST.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DIST) as tmp:
        stage = Path(tmp)
        if args.css_only:
            for name, content in stylesheets(source).items():
                (stage/name).write_text(content)
                (stage/name).replace(DIST/name)
            return
        subprocess.run(["node","prepare.mjs",source,stage],check=True)
        if args.text_only:
            pack(source, stage, text_only=True)
            return
        pack(source,stage)


if __name__ == "__main__":
    main()
