# SeisBrain

> *“科研 N 年，归来仍是萌新。趁着碳基大脑还能勉强跟上版本，先把踩过的坑、调过的参数和攒下的审美存进这座硅基外脑。等到 AGI 盛世降临，就把这个仓库烧了助兴。”*

**个人科研笔记**（Cortex）与 **AI 科研技能库**（Obsidian + Git/GitHub + Antigravity Skills ）。

---

## 目录结构

```text
SeisBrain/
├── cortex/              # 个人科研笔记（Cortex：仪器响应、反褶积、PSD/NLNM、ANT、HVSR…）
│   └── instrument_response_deconvolution.md
├── skills/              # 可执行 AI 科研技能库（Antigravity 通过 ~/.gemini/config/skills.json 自动加载）
│   ├── geo-plot/        # 期刊级科研绘图美学规范（Tectonophysics / JGR / GJI 风格）
│   ├── reframe/         # 领域术语重构与跨学科类比（/reframe）
│   └── sharpen/         # 任务/研究问题深度锐化（/sharpen）
├── .gitignore
└── README.md
```

---

## Antigravity 技能挂载

所有技能的真实源文件统一存放在本仓库的 `skills/` 目录（受 Git/GitHub 管理），通过软链接挂载到 `~/.gemini/config/skills/` 供 Antigravity 全局识别：

```bash
for d in ~/Obsidian/SeisBrain/skills/*/; do
  ln -sfn "${d%/}" ~/.gemini/config/skills/"$(basename "$d")"
done
```

换新电脑或新增技能目录后，执行上面这一行命令即可同步生效，不在 `~/.gemini/` 里留任何副本。

---

## 致谢与版权说明（Credits & Attribution）

- **外部引用技能**：`skills/reframe/` 与 `skills/sharpen/` 引自 **土豆姐 Lauren (@poteto）** 的公开分享: https://x.com/poteto/status/2125029185379008573?a=7Nu6vbMBPAJNhZpO0bs&s=20.
