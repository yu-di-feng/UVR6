# Ultimate Vocal Remover 6（终极人声分离器 6）

![UVR6](docs/images/UVR6_screenshot_zh.png)

[![Release](https://img.shields.io/github/release/anjok07/ultimatevocalremovergui.svg)](https://github.com/anjok07/ultimatevocalremovergui/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/anjok07/ultimatevocalremovergui/total.svg)](https://github.com/anjok07/ultimatevocalremovergui/releases)

## 简介

Ultimate Vocal Remover（UVR）可以把一首歌分离成各个组成部分，例如人声、伴奏、鼓和贝斯。它使用最先进的 AI 模型，并且完全在你的本地电脑上运行。免费且开源。

UVR6 是对 UVR5 的彻底重写：全新的界面、汇集社区模型的下载中心、新的神经网络、新的音频工具，以及一个"完成结果"窗口——你可以在保存之前试听各条音轨并把它们混合起来。

## 本 Fork 的改动

本 fork 在官方 UVR6 的基础上增加了：

- **macOS（Apple Silicon）构建。** 一条命令即可通过 PyInstaller 打包出原生 arm64 的 `UVR6.app`，内置 MPS GPU 加速和 Signalsmith 变速引擎。
- **简体中文。** 全部 3035 条界面字符串的完整翻译（包括帮助指南）。自动跟随系统语言，也可以随时在设置中切换。
- **Apple Silicon 实测调优。** 使用项目自带的基准工具在 M4 Mac Mini（16 GB）上实测了 MPS 的 VR 批次大小：Auto 档取 2，Maximum Throughput 档取 4，输出与批次 1 完全一致。
- **退出崩溃修复。** 之前在慢速后台任务（模型表刷新）尚未结束时退出程序，会触发 SIGABRT 崩溃报告；现在宽限期结束后应用会安静退出，你的设置在此前已保存。

详见 [从源码构建](docs/BUILDING_FROM_SOURCE.md) 和下方的 macOS 章节。

- **支持本项目**
    - [捐赠](https://www.buymeacoffee.com/uvr5)

## 新特性

- **全新界面。** 从零重构，内置主题与无障碍选项。
- **完成结果窗口。** 试听各条音轨，静音/独奏，保存前先混合。练习模式支持循环播放某一段并变调。
- **全新下载中心。** 所有模型汇集在一张表格里，可排序、搜索，下载前就能了解每个模型的用途。
- **新架构。** BS-Roformer、Mel-Band Roformer、SCNet、Bandit、Apollo 等，与 MDX-Net、VR、Demucs 并列。
- **带权重的模型组合。** 对同一首歌运行多个模型，混合它们的结果，还可以让某个模型占更大的权重。
- **音频工具。** 十四种工具汇集一处：从变速与 Matchering 到 AutoMashup 和音频转 MIDI。
- **支持更多显卡。** NVIDIA 从 GTX 900 系列到 RTX 50 系列、AMD Radeon 以及 Intel Arc。
- **西班牙语、法语和简体中文。** 整个应用（含帮助指南）均已翻译。
- **命令行工具。** `UVR_CLI`（或 `python -m uvr6.cli`）可以在脚本里分离歌曲，无需打开窗口。

## Windows 下载

UVR6 需要 64 位 Windows 10 或 Windows 11。所有下载都在[发布页面](https://github.com/Anjok07/ultimatevocalremovergui/releases/latest)。请选择与你的显卡匹配的安装包：

| 安装包 | 显卡 |
|---|---|
| **UVR6** | NVIDIA GeForce GTX 900 系列至 RTX 40 系列。如果没有受支持的显卡也选这个，此时 UVR 会在处理器上运行。 |
| **UVR6 for RTX 50 Series** | NVIDIA GeForce RTX 50 系列 |
| **UVR6 for AMD Radeon** | AMD Radeon RX 7000 和 RX 9000 系列 |
| **UVR6 DirectML** | 较老的 AMD Radeon 显卡（RX 400 至 RX 6000 系列）和 Intel Arc |

请注意：
- 如果选择的安装包与显卡不匹配，安装程序会在安装前提示你改选哪一个。
- 每个安装包都自带一个模型，装好即可直接分离歌曲。其余模型可以在 UVR6 内的下载中心下载，请预留额外的磁盘空间。
- 请只从本页面或 [ultimatevocalremover.com](https://ultimatevocalremover.com) 下载 UVR，这两个是唯一的官方下载渠道。

### Mac 和 Linux

- **Windows：** 现已提供（官方安装包）。
- **Mac：** 本 fork 已支持在 Apple Silicon 上原生构建和运行 UVR6（见下文）。Linux：在 Mac 版之后推出。

## 在 macOS（Apple Silicon）上构建 UVR6.app

在仓库根目录、已安装 `requirements/base.txt` 和 `requirements/macos.txt` 的 venv 中执行：

```
sh packaging/macos/build_macos_app.sh
```

脚本会编译 Signalsmith 变速引擎、按需生成应用图标并运行 PyInstaller，最终产出 `dist/UVR6.app` —— 一个可以双击或拷贝到别处的原生 arm64 应用包。

构建为 Mac 做的设置：

- **MPS GPU 加速。** torch 会自动选择 Apple Silicon 的 MPS 后端（GPU 转换开启）。MPS 未实现的算子会自动回退到 CPU，而不是报错。
- **可写的模型目录。** 模型存放在 `~/Library/Application Support/UVR/models`，而不是应用包内部。可以通过 `UVR_MODELS_DIR` 或 `--models-dir` 指定其他目录。
- **内置 Signalsmith。** 脚本会一次性编译该变速引擎并打进应用包；Rubber Band 仍是回退方案。

注意：
- 应用为 ad-hoc 签名。在另一台 Mac 上首次打开时，Gatekeeper 可能要求你右键 → 打开。
- 如果不想要应用包、只想从源码运行，请按[从源码构建](docs/BUILDING_FROM_SOURCE.md)使用 `macos.txt` 组合（`pip install -r requirements/base.txt -r requirements/macos.txt`，然后 `python run_uvr6.py`）。

### 在找 UVR5？

UVR v5.6 仍可供继续使用。UVR5 和 UVR6 可以并存，安装 UVR6 不会移除或改动 UVR5。

- [UVR v5.6 的 Windows、Mac 和 Linux 下载](https://github.com/Anjok07/ultimatevocalremovergui/releases/tag/v5.6)
- [UVR v5.6 源代码](https://github.com/Anjok07/ultimatevocalremovergui/tree/uvr5)

## 了解更多

UVR6 内置的帮助指南已大幅扩充，解释了每一个选项：它做什么、什么时候用、不确定时该怎么选。因此本页不再重复这些内容。点击 UVR6 中的问号按钮或按 F1 即可打开，把鼠标悬停在任意选项上还能看到简短说明。

- [安装](docs/INSTALLATION.md)：如何挑选安装包、Windows 的警告提示，以及首次启动。
- [功能](docs/FEATURES.md)：UVR6 能做什么的简短导览。
- [音频工具](docs/AUDIO_TOOLS.md)：十四种工具，以及如何获取音频转 MIDI 的模型。
- [命令行](docs/COMMAND_LINE.md)：`UVR_CLI` 的全部命令与示例。
- [故障排查](docs/TROUBLESHOOTING.md)：日志、GPU 安全模式，以及如何报告问题。
- [从源码构建](docs/BUILDING_FROM_SOURCE.md)：面向开发者。

## 许可证

**Ultimate Vocal Remover** 的代码采用 [MIT 许可证](LICENSE)。

请注意：
- MIT 许可证只覆盖 UVR 的代码，不覆盖 UVR 集成的各种库、程序、字体、网络和模型。它们各自保留自己的许可证，由各自的作者设定。全部内容及其作者与许可证见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
- MIT 许可证覆盖代码，但不覆盖名称。**Ultimate Vocal Remover**、**UVR**、**UVR5**、**UVR6** 这些名称以及 UVR 的标志并未授权他人使用。欢迎你在代码之上构建，但请不要把这些名称或标志用于你自己的应用、网站、服务或下载页，也不要以任何暗示官方或出自我们的方式使用。
- 下载中心的模型来自社区中的许多人。请在你自己的作品中使用前查看每个模型的许可证，并注明其作者。
- 所有希望使用 UVR 代码或模型的第三方应用开发者，请通过注明 UVR 及其开发者来遵守 MIT 许可证。

## 致谢

- **核心开发者**
    - [Anjok07](https://github.com/anjok07)

- ⭐ **特别感谢**
    - [aufr33](https://github.com/aufr33)：共同开发了 UVR5 并训练了许多 UVR 的代表性模型。没有 aufr33 就没有今天的 UVR。

- **测试者**
    - 感谢所有在 UVR6 发布前参与测试的人，尤其是 becruily 和 isling。

- **UVR5 致谢**
    - [ZFTurbo](https://github.com/ZFTurbo)：创建并训练了 MDX23C 模型。
    - [DilanBoskan](https://github.com/DilanBoskan)：你在项目早期的贡献是 UVR 成功的关键，谢谢！
    - [Bas Curtiz](https://www.youtube.com/user/bascurtiz)：为 UVR5 和 UVR6 设计了官方标志、图标、横幅和启动画面。
    - [tsurumeso](https://github.com/tsurumeso)：开发了最初的 VR 架构代码。
    - [Kuielab & Woosung Choi](https://github.com/kuielab)：开发了最初的 MDX-Net AI 代码。
    - [Adefossez & Demucs](https://github.com/facebookresearch/demucs)：开发了最初的 Demucs AI 代码。
    - [KimberleyJSN](https://github.com/KimberleyJensen):为 MDX-Net 和 Demucs 训练脚本的实现提供了建议和帮助，谢谢！
    - [Hv](https://github.com/NaJeongMo/Colab-for-MDX_B)：帮助在 MDX-Net AI 代码中实现了分块处理，谢谢！

<details>
  <summary>网络与研究</summary>

UVR6 使用以下网络，感谢它们的作者。

- [vocal-remover（VR 架构）](https://github.com/tsurumeso/vocal-remover)：tsurumeso
- [KUIELab MDX-Net](https://github.com/kuielab/mdx-net)：KUIELab 与 Woosung Choi
- [Demucs](https://github.com/facebookresearch/demucs)：Alexandre Defossez 与 Meta Platforms, Inc.
- [Music Source Separation Training](https://github.com/ZFTurbo/Music-Source-Separation-Training)：Roman Solovyev（ZFTurbo）。MDX23C、Roformer、SCNet 与 Bandit 的训练与参考代码。
- [BS-RoFormer 与 Mel-Band RoFormer](https://github.com/lucidrains/BS-RoFormer)：Phil Wang（lucidrains），基于 ByteDance 的论文
- [SCNet](https://github.com/starrytong/SCNet)：Weinan Tong（starrytong）及合著者
- [Bandit](https://github.com/kwatcharasupat/bandit)：Karn N. Watcharasupat
- [Bandit v2](https://github.com/kwatcharasupat/bandit-v2)：Karn N. Watcharasupat、Chih-Wei Wu 与 Iroro Orife
- [Dynamic Band Splitting（DBS-BSRNN）](https://github.com/JusperLee/Dynamic-Band-Splitting)：Kai Li（JusperLee）
- [SubRoformer](https://github.com/ArchiMickey/SubRoformer)：ArchiMickey
- [Music source separation（ViT Mel RoFormer 参考）](https://github.com/qiuqiangkong/music_source_separation)：Qiuqiang Kong
- [Apollo](https://github.com/JusperLee/Apollo)：Kai Li（JusperLee）
- [MedleyVox](https://github.com/jeonchangbin49/MedleyVox)：Chang-Bin Jeon 及合著者
- [AudioSR](https://github.com/haoheliu/versatile_audio_super_resolution)：Haohe Liu 及合著者
- [UniverSR](https://github.com/woongzip1/UniverSR)：Woongjib Choi 及合著者
- [历史录音降噪器](https://github.com/eloimoliner/bwe_historical_recordings)：Eloi Moliner 与 Vesa Välimäki
- [Matchering](https://github.com/sergree/matchering)：Sergree
- [MuScriptor](https://github.com/muscriptor/muscriptor)：Simon Rouard、Michael Krause、Axel Roebel、Carl-Johann Simon-Gabriel 与 Alexandre Defossez

</details>

<details>
  <summary>模型作者</summary>

下载中心提供来自以下作者的模型，感谢他们的分享。

- [ZFTurbo](https://github.com/ZFTurbo/Music-Source-Separation-Training)：MDX23C、SCNet 和 BS-Polarformer 模型、MVSep，以及许多新网络所遵循的训练代码。
- viperx：BS-Roformer 与 Mel-Band Roformer 人声模型。
- [Kimberley Jensen](https://huggingface.co/KimberleyJSN/melbandroformer)：Kim Vocal 1 和 2、Kim Inst 与 MelBand Roformer Kim。
- [unwa](https://huggingface.co/pcunwa)：BS-Roformer 与 Mel-Band Roformer 模型。
- [Gabox](https://huggingface.co/GaboxR67/MelBandRoformers)：Mel-Band Roformer 模型。
- jarredou：DrumSep，与 aufr33 合作。
- [anvuew](https://huggingface.co/anvuew)：BS-Roformer 卡拉OK与去混响模型。
- [gilliaan](https://huggingface.co/gilliaan/Stereoize-Models)：Duality 与 Stereoize 模型。
- wesleyr36：phantom centre 与 similarity 模型。
- [Lambda001](https://huggingface.co/Lambda001/BandSplitPolarFormers)：BS-Polarformer 独唱人声模型。
- [XLANCE Lab](https://huggingface.co/chenxie95/xlance-msr-ckpt)：xlance MSR 模型。
- [GiantAILab](https://huggingface.co/GiantAILab/YingMusic-SVC)：BS-Roformer Karaoke 3 Stem。
- FoxJoy：去回声、去混响和降噪模型。
- drypaint：VR6 贝斯与女高音模型。
- aname：SCNet Huge 4 Stem。
- [Cyru5](https://huggingface.co/Cyru5/MedleyVox)：MedleyVox 人声权重。
- [pitbulldale305](https://huggingface.co/pitbulldale305/pitbull_UniverSR_EDM_epoch206)：UniverSR 的 EDM 检查点。

</details>

## 参与贡献

- 有兴趣参与 **Ultimate Vocal Remover** 持续开发的朋友，欢迎提交 pull request，我们会逐一审阅。
- 本项目 100% 开源，任何人都可以自由使用和修改。
- 我们只维护 **Ultimate Vocal Remover** 应用本身的开发与支持；社区模型由其各自的作者提供支持。

## 开发历史

UVR6 发布前的开发动态记录在 [Issue 2399](https://github.com/Anjok07/ultimatevocalremovergui/issues/2399)。

## 参考文献

- [1] Takahashi et al., "Multi-scale Multi-band DenseNets for Audio Source Separation", https://arxiv.org/pdf/1706.09588.pdf
