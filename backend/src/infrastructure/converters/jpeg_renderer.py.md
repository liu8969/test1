# jpeg_renderer.py

## 概述

JPEG 渲染器模块，通过 pdf2image（poppler）将 PDF 渲染为高保真 JPEG 图片。作为基础设施层的图像渲染适配器。

## 实现功能

- PDF → JPEG 渲染：将 PDF bytes 按页渲染为 JPEG 图片列表
- 高保真输出：默认 300 DPI，JPEG 质量 90，开启优化压缩
- 可配置分辨率：dpi 参数可在构造时调整
- 临时文件管理：使用 `NamedTemporaryFile` 处理中间图片数据

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| dpi | int | 渲染分辨率，默认 300（构造参数） |

### render 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| pdf_data | bytes | PDF 文件二进制数据 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| render | list[bytes] | 每页对应一个 JPEG bytes 元素 |

## 依赖

- `pdf2image.convert_from_bytes`：PDF 到 PIL Image 转换
- `PIL.Image`（Pillow）：JPEG 保存与优化
- `tempfile` / `os` / `pathlib.Path`（标准库）

## 注意事项

- 依赖系统安装 poppler：`apt install poppler-utils` 或 `brew install poppler`
- `convert_from_bytes` 会解压整个 PDF 到临时目录，大 PDF 需确保磁盘空间充足
- JPEG 输出参数（quality=90, optimize=True）在 `convert_from_bytes` 和 `img.save` 中双重设置
- 渲染后的临时文件通过 `os.unlink` 立即删除，仅保留内存中的 bytes
