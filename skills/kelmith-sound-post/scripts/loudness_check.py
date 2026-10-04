"""Check Kelmith's exported mix: integrated loudness, true peak, loudness range.

  python loudness_check.py export.mp4
Targets: -14 LUFS integrated (±1), true peak <= -1 dBTP (sample peaks never in the red; limiter at -3 dB on the mix).
"""
import re, subprocess, sys

if __name__ == "__main__":
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", sys.argv[1], "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", r)[-1]); LRA = float(re.findall(r"LRA:\s+(-?[0-9.]+) LU", r)[-1])
    P = float(re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r)[-1])
    print(f"Integrated {I:.1f} LUFS | true peak {P:.1f} dBFS | range {LRA:.1f} LU")
    print("Loudness:", "OK" if -15 <= I <= -13 else ("too quiet - raise the mix" if I < -15 else "too loud - lower the mix"))
    print("Peaks:", "OK" if P <= -1.0 else "too hot - lower the limiter ceiling to -3 dB")
