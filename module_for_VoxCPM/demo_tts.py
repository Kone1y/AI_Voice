import traceback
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

for i, (name, text) in enumerate([
    ("basic", "VoxCPM2是目前推荐使用的多语言语音合成版本。"),
    ("voice_design", "(年轻女性，声音温柔甜美)你好，欢迎使用VoxCPM2！"),
    ("english", "Welcome to VoxCPM2, the latest multilingual text-to-speech system."),
], 1):
    print(f"\n[{i}/3] Generating: {name}")
    try:
        wav = model.generate(text=text, cfg_value=2.0, inference_timesteps=10)
        out_file = f"output_{name}.wav"
        sf.write(out_file, wav, model.tts_model.sample_rate)
        print(f"Saved: {out_file}")
    except Exception as e:
        print(f"Error generating '{name}': {e}")
        traceback.print_exc()

print("\nAll done!")
