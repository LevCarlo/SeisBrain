# 异构地震台阵仪器响应反褶积与 PSD 质检原理

> **整理 / 协作**：Mengjie & Gemini 4 Neon（03-12-2026）
> **审阅**：GPT-6.2 Astra  
> **来源背景**：本笔记沉淀自**都安–新兴剖面**（GG.Proj）异构节点地震台阵（418 站，由 20 s 拓频短周期节点仪与 5 Hz 短周期动圈节点仪混布）的 Stage-A 预处理——围绕“如何把两类不同传感器、不同采样率/量纲的原始数据统一成 50 Hz 速度 SDS，同时兼顾环境噪声成像（ANT）与 HVSR”这一真实问题逐步踩坑、画图验证并总结而成。  
> **关联绘图技能**：[[../skills/geo-plot/SKILL|geo-plot 期刊绘图规范]]

---

## 1. 速度传递函数与 SAC `to none` 口径

地震仪的模拟传递函数通常用拉普拉斯域（$s = i2\pi f$，单位 rad/s）的零极点（Pole-Zero, PZ）表示：
$$H(s) = C \cdot \frac{\prod_{k=1}^{N_z} (s - z_k)}{\prod_{j=1}^{N_p} (s - p_j)}$$

### 如何一眼判别 PZ 文件是「速度响应」还是「位移响应」？

