#!/usr/bin/env python3
"""beat_seq - Drum pattern sequencer with euclidean rhythms."""
import sys, math

def euclidean(pulses, steps):
    if pulses >= steps:
        return [1] * steps
    if pulses == 0:
        return [0] * steps
    # Bresenham-style euclidean rhythm
    pattern = []
    bucket = 0
    for i in range(steps):
        bucket += pulses
        if bucket >= steps:
            bucket -= steps
            pattern.append(1)
        else:
            pattern.append(0)
    return pattern

class DrumPattern:
    def __init__(self, steps=16, bpm=120):
        self.steps = steps
        self.bpm = bpm
        self.tracks = {}

    def add_track(self, name, pattern=None):
        if pattern is None:
            pattern = [0] * self.steps
        self.tracks[name] = pattern[:self.steps]
        return self

    def add_euclidean(self, name, pulses):
        self.tracks[name] = euclidean(pulses, self.steps)
        return self

    def set_hit(self, name, step, value=1):
        if name in self.tracks:
            self.tracks[name][step % self.steps] = value
        return self

    def rotate(self, name, amount):
        if name in self.tracks:
            p = self.tracks[name]
            amount = amount % len(p)
            self.tracks[name] = p[-amount:] + p[:-amount]
        return self

    def to_string(self):
        lines = []
        max_name = max(len(n) for n in self.tracks) if self.tracks else 0
        for name, pattern in self.tracks.items():
            hits = "".join("x" if h else "." for h in pattern)
            lines.append(f"{name:>{max_name}} |{hits}|")
        return "\n".join(lines)

    def density(self, name):
        if name not in self.tracks:
            return 0
        p = self.tracks[name]
        return sum(p) / len(p)

def test():
    e = euclidean(4, 16)
    assert sum(e) == 4 and len(e) == 16
    assert sum(euclidean(3, 8)) == 3
    assert len(euclidean(3, 8)) == 8
    assert sum(euclidean(5, 8)) == 5
    assert euclidean(0, 4) == [0, 0, 0, 0]
    assert euclidean(4, 4) == [1, 1, 1, 1]
    dp = DrumPattern(steps=8, bpm=120)
    dp.add_track("kick", [1,0,0,0,1,0,0,0])
    dp.add_euclidean("hihat", 5)
    dp.add_track("snare", [0]*8)
    dp.set_hit("snare", 2)
    dp.set_hit("snare", 6)
    assert dp.tracks["kick"] == [1,0,0,0,1,0,0,0]
    assert sum(dp.tracks["hihat"]) == 5
    assert dp.tracks["snare"][2] == 1
    assert dp.tracks["snare"][6] == 1
    s = dp.to_string()
    assert "kick" in s
    assert "x" in s
    dp.rotate("kick", 1)
    assert dp.tracks["kick"][0] == 0
    assert dp.tracks["kick"][-1] == 0 or dp.tracks["kick"][0] == 0
    assert abs(dp.density("kick") - 0.25) < 0.01
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("beat_seq: Drum sequencer. Use --test")
