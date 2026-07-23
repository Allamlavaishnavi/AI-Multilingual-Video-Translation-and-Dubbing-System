import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import torch
print("Loading torch...")
import numpy as np
x = torch.zeros(10)
print("Loading demucs...")
from demucs.pretrained import get_model
from demucs.apply import apply_model
model = get_model('htdemucs')
model.eval()
print("Loading whisper...")
from faster_whisper import WhisperModel
model2 = WhisperModel('base', device='cpu', compute_type='int8')
print("Done!")
