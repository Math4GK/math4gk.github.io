# zensical-asymptote

这是一个 Python Markdown SuperFences 格式化器，使用 Asymptote 编译 `asy` 围栏代码块，并将生成的 SVG 直接嵌入 HTML．

## 安装

在仓库根目录中，将插件安装到 Zensical 所在的 Python 环境：

``` sh
python -m pip install -e ./zensical-asymptote
```

构建环境中还须安装 Asymptote 命令行编译器 `asy`．文本标签可能需要 TeX 发行版．

## 配置

在 `zensical.toml` 的 `[project.markdown_extensions]` 下注册 `asy` 自定义围栏：

``` toml
pymdownx.superfences.custom_fences = [
  { name = "asy", class = "asymptote", format = "zensical_asymptote.extension.format_asymptote", validator = "zensical_asymptote.extension.validate_asymptote_options" },
]
```

然后在 Markdown 中使用：

```` markdown
``` asy
size(5cm);
draw((0, 0)--(1, 1), blue);
```
````

可在单个围栏上设置 SVG 尺寸和水平对齐方式：

```` markdown
``` asy align="center"
size(5cm);
draw((0, 0)--(1, 1), blue);
```
````

`width` 和 `height` 接受 `8cm`、`320px`、`100%` 等 CSS 尺寸，也接受 `auto`．`align` 接受 `left`、`center` 或 `right`．这些选项均可省略；省略时，SVG 保持自身尺寸和原有对齐方式．

SVG 直接内嵌，因此不需要生成图片 URL，也不需要额外复制静态文件．编译后的 SVG 默认缓存在项目目录下的 `.cache/zensical-asymptote` 中．

## 环境选项

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `ZENSICAL_ASYMPTOTE_BINARY` | `asy` | 可执行文件名或路径 |
| `ZENSICAL_ASYMPTOTE_CACHE_DIR` | `.cache/zensical-asymptote` | 编译后 SVG 的缓存目录 |
| `ZENSICAL_ASYMPTOTE_TIMEOUT` | `60` | 编译超时时间，单位为秒 |

构建环境会执行 Asymptote 源代码．只构建包含可信 Asymptote 源代码的项目．
