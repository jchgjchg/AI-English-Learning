from app.services.course_processor import (
    transcribe_course_audio
)

from app.services.sentence_processor import (
    clean_segments
)

from app.services.sentence_splitter import (
    split_sentences
)

from app.services.sentence_quality_filter import (
    filter_sentences
)


audio = (
    "uploads/courses/"
    "beb9f3c1-8400-444a-973d-23c32869570a.mp3"
)


# =========================
# Whisper 转录
# =========================

result = transcribe_course_audio(
    audio
)



print("TEXT:")
print(
    result["text"]
)



# =========================
# 清洗 Whisper segments
# =========================

print("\nCLEAN SEGMENTS:")


cleaned_segments = clean_segments(
    result["segments"]
)


for item in cleaned_segments:

    print(
        item["start"],
        "-",
        item["end"],
        item["text"]
    )



# =========================
# 分句
# =========================

print("\nSPLIT SENTENCES:")


sentences = split_sentences(
    cleaned_segments
)


for item in sentences:

    print(
        item
    )



# =========================
# 质量过滤
# =========================

print("\nFINAL SENTENCES:")


final_sentences = filter_sentences(
    sentences
)



for item in final_sentences:


    print(
        "\nTYPE:",
        item["type"]
    )


    if "sentence_number" in item:

        print(
            "Sentence",
            item["sentence_number"]
        )


    print(
        item["start"],
        "-",
        item["end"]
    )


    print(
        item["english"]
    )