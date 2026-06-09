from modelscope import snapshot_download

local_dir = "./pretrained_models/VoxCPM2"
print(f"Downloading VoxCPM2 to {local_dir} ...")
snapshot_download("OpenBMB/VoxCPM2", local_dir=local_dir)
print("Done!")
