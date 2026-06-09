"""
VoxCPM2 声音克隆 Demo
步骤1: 从MP4提取音频，截取一段10秒片段作为参考音频
步骤2: 使用参考音频进行声音克隆
"""
import os
import subprocess
import traceback

# ===== Step 1: 用 imageio_ffmpeg 自带的 ffmpeg 提取并截取参考音频 =====
print("=" * 50)
print("Step 1: 提取并截取参考音频")
print("=" * 50)

mp4_path = "13分钟洛琪希干声（可用于ai训练）.mp4"
ref_wav = "reference_audio.wav"

if not os.path.exists(mp4_path):
    print(f"ERROR: 找不到文件 {mp4_path}")
    exit(1)

try:
    import imageio_ffmpeg
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    print(f"Using ffmpeg: {ffmpeg_path}")
except ImportError:
    print("imageio_ffmpeg not found, searching system ffmpeg...")
    ffmpeg_path = "ffmpeg"

cmd = [
    ffmpeg_path,
    "-y",
    "-ss", "1.0",            # 从第1秒开始
    "-t", "10.0",            # 截取10秒
    "-i", mp4_path,
    "-ar", "16000",           # 16kHz
    "-ac", "1",               # 单声道
    "-sample_fmt", "s16",     # 16bit
    ref_wav,
]

print(f"Extracting: {mp4_path} -> {ref_wav}")
result = subprocess.run(cmd, capture_output=True, text=True)
if result.returncode != 0:
    print(f"ffmpeg error:\n{result.stderr}")
    exit(1)
print(f"Saved reference audio: {ref_wav}")

# ===== Step 2: 加载模型并进行声音克隆 =====
print("\n" + "=" * 50)
print("Step 2: 加载模型并生成克隆语音")
print("=" * 50)

from voxcpm import VoxCPM
import soundfile as sf

model_path = "./pretrained_models/VoxCPM2"
print("Loading VoxCPM2 model...")
try:
    model = VoxCPM.from_pretrained(model_path, load_denoiser=False)
    print("Model loaded!")
except Exception as e:
    print(f"Error loading model: {e}")
    traceback.print_exc()
    exit(1)

# 声音克隆 - 基础
print("\n[1/3] Voice Clone (basic)...")
try:
    wav = model.generate(
        text="洛琪希的声音克隆测试，你好呀。",
        reference_wav_path=ref_wav,
        cfg_value=2.0,
        inference_timesteps=10,
    )
    sf.write("output_clone_basic.wav", wav, model.tts_model.sample_rate)
    print("Saved: output_clone_basic.wav")
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()

# 声音克隆 - 带风格控制
print("\n[2/3] Voice Clone (with style control)...")
try:
    wav = model.generate(
        text="(稍快一点，欢快的语气)洛琪希的声音克隆测试，今天天气真好呢！",
        reference_wav_path=ref_wav,
        cfg_value=2.0,
        inference_timesteps=10,
    )
    sf.write("output_clone_styled.wav", wav, model.tts_model.sample_rate)
    print("Saved: output_clone_styled.wav")
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()

# 声音克隆 - 英文
print("\n[3/3] Voice Clone (English)...")
try:
    wav = model.generate(
        text="This is a voice cloning demo using VoxCPM2.",
        reference_wav_path=ref_wav,
        cfg_value=2.0,
        inference_timesteps=10,
    )
    sf.write("output_clone_english.wav", wav, model.tts_model.sample_rate)
    print("Saved: output_clone_english.wav")
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()

print("\nAll done!")
