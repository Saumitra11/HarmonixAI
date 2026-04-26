import json

with open('tracks.json', 'r') as f:
    tracks = json.load(f)

camelot = {
    'B':  '1B', 'F#': '2B', 'C#': '3B', 'G#': '4B',
    'D#': '5B', 'A#': '6B', 'F':  '7B', 'C':  '8B',
    'G':  '9B', 'D': '10B', 'A': '11B', 'E': '12B'
}


def bpm_match(track1, track2):
    bpm1 = tracks[track1]['tempo']
    bpm2 = tracks[track2]['tempo']
    difference = (abs(bpm1 - bpm2) / bpm1) * 100
    if difference < 8:
        return "Perfect"
    elif difference < 12:
        return "Strechable"
    else:
        return "Not a match"

def key_match(track1, track2):
    code1 = camelot[tracks[track1]['note']]
    code2 = camelot[tracks[track2]['note']]
    num1, num2 = int(code1[:-1]), int(code2[:-1])
    return abs(num1 - num2) <= 1