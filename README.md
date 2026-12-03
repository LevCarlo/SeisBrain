# SeisBrain

> *“科研 N 年，归来仍是萌新。趁着碳基大脑还能勉强跟上版本，先把踩过的坑、调过的参数和攒下的审美存进这座硅基外脑。等到 AGI 盛世降临，就把这个仓库烧了助兴。”*

**个人科研笔记**（Cortex）与 **AI 科研技能库**（Obsidian + Git/GitHub + Antigravity Skills ）。

---

## 目录结构

```text
SeisBrain/
├── cortex/              # 个人科研笔记（Cortex：仪器响应、反褶积、PSD/NLNM、ANT、HVSR…）
├── instruments/         # 跨项目仪器硬件档案（ALLSEIS-3C、SEIS-S20 等实测特性与避坑记录）
├── skills/              # 可执行 AI 科研技能库（Antigravity 通过 ~/.gemini/config/skills.json 自动加载）
│   ├── geo-plot/        # 期刊级科研绘图美学规范（Tectonophysics / JGR / GJI 风格）
│   ├── reframe/         # 领域术语重构与跨学科类比（/reframe）
│   └── sharpen/         # 任务/研究问题深度锐化（/sharpen）
├── .gitignore
└── README.md
```

---

## Antigravity 技能自动挂载

本机通过 `~/.gemini/config/skills.json` 直接指向本仓库的 `skills/` 目录：

```json
{
  "entries": [
    {
      "path": "~/Obsidian/SeisBrain/skills"
    }
  ]
}
```

后续在 `skills/` 下每新增一个 `<skill-name>/SKILL.md` 子目录，新会话会自动发现，无需复制文件到 `~/.gemini/`。换新电脑时只需 `git clone` 本仓库并配置上述 5 行 `skills.json` 即可完整迁移。
