# Word Atlas 词典样式使用说明

词条始终加载同目录下名为 `WordAtlas.css` 的文件。默认是浅色主题。**切换主题只需重命名两个 CSS 文件**，无需修改 MDX 或 MDD。

## 首次安装

将 `dist` 中的以下文件放在同一个文件夹，再用词典软件导入或关联该文件夹中的词典。

| 文件 | 用途 |
| --- | --- |
| `WordAtlas.mdx` | 词条正文 |
| `WordAtlas.mdd` | 插画、发音、字体等资源 |
| `WordAtlas.css` | 当前生效的完整样式，初始为浅色 |
| `WordAtlas.dark.css` | 备用深色样式，只使用浅色时可以不带 |
| `WordAtlas.white.css` | 备用纯白背景样式 |
| `WordAtlas.transparent.css` | 备用透明背景样式 |

从旧版升级时，请同时替换 MDX 和 MDD，避免旧资源包中的同名 CSS 干扰外部样式。分发词典时请附上 `NOTICE.txt`。

## 白底与透明底

`WordAtlas.white.css` 为纯白底，`WordAtlas.transparent.css` 透出阅读器背景。两者都保留浅色主题的深色文字，透明版适合浅色阅读器背景。

先将当前的 `WordAtlas.css` 备份到其他目录，再复制所选版本到词典目录并将副本命名为 `WordAtlas.css`。保留原版文件方便下次切换。

## 切换主题

请先显示文件扩展名。按顺序操作，若目标文件名已存在，先备份，避免覆盖自己修改过的样式。

### 浅色切换到深色

1. 将 `WordAtlas.css` 重命名为 `WordAtlas.light.css`，保留原浅色样式。
2. 将 `WordAtlas.dark.css` 重命名为 `WordAtlas.css`。
3. 回到词典软件，重新查询一个单词。

### 深色恢复为浅色

1. 将 `WordAtlas.css` 重命名为 `WordAtlas.dark.css`，保留深色样式。
2. 将 `WordAtlas.light.css` 重命名为 `WordAtlas.css`。
3. 重新查询单词。

## 样式没有生效怎么办？

- **只有文字，没有排版**。确认 `WordAtlas.css` 与 MDX 在同一目录，文件名大小写一致，末尾没有多余的 `.css` 或 `.txt`。
- **切换后仍是旧主题**。尝试重新加载词典或重启阅读器。如果软件导入时会复制文件，请更新它实际使用的副本。
- **oDict 中颜色不符合预期**。`odict-overrides.css` 是 oDict 的额外覆盖文件。若以前在其中添加过配色规则，可先在 oDict 中关闭这本词典的覆盖样式，再重新查询。无需删除该文件。
- **其他阅读器无法加载样式**。阅读器需支持同目录外部 CSS。如果软件只支持自定义样式，可尝试在其设置里加载当前的 `WordAtlas.css`。阅读器强制夜间模式也可能改变颜色。

## 自定义样式

用纯文本编辑器打开当前的 `WordAtlas.css`，修改后以 UTF-8 保存，再重新查询。各份主题文件相互独立，修改一份不会同步到另一份。重新生成词典或样式前，请将自定义文件备份到 `dist` 目录之外。
