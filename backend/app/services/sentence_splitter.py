import re
from typing import List, Dict


IGNORE_PHRASES = [

    "first listen and then answer the question",

    "thank you",

    "literally all of her friends",

]


QUESTION_PREFIX = [

    "why",

    "what",

    "where",

    "when",

    "who",

    "how",

]


def should_ignore(text: str):

    lower = text.lower().strip()


    for phrase in IGNORE_PHRASES:

        if phrase in lower:

            return True


    return False



def is_question(text:str):


    lower = (
        text
        .lower()
        .strip()
    )


    if lower.endswith("?"):

        return True


    for prefix in QUESTION_PREFIX:

        if lower.startswith(prefix):

            return True


    return False



def is_title(text:str):


    lower = text.lower()


    if lower.startswith("lesson"):

        return True


    return False



def split_text(text:str):


    return [

        x.strip()

        for x in re.split(
            r'(?<=[.!?])\s+',
            text
        )

        if x.strip()

    ]





def split_sentences(
    segments:List[Dict]
):


    sentences=[]


    number=1



    for seg in segments:


        text = (
            seg["text"]
            .strip()
        )


        if should_ignore(text):

            continue



        parts = split_text(
            text
        )


        total_time = (
            seg["end"]
            -
            seg["start"]
        )


        count=len(parts)



        for index,part in enumerate(parts):


            if should_ignore(part):

                continue



            start = (

                seg["start"]

                +

                total_time
                *
                index
                /
                count

            )


            end=(

                seg["start"]

                +

                total_time
                *
                (index+1)
                /
                count

            )



            item={


                "start":
                round(start,2),


                "end":
                round(end,2),


                "english":
                part,


                "type":
                "sentence"

            }



            if is_title(part):

                item["type"]="title"



            elif is_question(part):

                item["type"]="question"



            else:

                item["sentence_number"]=number

                number+=1



            sentences.append(item)



    return sentences