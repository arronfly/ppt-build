# PPT Generator

通过 Markdown 文件生成专业 PowerPoint 演示文稿。

## 快速开始

### 1. 安装依赖

```bash
cd ~/.claude/skills/ppt-generator
pip install -r requirements.txt
```

### 2. 创建 Markdown 文件

```markdown
---
title: 商务提案
template: professional-blue
output: ./output/提案.pptx
---

# 封面
speaker: 张三
date: 2024-03-19

# 目录
- 第一部分：背景
- 第二部分：方案
- 第三部分：报价

# 第一部分：背景
## 市场概况
我们发现市场需求持续增长...

## 目标用户
- 企业客户
- 个人用户

# 第二部分：方案
## 产品功能
![产品图](./assets/product.png)

# 第三部分：报价
| 项目 | 金额 |
|------|------|
| 基础版 | ¥9,999 |
| 专业版 | ¥19,999 |

<!-- 备注：可在此添加演讲者备注 -->
```

### 3. 生成 PPT

**命令行：**
```bash
python -m generator.main your-file.md
```

**Claude Code 中：**
```
用 your-file.md 生成PPT
```

---

## 配置说明

### Frontmatter 配置

| 字段 | 说明 | 示例 |
|------|------|------|
| `title` | 演示文稿标题 | `title: 年度汇报` |
| `template` | 主题或模板路径 | `professional-blue` 或 `./template.pptx` |
| `assets` | 素材根目录 | `./assets/` |
| `output` | 输出文件路径 | `./output/汇报.pptx` |
| `theme` | 自定义配色 | 见下方 |

### 主题色配置

```yaml
theme:
  primary: "#1a365d"      # 主色（深蓝）
  secondary: "#2b6cb0"    # 辅助色
  accent: "#ed8936"       # 强调色（橙色）
  font_title: "Microsoft YaHei"
  font_body: "Arial"
```

### 内置主题

| 主题名 | 风格 |
|--------|------|
| `professional-blue` | 专业蓝（默认） |
| `modern-gray` | 现代灰 |
| `warm-orange` | 暖橙 |

### 使用自定义模板

```yaml
---
template: ./templates/my-template.pptx
---
```

---

## Markdown 语法

### 幻灯片类型

| 类型 | 语法 | 示例 |
|------|------|------|
| 封面 | `# 标题` | `# 封面` |
| 目录 | `# 目录` | `# 目录` |
| 章节页 | `# 章节名` | `# 第一部分：背景` |
| 内容页 | `## 小标题` | `## 市场概况` |

### 内容元素

**段落：**
```
这是正文内容...
```

**列表：**
```
- 第一点
- 第二点
  - 子项目
```

**图片：**
```
![描述](./images/photo.png)
```

**表格：**
```
| 列1 | 列2 |
|------|------|
| 内容 | 内容 |
```

**备注：**
```
<!-- 备注：这里添加演讲者备注 -->
```

---

## 项目结构

```
ppt-generator/
├── skill.md              # Skill 定义
├── README.md             # 本文档
├── generator/
│   ├── __init__.py
│   ├── main.py           # 入口
│   ├── parser.py         # Markdown 解析
│   ├── converter.py      # 元素转换
│   ├── builder.py        # PPT 生成
│   └── templates.py      # 内置主题
├── requirements.txt
└── tests/
```

---

## 常见问题

**Q: 图片路径怎么写？**
A: 相对路径相对于 `assets` 配置的目录，或使用绝对路径。

**Q: 模板不生效怎么办？**
A: 确保 `.pptx` 文件存在且未损坏。

**Q: 支持哪些格式的图片？**
A: PNG、JPG、JPEG、GIF。

---

## 示例文件

参考 `examples/` 目录下的完整示例。
