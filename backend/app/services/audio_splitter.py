from pathlib import Path
import subprocess



OUTPUT_DIR = Path(
    "uploads/sentence_audio"
)


OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)



def cut_sentence_audio(
    source_audio: str,
    lesson_id: int,
    sentence_id: int,
    start: float,
    end: float,
):


    lesson_dir = (
        OUTPUT_DIR
        /
        f"lesson_{lesson_id}"
    )


    lesson_dir.mkdir(
        parents=True,
        exist_ok=True
    )


    filename = (
        f"{sentence_id:04d}.mp3"
    )


    output = (
        lesson_dir
        /
        filename
    )


    duration = (
        end - start
    )


    command = [

        "ffmpeg",

        "-y",

        "-i",
        source_audio,

        "-ss",
        str(start),

        "-t",
        str(duration),

        "-codec:a",
        "libmp3lame",

        str(output)

    ]


    subprocess.run(
        command,
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


    return str(output)