> [!note] @GPT-6.2 Astra · PZ 输入单位
> 同一台仪器有 $H_d=sH_v$，因此改写为位移响应会多一个原点零点。电子学滤波可以增加极点，零极点总数不能单独确定输入物理量。应核对 RESP 或 StationXML 各级输入、输出单位和 PZ 导出约定。通带平台只有在按灵敏度归一化后才是 0 dB。[IRIS 说明](https://www.iris.edu/hq/faq/i_see_that_the_instrument_response_in_resp_and_sac_file_formats_is)

- **速度传递函数 $H_v(s) = V_{\text{out}}(s) / v_{\text{ground}}(s)$**：
  - 数学特征：**零点数 = 极点数（$N_z = N_p$）**；
  - 物理表现：在高于自然频率 $f_0$ 的通带内，**振幅趋近常数平台（0 dB）、相位趋近 $0^\circ$**。
- **位移传递函数 $H_d(s) = i\omega \cdot H_v(s)$**：
  - 数学特征：**比速度响应多 1 个原点零点（$N_z = N_p + 1$）**；
  - 物理表现：通带内振幅随频率线性上升（$\propto f$），相位趋近 $+90^\circ$。

### SAC `to none` 与 `to vel` 的易错点
- **SAC `to none`（以及 `SeisForge` 预处理脚本）**：直接将波形频谱除以 $H(i2\pi f)$，不额外积分或求导。因此当 PZ 文件本身是速度传递函数（如 2Z/2P 或 5Z/5P）时，除以 $H_v$ 直接得到**地表速度**（`response_state=velocity`）。
- **SAC `to vel`**：SAC 默认输入的 PZ 文件是**位移**响应，会自动多除以一个 $i\omega$。若错误地把 2 零点速度 PZ 喂给 `to vel`，结果会变成**加速度**并凭空引入 $90^\circ$ 相位差。

> [!note] @GPT-6.2 Astra · SAC 的微分方向
> 对位移 PZ，`TO VEL` 在除去响应后再乘以 $i\omega$。原文“多除以”应改为“多乘以”。误传速度 PZ 会得到加速度，这一结论正确。速度 PZ 配 `TO NONE` 虽可得到速度数值，SAC 的 IDEP 仍按位移标记。[SAC TRANSFER 手册](https://ds.iris.edu/files/sac-manual/commands/transfer.html)

### 为什么异构台阵（宽频带 + 短周期）互相关必须去响应？
不同型号传感器的拐角频率与相频曲线完全不同（例如 5 Hz 短周期动圈检波器在 5 Hz 处相位精确超前 $+90^\circ$，在 0.2–1 Hz 处超前 $+164^\circ\text{–}177^\circ$，几乎与真实速度反相；而 20 s 拓频地震仪在该频段相位接近 $0^\circ$）。若不去响应直接互相关，两类仪器之间会混入高达 **$90^\circ\text{–}170^\circ$** 的系统相位差，直接扭曲提取出的面波频散曲线。

> [!note] @GPT-6.2 Astra · 两仪器的实际相位差
> 互谱若定义为 $X_A X_B^*$，仪器项为 $H_A H_B^*$。按项目两份 PZ 计算，0.2 Hz 时短周期与拓频仪的相位分别约 176.8° 和 9.6°，差 167.2°；1 Hz 时差 163.5°，5 Hz 时差 90.8°。交换台序会翻转符号。这些是模型预测，极性、时钟和未建模的响应阶段仍需独立检查。


---

## 2. 反褶积正则化：`water_level` 与 `pre_filt` 的协同

直接做频域除法 $V_{\text{obs}}(f) / H(f)$ 在 $f \to 0$ 或响应深谷处（$|H(f)| \to 0$）会导致分母趋近零、把微小的仪器自噪声放大成天文数字。工程上用两道防线协同稳定：

### 2.1 水位正则化（Water-Level Regularization）

> [!note] @GPT-6.2 Astra · 水位的增益上限
> 绝对逆增益上限为 $1/\mathrm{floor}=10^{\mathrm{WL}/20}/\max|H|$，有逆响应的单位。“1000 倍”以 $1/\max|H|$ 为基准。下式只在 $|H|>0$ 时有定义，项目脚本将零响应点及 DC 的逆响应置零。模型精确时能校正仪器相位，低信噪比记录的地动相位仍有不确定度。[ObsPy 实现](https://docs.obspy.org/_modules/obspy/signal/invsim.html)

就像往河谷里灌水把低于水位线的深谷垫平：
$$\text{floor} = \max_f |H(f)| \times 10^{-\text{WL}/20}, \qquad H_{\text{reg}}^{-1}(f) = \frac{H^*(f) / |H(f)|}{\max(|H(f)|,\, \text{floor})}$$
- **高于水位线**：严格等于精确逆 $1/H(f)$，振幅和相位 100% 还原；
- **低于水位线（“削顶” / Gain Capping）**：振幅放大倍数被封顶在 $10^{\text{WL}/20}$ 倍（例如 `WL=60 dB` → 最大放大 **1,000 倍**；`WL=80 dB` → 最大放大 **10,000 倍**），造成该频段**振幅欠补偿**，但分子 $H^*/|H|$ 完整保留了复相位，因此**相位依然零畸变**。

### 2.2 零相位余弦预滤波（`pre_filt = (f1, f2, f3, f4)`）
纯实数梯形余弦频域窗，不引入任何相位偏移：
- `0 → f1` 与 `f4 → f_Nyq`：归零截断；
- `f1 → f2` 与 `f3 → f4`：余弦平滑过渡；
- `f2 → f3`：无损平坦通带（增益精确为 `1.0`）。
- 高频端通常按输出采样率设定：`f3 = 0.40 * fs_out`、`f4 = 0.45 * fs_out`（如 `50 Hz` 输出对应 `20.0 / 22.5 Hz`，防混叠并保留 HVSR 所需高频）。

### 2.3 两者的黄金搭配原则

> [!note] @GPT-6.2 Astra · 频散可用下限
> 预滤窗为 $W(f)$ 时，校正后真实信号的幅值系数为 $T=W\min(1,|H|/\mathrm{floor})$。保幅需在整个目标频带检查 $T$。即使单频滤波系数为正，有限带宽、频带内权重和相干干扰仍可移动频散拾取。建议固定台对与时段，改变低频窗和水位，比较分日叠加的拾取差异后再判断滚降带是否可用。

> **想无损保留的通带下限 $f_2$ 必须高于 `water_level` 触发削顶的频率**（即仪器在 $f_2$ 处的衰减 dB 数不能超过 `WL`）。

实操定参顺序：
1. 先用**原始数据**做宽带反褶积 + 实测 PSD，对照 NLNM/NHNM 找到仪器自噪声抬头拐点，确定真实可用的 $f_2$；
2. 查出传感器在 $f_2$ 处的衰减 dB，选取略大于它的 `water_level`；
3. 将 `(f1, f2)` 紧贴该拐点设置。

*(注：在 `f1–f2` 滚降带内，只要真实信号信噪比高于自噪声，由于余弦窗与水位正则化均保相位，经过**谱白化**的环境噪声互相关叠加仍可无偏提取频散相位。)*

---

## 3. 实测加速度 PSD 与 Peterson NLNM / NHNM 基准校验

### 为什么用加速度 PSD（而非速度或位移）？
- Peterson (1993) 全球新低/新高背景噪声模型（NLNM / NHNM）及 McNamara & Buland (2004) PPSD 均以**加速度功率谱密度**（$\text{dB rel. }\text{m}^2\,\text{s}^{-4}\,\text{Hz}^{-1}$）为标准；
- 在横跨 `0.001–50 Hz` 的宽频带内，地球背景噪声的加速度 PSD 动态范围最平缓紧凑（`-190 ~ -90 dB`），海洋微震峰和仪器自噪声抬头最直观。

> [!note] @GPT-6.2 Astra · PSD 的频率和单位
> 50 Hz 输出的奈奎斯特频率为 25 Hz；Peterson 原始曲线的最短周期为 0.1 s（10 Hz）。图中须区分波形可估计的频带与参考模型的覆盖范围。下文速度 PSD 转加速度 PSD 的公式成立，前提是速度已标定为 m/s，Welch 使用每 Hz 的谱密度。[Peterson, 1993](https://doi.org/10.3133/ofr93322)


### 从速度波形到加速度 PSD 的换算
对去响应后的速度波形 $v(t)$ 用 Welch 方法算得速度功率谱 $P_v(f)$（$(\text{m/s})^2/\text{Hz}$），由时域求导 $\leftrightarrow$ 频域乘 $i2\pi f$ 得：
$$P_a(f) = (2\pi f)^2 \cdot P_v(f), \qquad \text{PSD}_{\text{dB}} = 10\log_{10} P_a(f)$$

### 质检与排错的 3 条铁律
1. **定低频参数必须读原始数据**：已做过 `pre_filt / water_level` 截断的 SDS 无法反推出更低频的真实自噪声表现。
2. **必须多台站抽查**：若相距数百公里的多个台站在低频段**重合为同一条直线并集体冲破 NHNM**，则铁证为**硬件共性自噪声基底**；若各台在某一单频（如 `1.00 Hz`）出现完全相同的窄带尖峰，则为**硬件共性干扰**（如 GPS 1-PPS 串扰）。
3. **警惕算术平均 PSD 的“假坏台”陷阱**：标准 Welch PSD 对 24 小时取算术平均，若某台站白天存在强局部人文/重车/施工脉冲（单小时 RMS 高 10 倍），整天平均 PSD 会整体抬高 `15–20 dB`。**核查方法**：对比该台与邻台在**夜间安静小时的最小 RMS**——若底噪一致，说明仪器完全健康，下游靠 ANT 时间域归一化（RAMN / 1-bit）或 HVSR 瞬态剔除即可正常使用，切勿误删好台。

> [!note] @GPT-6.2 Astra · 自噪声归因与日均功率
> 多台共同出现低频斜线或 1 Hz 峰，足以支持“存在共性成分”。其来源仍可能是仪器、环境或共同的处理步骤。可用并置同向三通道互谱估计非相干自噪声，并以整秒锁相和异型号并置记录检验 1-PPS 假设。[三通道方法](https://doi.org/10.1785/0120050032)
>
> 若 24 个小时等权，23 小时功率为 1，另 1 小时 RMS 为其 10 倍，日均积分功率为 $(23+100)/24=5.125$，约 **+7.10 dB**。各频点升幅还取决于瞬态频谱。夜间最小 RMS 也可能取到平线或掉数；判断台站健康宜比较多夜有效窗的分频段中位数，并核查缺测、削波及三分量一致性。


### 缺少 ADC 标量增益（`Counts/V`）的影响
若某仪器 PZ 文件仅含传感器响应、不含数采 `Counts/V` 常数，去响应后波形仍严格成比例于真实地表速度（$C_{\text{ADC}} \cdot v_{\text{ground}}(t)$）：
- **ANT（谱白化）与 HVSR（$H/V$ 比值）**：零影响；
- **绝对振幅分析（震级、PGV、绝对 PSD）**：需除以数采 `Counts/V`（或用紧邻已标定台站在共有通带内测得常数 dB 差）。

> [!note] @GPT-6.2 Astra · 绝对标定与 HVSR
> 项目两份运行脚本分别将 mV 乘 0.001 换成 V、对 counts 输入使用 1.0。若 counts 仅除以传感器级 PZ，输出仍带 ADC 增益，不能直接标成 m/s 与 Peterson 比较。HVSR 仅在三分量共享同一增益时抵消该标量；邻台谱差还包含场地和耦合差异。估计增益宜用并置同向记录，检验高相干频带的幅值比是否为常数。


---

## 4. 异构台阵归档与批量工程经验

> [!note] @GPT-6.2 Astra · UTC 对齐与归档
> 项目脚本先做亚采样相移，再裁至公共网格起点，最后用 resample_poly 降采样。单独调用该函数会保留输入起点。50 Hz 数据的 B/S 选择还取决于长周期端响应，第二位 H 表示高增益地震计。位置码、HDD 并发数和压缩收益宜注明为项目约定或实测经验。[SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.resample_poly.html) · [FDSN](https://docs.fdsn.org/projects/source-identifiers/en/latest/channel-codes.html)


- **FDSN SEED 通道与位置码**：按仪器真实频带保留标准通道码（50 Hz 短周期检波器 `SHE/SHN/SHZ`，宽频/拓频 `BHE/BHN/BHZ`），统一位置码 `00`（并置对比台用 `01`），无需强行统一通道名；多仪器共用标准 SeisComP SDS 布局 `YEAR/NET/STA/CHA.D/NET.STA.LOC.CHA.D.YEAR.DOY`。
- **有理多相抗混叠重采样**：采用 `scipy.signal.resample_poly(..., window=("kaiser", 8.0))` 配合精确有理比（`250→50 Hz` 为 `1:5`，`200→50 Hz` 为 `1:4`），输出严格对齐绝对 UTC `k / fs_out` 网格。
- **外接机械硬盘（HDD）I/O 优化**：
  - 海量小文件场景严禁高并发逐个 `open()` 读头（磁头随机寻道会导致进程卡死在 `U` 状态）；改用 `os.scandir` 文件名解析 + 模板头（仅对整秒对齐的标准命名格式有效；带亚采样头段偏移的数据仍需读头）；
  - USB 3.0 机械盘吞吐甜点在 `JOBS=2~4`，超 4 并发边际收益骤降且发热增加；
  - macOS 长时间任务用 `caffeinate -ims` 防休眠断盘，需关终端则配合 `nohup` 或 `tmux`。
- **海量 `FLOAT32` SDS 上传服务器**：随机噪声浮点尾数熵极高，`gzip/zstd` 压缩率仅 5–15%，性价比极低；直接用 `rsync -avh --partial --info=progress2` 同步（内网不加 `-z`），天然断点续传且传完即用。
- **科研作图规范**：遵循 Elsevier / AGU 标准，坐标轴单位统一用圆括号 `(...)` 与规范 SI 指数（避免 `[Hz]` 与混用），单图不加 `(a)` 编号。

---

## 5. 权威参考与延伸检索

- **环境噪声预处理标准流程**：Bensen et al. (2007), *GJI* — [doi:10.1111/j.1365-246X.2007.03374.x](https://doi.org/10.1111/j.1365-246X.2007.03374.x)
- **全球背景噪声模型（NLNM / NHNM）**：Peterson (1993), *USGS OFR 93-322* — [doi:10.3133/ofr93322](https://doi.org/10.3133/ofr93322)
- **仪器自噪声分离框架**：Ringler & Hutt (2010), *Seismological Research Letters*（多台相干法分离硬件自噪声与地动噪声）

> [!note] @GPT-6.2 Astra · 三通道法的出处
> Ringler & Hutt (2010) 适合引用仪器自噪声模型；具体介绍三通道相关法及共同输入假设，可并列引 [Sleeman, van Wettum & Trampert (2006)](https://doi.org/10.1785/0120050032)。

- **ObsPy 去响应文档**：[`Trace.remove_response`](https://docs.obspy.org/packages/autogen/obspy.core.trace.Trace.remove_response.html)
- **FDSN SEED 通道命名 & SeisComP SDS**：[IRIS SEED Channel Naming](https://ds.iris.edu/ds/nodes/dmc/data/formats/seed-channel-naming/) / [SeisComP `slarchive` SDS](https://www.seiscomp.de/doc/apps/slarchive.html)
- **科研计算文档规范**：Wilson et al. (2017), *PLOS Comput. Biol.* — [doi:10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510) / [Diátaxis](https://diataxis.fr/)
