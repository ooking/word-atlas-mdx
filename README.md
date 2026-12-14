# Word Atlas · 词光 MDX

本项目将 [Word Atlas · 词光](https://github.com/designfuchen/word-atlas) 转换为可离线查阅的 MDict 词典，保留插画、英美发音、例句高亮和词条跳转。仓库提供转换工具，词库和媒体文件需从上游另行获取。

## 安装词典

可在 [GitHub Releases](https://github.com/ooking/word-atlas-mdx/releases) 查看是否有词典包。若只有 Source code，请按下文构建。自行构建时，输出文件位于 `dist/`。把 `WordAtlas.mdx`、`WordAtlas.mdd` 和 `WordAtlas.css` 放在同一目录，保留文件名。用支持 MDict 的阅读器导入词典，若阅读器要求单独选择资源包，请同时选择 MDD。oDict Chrome 可关联包含上述三个文件的目录。

词条使用 UTF-8 HTML 和 MDict 2.0，图片、字体和 MP3 在 MDD 内。词条仅引用外部 WordAtlas.css，阅读器需支持加载同目录的 CSS。通过 `sound://` 朗读，通过 `entry://` 跳转。没有在线依赖或运行时 JavaScript。阅读器可能限制字体、媒体查询或布局属性，实际效果取决于客户端。

## 在 macOS 重新生成

需要 Python 3.12、Node.js 22 或以上、npm 和 ImageMagick 7（提供 `magick` 命令）。从终端执行以下命令。已有本仓库时，从项目目录跳过前两行。

```sh
git clone https://github.com/ooking/word-atlas-mdx.git
cd word-atlas-mdx
git clone --depth 1 https://github.com/designfuchen/word-atlas.git ../word-atlas
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm ci --ignore-scripts
.venv/bin/python build.py ../word-atlas
```

若已有上游源码，可跳过克隆并将 `../word-atlas` 换成对应目录。建议记录所用的上游提交版本，便于复现。构建时需要完整的 data、public/atlas、src/styles 以及根目录的 `LICENSE` 和 `CONTENT_LICENSE.md`。使用可信的本地源目录，构建过程不修改它。临时文件放在 dist 下，请预留约 4 GB 空间。成功生成后会替换同名输出。

- `build.py` 从 `data/word-atlas.json` 读取词条，从 `public/atlas/index.json` 获取主题名称，分块写入词典和资源包。
- `render.py`、`style.py`、`entry.css` 适配 `src/ui/EntryView.tsx`、`Speak.tsx` 和 `src/styles/app.css`。保留英美两种声音，包括音标相同的情况。标熟、收藏、分享和复习状态依赖原应用，未移植。
- `highlight.ts` 源自 Word Atlas 的 `src/lib/text.ts` 和 `src/ui/WordLookup.tsx`。由 `prepare.mjs` 在构建时处理例句高亮和词形跳转，同时生成 Lucide 图标。
- 直接打包 `public/atlas/img` 中的原始 WebP 插画，阅读器需支持 WebP。只打包原项目已有的 MP3。无录音的例句保留英文和译文，隐藏播放按钮。

### 增量构建

完整构建命令追加 `--text-only` 可单独更新词条正文，需已有匹配的 `dist/WordAtlas.mdd`。插画、音频或字体变化时请重新完整构建。修改 `entry.css`、`headword.css` 或配色后，追加 `--css-only` 可单独生成默认、纯白、透明和深色四份样式表。完整构建和单独生成样式都会重写默认文件名下的样式，手动定制请先备份。

## 主题与常见问题

默认使用浅色主题。阅读器只加载 `WordAtlas.css`，切换深色、纯白或透明背景请参阅 [CSS 使用说明](docs/CSS使用说明.md)。

## 授权与署名

- 本项目原创转换代码采用 [MIT](LICENSE)。分发软件副本或实质性部分时，请保留版权和许可声明。
- 上游代码及界面设计采用 [Word Atlas MIT 许可](LICENSE-Word-Atlas)。改编来源见 [NOTICE](NOTICE)。
- 词库、插画和成品录音按上游 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权。分享时请注明原作者、来源、许可链接和改动。Fraunces 字体与 Lucide 图标保留各自许可。

分发词典时建议随包附上完整构建生成的 `NOTICE.txt`。该文件也会写入 MDD。欢迎保留词条底部的项目链接。署名示例如下。

> [Word Atlas contributors](https://github.com/designfuchen/word-atlas) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
>
> [ooking/word-atlas-mdx](https://github.com/ooking/word-atlas-mdx) 改编为离线 MDX，调整排版、词条跳转及主题。

上游说明词库、插画和录音由 AI 生成，未经逐条人工审校。录音授权仅覆盖成品音频。详见[上游内容许可](https://github.com/designfuchen/word-atlas/blob/main/CONTENT_LICENSE.md)。
