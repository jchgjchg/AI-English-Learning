from typing import List, Dict



# Whisper 常见幻觉词
NOISE_WORDS = {
    "no",
    "oh",
    "ah",
    "uh",
    "um",
    "hmm"
}



def clean_segments(
    segments: List[Dict]
):

    result = []


    for seg in segments:


        text = (
            seg["text"]
            .strip()
        )


        if not text:
            continue



        lower = text.lower()



        words = (
            lower
            .replace(
                ".",
                ""
            )
            .replace(
                "!",
                ""
            )
            .replace(
                "?",
                ""
            )
            .split()
        )



        if not words:
            continue



        # =====================
        # 过滤标题
        # =====================

        if lower.startswith(
            "lesson"
        ):

            continue



        # =====================
        # 过滤单词重复幻觉
        # =====================

        if len(words) <= 3:


            unique_words = set(words)


            if len(unique_words) == 1:

                if words[0] in NOISE_WORDS:

                    continue



        # =====================
        # 长文本重复过滤
        # =====================

        if len(words) > 10:


            unique_ratio = (
                len(set(words))
                /
                len(words)
            )


            if unique_ratio < 0.3:

                continue



        result.append(

            {
                "start":
                    seg["start"],

                "end":
                    seg["end"],

                "text":
                    text

            }

        )


    return result