def transcribe_course_audio(
    audio_path: str
):

    import mlx_whisper

    result = mlx_whisper.transcribe(

        audio_path,

        path_or_hf_repo=
        "mlx-community/whisper-large-v3-turbo"

    )


    return result
