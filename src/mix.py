import librosa
import os
import json
import match
import numpy as np
import soundfile as sf
from itertools import combinations

with open('tracks.json', 'r') as f:
    tracks = json.load(f)

bpm1 = tracks['track_5.mp3']['tempo']
bpm2 = tracks['track_4.mp3']['tempo']
ratio = bpm1/bpm2

y1, sr1 = librosa.load('tracks/track_5.mp3')
y2, sr2 = librosa.load('tracks/track_4.mp3')

y2_stretched = librosa.effects.time_stretch(y2, rate=ratio)

extract_last_30_seconds = lambda y, sr: y[-30*sr:]
extract_first_30_seconds = lambda y, sr: y[:30*sr]

y1_segment = extract_last_30_seconds(y1, sr1)
y2_segment = extract_first_30_seconds(y2_stretched, sr2)

fade_out = np.linspace(1, 0, num=len(y1_segment))
fade_in = np.linspace(0, 1, num=len(y2_segment))

y1_faded = y1_segment * fade_out
y2_faded = y2_segment * fade_in
mixed = y1_faded + y2_faded

sf.write('output/crossfade_test.wav', mixed, sr1)