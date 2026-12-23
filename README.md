# Ultimate Vocal Remover 6

![UVR6](docs/images/UVR6_screenshot_zh.png)

[![Release](https://img.shields.io/github/release/yu-di-feng/UVR6.svg)](https://github.com/yu-di-feng/UVR6/releases/latest)
[![Upstream](https://img.shields.io/badge/upstream-Anjok07%2Fultimatevocalremovergui-blue)](https://github.com/Anjok07/ultimatevocalremovergui)

## 关于

Ultimate Vocal Remover（UVR）能把一首歌拆分成各个组成部分，比如人声、伴奏、鼓和贝斯。它使用最先进的 AI 模型，并且完全在你的本地电脑上运行。免费、开源。

UVR6 是 UVR5 的完全重写版：全新的界面、汇集社区模型的下载中心、新的网络结构、新的音频工具，以及一个"成品结果"窗口——保存之前就能试听各个音轨并进行混音。

- **支持本项目**
    - [Donate](https://www.buymeacoffee.com/uvr5)

## 本 Fork 的改动

本仓库是 [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui) 的同步 Fork（当前与上游 v6.0.3 同步），在上游基础上增加了：

- **简体中文界面**：全量翻译（3257 条，100% 覆盖），术语经过统一（vocal=人声、stem=音轨、ensemble=组合等），并捆绑 Qt 基础词汇的中文翻译
- **macOS（Apple Silicon）一键打包**：`packaging/macos/` 提供构建脚本，产出 UVR6.app 与 DMG，内置 Signalsmith 变速引擎
- **Apple Silicon 实测调参**：M 系列芯片上 MPS 后端的 VR batch size 经过实机测量（Auto 档 → batch 2，吞吐优先档 → 4），输出与 batch 1 逐位一致
- **退出崩溃修复**：后台任务未完成时退出不再产生崩溃报告（见 [uvr6/app.py](uvr6/app.py)）
- **语言回退加固**：操作系统语言为 zh 区域变体（zh_SG、zh_TW 等）时也能正确匹配到中文

### 构建 UVR6.app（macOS，Apple Silicon）

```sh
pip install -r requirements/base.txt -r requirements/macos.txt
sh packaging/macos/build_macos_app.sh
```

产物为 `dist/UVR6.app`，脚本同时生成 DMG。构建包含 MPS（Apple Silicon GPU）加速、可写的模型目录（`~/Library/Application Support/UVR/models`）和内置 Signalsmith 变速引擎。注意：bundle 使用 ad-hoc 签名，首次打开需在"系统设置 → 隐私与安全性"中允许，或右键打开。

也可以直接从源码运行：`python run_uvr6.py`。

## 新特性

- **全新界面。** 从零重建，内置主题与无障碍选项。
- **成品结果。** 保存之前即可试听各音轨、静音/独奏并混音。练习模式支持循环某一段并变调。
- **全新下载中心。** 所有模型汇总在一张表里，可排序、搜索，下载前就能看到每个模型的用途。
- **新网络结构。** BS-Roformer、Mel-Band Roformer、SpatialFormer、DeFormer、SCNet、Bandit、Apollo 等，与 MDX-Net、VR、Demucs 并列。
- **带权重的模型组合。** 对同一首歌运行多个模型，混合结果，并可让某个模型占更高权重。
- **音频工具。** 十四种工具集于一处，从 Time Stretch、Matchering 到 AutoMashup 和音频转 MIDI。
- **更多显卡支持。** NVIDIA GTX 900 系列到 RTX 50 系列、AMD Radeon、Intel Arc。
- **七种语言。** 英语、西班牙语、法语、简体中文、韩语、巴西葡萄牙语和日语（帮助指南同样翻译）。也可以安装他人制作的语言包。
- **命令行工具。** `UVR_CLI` 可以从脚本分离歌曲，无需打开窗口。

## 下载

### macOS（本 Fork 提供）

从本仓库的 [Release 页面](https://github.com/yu-di-feng/UVR6/releases/latest)下载：

| 下载 | 适用机型 | 系统要求 |
|---|---|---|
| **UVR6-macOS-arm64.dmg** | M1 及更新的 Apple Silicon 芯片 | macOS Ventura 13.4 或更新 |

DMG 为标准拖拽安装布局（拖入 Applications 即完成安装）。首次打开如被 Gatekeeper 拦截，右键打开或在系统设置中允许。

#### 命令行高速下载（aria2）

DMG 较大（约 546 MB），网络不稳定时可用 [aria2](https://aria2.github.io/) 多线程断点下载：

```sh
brew install aria2
aria2c -x 16 -s 16 -d ~/downloads https://github.com/yu-di-feng/UVR6/releases/download/v6.0.0-macos-zh/UVR6-macOS-arm64.dmg
```

- `-x 16 -s 16`：16 个连接、16 段并行，通常比浏览器下载快数倍
- `-d ~/downloads`：保存到 `~/downloads` 目录（可改为任意路径）
- 中断后重新运行同一命令即可断点续传

### Windows / 官方 Mac 版

所有官方安装包在上游 [Release 页面](https://github.com/Anjok07/ultimatevocalremovergui/releases/latest)：

### Windows

UVR6 需要 64 位 Windows 10 或 Windows 11。选择与显卡匹配的安装包：

| 安装包 | 显卡 |
|---|---|
| **UVR6** | NVIDIA GeForce GTX 900 系列到 RTX 40 系列。没有受支持显卡的电脑也选这个，UVR 会在处理器上运行 |
| **UVR6 for RTX 50 Series** | NVIDIA GeForce RTX 50 系列 |
| **UVR6 for AMD Radeon** | AMD Radeon RX 7000 和 RX 9000 系列 |
| **UVR6 DirectML** | 较旧的 AMD Radeon（RX 400 到 RX 6000 系列）和 Intel Arc，需要 Windows 10 2004 或更新 |

请注意：
- 如果选择的安装包与显卡不匹配，安装程序会在安装前提示正确的版本。
- 每个安装包都自带一个模型，装好就能分离歌曲；其余模型在 UVR6 内的下载中心下载，请预留额外磁盘空间。
- 请只从本页面或官方渠道下载 UVR：[uvr6.ai](https://uvr6.ai)、[ultimatevocalremover.com](https://ultimatevocalremover.com) 和 [ultimatevocalremover.ai](https://ultimatevocalremover.ai)。这些是唯一的官方下载渠道。

### 官方 Mac 版

上游官方也提供两个 Mac 版本（不含本 Fork 的中文与调参改动）：

| 下载 | 适用机型 | 系统要求 |
|---|---|---|
| **UVR6 for Apple Silicon**（arm64 文件） | M1 或更新的 Mac | Ventura 13.4 或更新 |
| **UVR6 for Intel**（x86_64 文件） | Intel 处理器的 Mac | Monterey 12 或更新 |

### Linux

在上游 Mac 版之后推出。

### 还在找 UVR5？

UVR v5.6 仍然可用，可以与 UVR6 并存安装，互不影响。

- [UVR v5.6 各平台下载](https://github.com/Anjok07/ultimatevocalremovergui/releases/tag/v5.6)
- [UVR v5.6 源码](https://github.com/Anjok07/ultimatevocalremovergui/tree/uvr5)

## 了解更多

UVR6 内置的帮助指南已大幅扩充，解释了每一个选项的作用、适用场景以及不确定时该如何选择，因此本页不再重复。点击 UVR6 中的问号按钮或按 F1 即可打开；把鼠标悬停在任意选项上也会显示简短说明。

- [安装](docs/INSTALLATION.md)：选择哪个安装包、Windows 警告与首次启动
- [功能](docs/FEATURES.md)：UVR6 能做什么的简明导览
- [音频工具](docs/AUDIO_TOOLS.md)：十四种工具与音频转 MIDI 模型的获取方式
- [命令行](docs/COMMAND_LINE.md)：`UVR_CLI` 全部命令及示例
- [故障排查](docs/TROUBLESHOOTING.md)：日志、GPU 安全模式与问题反馈
- [从源码构建](docs/BUILDING_FROM_SOURCE.md)：面向开发者

## 隐私：UVR 何时联网

你的音频永远不会离开你的电脑。每个模型都在你自己的处理器或显卡上运行。UVR 没有账号、没有追踪、没有统计分析、没有广告，从不发送你的文件、文件名、文件夹、设置或任何硬件信息。

UVR 会在少数情况下联网，每一项都是普通下载：UVR 请求文件，不发送任何与你有关的信息。请求中唯一附加的是它自身的版本号（如 `UVR6/v6.0.3`）。与任何下载一样，应答的网站能看到你的 IP 地址。这些网站几乎都是 GitHub，部分模型来自 Hugging Face、Google Drive、Zenodo 和 Meta 的文件服务器。

**UVR 启动时自动进行**

| 内容 | 目的 | 如何关闭 |
| --- | --- | --- |
| 对 github.com 的简短连通性检查 | 判断下载中心是否可用 | 以 `--offline` 启动 UVR |
| 公告 | 开发者的新闻，显示在帮助指南中 | 以 `--offline` 启动 UVR |
| 更新检查 | 有新版本时通知你 | 以 `--offline` 启动 UVR |
| 模型信息表 | 保持 UVR 对每个模型的设置信息为最新 | 以 `--offline` 启动 UVR |
| 每日计数（每天一次） | 让开发者大致了解每天有多少份 UVR 被打开。只下载一个极小的文件，由 GitHub 统计下载。无 ID，无个人信息 | 在"常规"页取消勾选 **Count this copy** |

**仅在你主动请求时**

- **下载中心：** 打开时的模型列表，以及你选择下载的模型。
- **从 Hugging Face 链接安装：** 你粘贴的链接处的文件。
- **更新：** 只有你点击 **Download and Install** 时才下载新版本；除非你在"常规"页同意了自动更新，否则不会自动进行。
- **链接：** Donate、Report a Problem 以及帮助指南中的链接会在你的浏览器中打开。

**永远不会发生的事**

- 崩溃报告与支持日志只保存在你的电脑上，UVR 从不上传；如需分享，由你自己发送。
- 分离、转换或播放音频期间不发送任何数据。

使用 `--offline` 时，UVR 不进行任何联网，除下载外的一切功能照常工作。

## 许可证

**Ultimate Vocal Remover** 的代码基于 [MIT 许可证](LICENSE)。

请注意：
- MIT 许可证只覆盖 UVR 的代码，不覆盖 UVR 集成的库、程序、字体、网络或模型——它们各自保留其作者设定的许可证，全部清单见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
- MIT 许可证覆盖代码，不覆盖名称。**Ultimate Vocal Remover**、**UVR**、**UVR5**、**UVR6** 这些名称和 UVR 徽标未授权他人使用。欢迎基于代码进行开发，但请不要将这些名称或徽标用于你自己的应用、网站、服务或下载页，或任何暗示官方出品的场景。唯一的官方网站是 [uvr6.ai](https://uvr6.ai)、[ultimatevocalremover.com](https://ultimatevocalremover.com) 和 [ultimatevocalremover.ai](https://ultimatevocalremover.ai)。UVR 是免费软件，任何其他使用 UVR 名称或收费的网站都与本项目无关。唯一的例外是 UVR Online（uvronline.app），一个获准使用 UVR 名称的独立网站。
- 下载中心里的模型来自社区的许多作者，请在自己的作品中使用前查看各模型的许可证并注明作者。
- 所有希望使用 UVR 代码或模型的第三方开发者，请遵守 MIT 许可证并注明 UVR 及其开发者。

## 致谢

- **核心开发者**
    - [Anjok07](https://github.com/anjok07)

- ⭐ **特别感谢**
    - [aufr33](https://github.com/aufr33)：共同开发了 UVR5 并训练了 UVR 的众多知名模型。

- **测试者**
    - 感谢所有在发布前测试 UVR6 的人，尤其是 becruily 和 isling。

- **翻译**
    - [KB-FW](https://github.com/KB-FW)：将 UVR6 翻译为韩语。谢谢！

- **UVR5 致谢**
    - [ZFTurbo](https://github.com/ZFTurbo)：创建并训练了 MDX23C 模型。
    - [DilanBoskan](https://github.com/DilanBoskan)：你在项目初期的贡献对 UVR 的成功至关重要。谢谢！
    - [Bas Curtiz](https://www.youtube.com/user/bascurtiz)：为 UVR5 和 UVR6 设计了官方徽标、图标、横幅和启动画面。
    - [tsurumeso](https://github.com/tsurumeso)：开发了最初的 VR 架构代码。
    - [Kuielab & Woosung Choi](https://github.com/kuielab)：开发了最初的 MDX-Net AI 代码。
    - [Adefossez & Demucs](https://github.com/facebookresearch/demucs)：开发了最初的 Demucs AI 代码。
    - [KimberleyJSN](https://github.com/KimberleyJensen)：为 MDX-Net 和 Demucs 训练脚本的实现提供了指导和帮助。谢谢！
    - [Hv](https://github.com/NaJeongMo/Colab-for-MDX_B)：协助在 MDX-Net AI 代码中实现分块。谢谢！
<details>
  <summary>网络结构与研究</summary>

UVR6 使用以下网络结构。感谢它们的作者。

- [vocal-remover (VR Architecture)](https://github.com/tsurumeso/vocal-remover)：tsurumeso
- [KUIELab MDX-Net](https://github.com/kuielab/mdx-net)：KUIELab 与 Woosung Choi
- [Demucs](https://github.com/facebookresearch/demucs)：Alexandre Defossez 与 Meta Platforms, Inc.
- [Music Source Separation Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)：Roman Solovyev (ZFTurbo)。MDX23C、Roformer、SCNet 和 Bandit 的训练与参考代码。
- [BS-RoFormer 和 Mel-Band RoFormer](https://github.com/lucidrains/BS-RoFormer)：Phil Wang (lucidrains)，基于 ByteDance 的论文
- [DeFormer](https://github.com/facebookresearch/DeFormer)：Or Tal 与 Yossi Adi (Meta)。UVR6 以自己的代码运行 DeFormer 模型。
- [SCNet](https://github.com/starrytong/SCNet)：Weinan Tong (starrytong) 及合作者
- [Bandit](https://github.com/kwatcharasupat/bandit)：Karn N. Watcharasupat
- [Bandit v2](https://github.com/kwatcharasupat/bandit-v2)：Karn N. Watcharasupat、Chih-Wei Wu 与 Iroro Orife
- [Dynamic Band Splitting (DBS-BSRNN)](https://github.com/JusperLee/Dynamic-Band-Splitting)：Kai Li (JusperLee)
- [SubRoformer](https://github.com/ArchiMickey/SubRoformer)：ArchiMickey
- [Music source separation (ViT Mel RoFormer reference)](https://github.com/qiuqiangkong/music_source_separation)：Qiuqiang Kong
- [Apollo](https://github.com/JusperLee/Apollo)：Kai Li (JusperLee)
- [MedleyVox](https://github.com/jeonchangbin49/MedleyVox)：Chang-Bin Jeon 及合作者
- [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution)：Haohe Liu 及合作者
- [UniverSR](https://github.com/woongzip1/UniverSR)：Woongjib Choi 及合作者
- [Historical recordings denoiser](https://github.com/eloimoliner/bwe_historical_recordings)：Eloi Moliner 与 Vesa Välimäki
- [Matchering](https://github.com/sergree/matchering)：Sergree
- [MuScriptor](https://github.com/muscriptor/muscriptor)：Simon Rouard、Michael Krause、Axel Roebel、Carl-Johann Simon-Gabriel 与 Alexandre Defossez

</details>

<details>
  <summary>模型作者</summary>

下载中心提供这些作者的模型。感谢你们的分享。

- [ZFTurbo](https://github.com/ZFTurbo/Music-Source-Separation-Training)：MDX23C、SCNet 和 BS-Polarformer 模型、MVSep，以及许多较新网络所遵循的训练代码。
- viperx：BS-Roformer 和 Mel-Band Roformer 人声模型。
- [Kimberley Jensen](https://huggingface.co/KimberleyJSN/melbandroformer)：Kim Vocal 1 和 2、Kim Inst 与 MelBand Roformer Kim。
- [unwa](https://huggingface.co/pcunwa)：BS-Roformer 和 Mel-Band Roformer 模型。
- [Gabox](https://huggingface.co/GaboxR67/MelBandRoformers)：Mel-Band Roformer 模型。
- jarredou：DrumSep（与 aufr33 合作）以及 BigShifts 方法。
- becruily：Mel-Band Roformer Deux。
- Lew：Apollo Universal 与 Vocal Enhancer 模型。
- [JusperLee](https://github.com/JusperLee/Apollo)：Apollo MP3 修复模型。
- [anvuew](https://huggingface.co/anvuew)：BS-Roformer 卡拉OK与去混响模型。
- [gilliaan](https://huggingface.co/gilliaan/Stereoize-Models)：SpatialFormer 网络及其模型，以及 Duality 和 Stereoize 模型。
- wesleyr36：幻象中心与相似度模型。
- [Lambda001](https://huggingface.co/Lambda001/BandSplitPolarFormers)：BS-Polarformer 独唱模型。
- [XLANCE Lab](https://huggingface.co/chenxie95/xlance-msr-ckpt)：xlance MSR 模型。
- [GiantAILab](https://huggingface.co/GiantAILab/YingMusic-SVC)：BS-Roformer Karaoke 3 Stem。
- FoxJoy：去回声、去混响与降噪模型。
- drypaint：VR6 贝斯与女高音模型。
- aname：SCNet Huge 4 Stem。
- [Cyru5](https://huggingface.co/Cyru5/MedleyVox)：MedleyVox 人声权重。
- [pitbulldale305](https://huggingface.co/pitbulldale305/pitbull_UniverSR_EDM_epoch206)：UniverSR EDM 检查点。

</details>

## 缺少了谁的署名？

UVR 建立在很多人的工作之上，我希望每一位都得到署名。如果 UVR 中的某个模型、功能或方法缺少署名，或署名有误，请告诉我！

请提交 Pull Request 将名字添加到上面的[致谢](#致谢)中，并附上作品链接。说明它的用途和来源，我会把它加在这里和 UVR 内的致谢里。

## 参与贡献

- 有兴趣参与 **Ultimate Vocal Remover** 持续开发的朋友，请提交 Pull Request，我们会审阅。
- 本项目 100% 开源，任何人都可以自由使用和修改。
- 我们只维护 **Ultimate Vocal Remover** 应用本身的开发与支持；社区模型由其各自的作者支持。

## 开发历程

通往 UVR6 的开发记录见 [Issue 2399](https://github.com/Anjok07/ultimatevocalremovergui/issues/2399)。

## 参考文献

- [1] Takahashi et al., "Multi-scale Multi-band DenseNets for Audio Source Separation", https://arxiv.org/pdf/1706.09588.pdf
