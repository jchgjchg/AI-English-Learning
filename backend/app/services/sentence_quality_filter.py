import re


BAD_WORDS = [

    "anne",

    "thank you",

    "literally",

    "김",

]



def normalize(text:str):

    return (
        text
        .lower()
        .strip()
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
    )



def contains_bad_word(
    text:str
):

    lower=text.lower()


    for word in BAD_WORDS:

        if word in lower:

            return True


    return False




def is_repeated_sentence(
    sentences,
    index
):

    """
    判断当前句子是否连续重复
    """

    if index < 2:

        return False



    current = normalize(
        sentences[index]["english"]
    )


    prev1 = normalize(
        sentences[index-1]["english"]
    )


    prev2 = normalize(
        sentences[index-2]["english"]
    )


    if (
        current == prev1
        and
        current == prev2
    ):

        return True


    return False





def filter_sentences(
    sentences:list
):


    result=[]

    number=1



    for index,item in enumerate(sentences):


        text = item["english"]



        # 删除幻听词

        if contains_bad_word(text):

            continue



        # 删除连续重复

        if is_repeated_sentence(
            sentences,
            index
        ):

            continue



        if item["type"]=="sentence":

            item["sentence_number"]=number

            number+=1



        result.append(item)



    return result