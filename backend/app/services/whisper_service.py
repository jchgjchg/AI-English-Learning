MODEL = "mlx-community/whisper-large-v3-turbo"


def transcribe_audio(audio_path: str):
    """
    转写音频，返回完整结果（含 segments 和置信度）
    """
    import mlx_whisper

    result = mlx_whisper.transcribe(
        audio_path,
        path_or_hf_repo=MODEL,
        language="en",
        temperature=0,
        condition_on_previous_text=False,
        word_timestamps=True,
    )

    text = result["text"].strip()

    segments = []
    for seg in result.get("segments", []):
        segments.append(
            {
                "start": seg.get("start", 0),
                "end": seg.get("end", 0),
                "text": seg.get("text", "").strip(),
                "confidence": seg.get("confidence", 0),
                "avg_logprob": seg.get("avg_logprob", 0),
            }
        )

    return {
        "text": text,
        "segments": segments,
        "duration": result.get("duration", 0),
    }
