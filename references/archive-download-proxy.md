# Archive.org / Gutenberg 下载与代理配置

## 当前代理配置
- 工具：Clash Verge
- HTTP 代理：按本机代理软件的端口填写（例：`http://127.0.0.1:<端口>`）
- 验证：`curl -x http://127.0.0.1:<端口> -L -o /tmp/test.pdf <url>`

---

## 公共资源优先级

**首选：Project Gutenberg**（比 archive.org 更可靠）
- 网址：`https://www.gutenberg.org/ebooks/search/?query=<书名关键词>`
- 优势：plain text 格式，无 DRM，无需猜测 identifier
- 哲学几何式结构著作用 `.txt` 比 PDF 更好（方便 grep 定位命题/证明）

**备选：archive.org**（Gutenberg 没有时用）

---


## 下载命令模板

### Project Gutenberg plain text
```bash
curl -x http://127.0.0.1:<端口> -L -s \
  -o ~/Downloads/书籍/[作者]/[书名]-英文.txt \
  "https://www.gutenberg.org/cache/epub/[ebook_id]/pg[ebook_id].txt"
```

### archive.org PDF（备选）
```bash
curl -x http://127.0.0.1:<端口> -L \
  -o ~/Downloads/书籍/[学科名]/[书名].pdf \
  "https://archive.org/download/[identifier]/[identifier]_text.pdf"
```

---

## Archive.org 搜索技巧
- 搜索词可加版本/译者关键词精准定位目标版本
- 下载前先在浏览器确认 identifier 存在（`archive.org/details/[identifier]`）
- PDF 文本格式 identifier 通常是 `{identifier}_text.pdf`
