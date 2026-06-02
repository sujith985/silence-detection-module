def detect_silence(duration):
    if duration >= 5:
        return {
            "silence_detected": True,
            "duration_sec": duration
        }
    else:
        return {
            "silence_detected": False,
            "duration_sec": duration
        }

result = detect_silence(5)
print(result)