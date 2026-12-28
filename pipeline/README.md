# 插图脚本

- `render_mermaid.py`：把书稿里简单的 mermaid 流程图渲染成 SVG（不需要 Node / mmdc）。用法：`python3 render_mermaid.py 书稿.md figures/`
- `apply_figures.py`：把书稿中的 mermaid 代码块替换为 SVG 引用。用法：`python3 apply_figures.py 书稿.md figures --in-place`

MIT 许可。
