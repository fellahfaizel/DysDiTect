import whisper
import librosa

# load once (global)
model = whisper.load_model("base")


def transcribe_audio(audio_path: str):
    """
    Returns transcription and word timestamps
    """
    result = model.transcribe(audio_path, word_timestamps=True)
    return result

def detect_long_pauses(segments, threshold=0.8):
    pauses = 0

    for i in range(1, len(segments)):
        gap = segments[i]["start"] - segments[i-1]["end"]
        if gap > threshold:
            pauses += 1

    return pauses

def count_repetitions(text: str):
    words = text.lower().split()

    repetitions = 0
    for i in range(1, len(words)):
        if words[i] == words[i-1]:
            repetitions += 1

    return repetitions


def reading_speed(text, duration):
    words = len(text.split())
    wpm = words / (duration / 60)
    return wpm


def speech_observations(audio_path: str):

    result = transcribe_audio(audio_path)

    text = result["text"]
    segments = result["segments"]
    duration = segments[-1]["end"]

    pauses = detect_long_pauses(segments)
    repetitions = count_repetitions(text)
    wpm = reading_speed(text, duration)

    observations = []

    if pauses > 5:
        observations.append("frequent pauses while reading")

    if repetitions > 2:
        observations.append("repeated words during reading")

    if wpm < 80:
        observations.append("slow reading pace")

    if pauses > 5 and repetitions > 2:
        observations.append("possible phonological decoding difficulty")

    return observations, text, wpm
