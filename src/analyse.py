import librosa
import os
import json
import match
import numpy as np
from itertools import combinations


files = [f for f in os.listdir('tracks') if f.endswith('.mp3')]
print(f"Files in tracks directory: {files}")
tracks = {}

for file in files:
    y, sr = librosa.load(f'tracks/{file}')
    duration = librosa.get_duration(y=y, sr=sr)
    # print(f"{file} Duration: {duration:.2f} seconds")
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    # print(f"{file} Estimated Tempo: {tempo} BPM")
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    row_idx = np.argmax(np.mean(chroma, axis=1))
    notes = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    # print(f"{file} Note is: {notes[row_idx]}")
    if tempo < 100:
        tempo = tempo * 2
    elif tempo > 160:
        tempo = tempo / 2
    tracks[file] = {
        'duration': round(duration, 2),
        'tempo': round(float(tempo[0]), 2),
        'note': notes[row_idx]
    }

with open('tracks.json', 'w') as f:
    json.dump(tracks, f, indent=2)

combos = list(combinations(tracks.keys(), 2))
print(tracks)

for track1, track2 in combos:
    # print(f"Comparing {track1} and {track2}...")
    bpm_result = match.bpm_match(track1, track2)
    key_result = match.key_match(track1, track2)
    # if bpm_result != "Not a match" and key_result:
    #     print(f"{track1} vs {track2}: BPM Match - {bpm_result}, Key Match - Yes")
    print(f"{track1} vs {track2}: BPM Match - {bpm_result}, Key Match - {'Yes' if key_result else 'No'}")
