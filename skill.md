# PPT Generator

通过 Markdown 文件生成专业 PowerPoint 演示文稿。

## Trigger

当用户描述涉及以下场景时触发：
- 用 markdown 文件生成 PPT
- 把 md 文件转成 PPT/PPTX
- 基于模板生成演示文稿
- 创建商务提案/汇报PPT

## Usage

**命令式：**
```
/ppt-generator <markdown_file> [--output <output.pptx>] [--theme <theme_name>]
```

**自然语言：**
- "用 spec.md 生成PPT"
- "把 report.md 转成 PPT 输出到 ./output"
- "基于 template.pptx 模板，用 content.md 生成演示文稿"
- "创建一个商务提案PPT，内容在 proposal.md 里"

## How It Works

1. 读取 markdown 文件
2. 解析 frontmatter 配置（标题、模板、主题等）
3. 解析幻灯片内容
4. 调用 python-pptx 生成 PPTX

## Example

```markdown
---
title: 商务提案
template: professional-blue
output: ./output/提案.pptx
assets: ./assets

theme:
  primary: "#1a365d"
  secondary: "#2b6cb0"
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

<!-- 备注：可以添加演讲者备注 -->
```

## Dependencies

```bash
pip install -r requirements.txt
```

- python-pptx >= 0.6.21
- PyYAML >= 6.0
