# 洛琪希声音克隆 — 唱歌音频生成任务

## 目标

使用洛琪希的干声音频训练 RVC 模型，将任意歌曲原唱转换成洛琪希的声音进行演唱。

## 已完成

- [x] VoxCPM2 环境部署（conda env: `dl-lab`）
- [x] VoxCPM2 模型下载（`./pretrained_models/VoxCPM2`）
- [x] 基础 TTS 测试通过
- [x] 声音克隆测试通过（参考音频：`reference_audio.wav`，10秒截取）

## 待完成

### 1. 部署 RVC-WebUI

- 项目地址：https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- 备选（更现代的界面）：https://github.com/itsmeDunkDunk/applio
- 使用 `dl-lab` 环境或新建专用环境

### 2. 准备训练数据

- 训练素材：`D:\AppCode\langchain\VoxCPM\module_for_VoxCPM\13分钟洛琪希干声（可用于ai训练）.mp4`
- 需要从中提取完整音频（16kHz 单声道 WAV）
- RVC 建议训练数据：10-20 分钟干声，越长越好

### 3. 训练 RVC 模型

- 用洛琪希干声训练 voice model
- 训练时长预计 30-60 分钟（取决于 GPU）

### 4. 推理生成

- 准备目标歌曲的原唱干声（人声分离，可用 UVR5 或 Demucs）
- 用 RVC 将原唱干声转换为洛琪希声音
- 混流：转换后人声 + 伴奏 = 成品

## 参考资料

- RVC-WebUI 文档：https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Applio（RVC 现代分支）：https://github.com/itsmeDunkDunk/applio
- 人声分离工具 UVR5：https://ultimatevocalremover.com/
- 人声分离工具 Demucs：https://github.com/facebookresearch/demucs
