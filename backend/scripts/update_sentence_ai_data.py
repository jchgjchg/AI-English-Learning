from app.database import SessionLocal
from app.models.sentence import Sentence


db = SessionLocal()


data = {

    1: {
        "word_analysis": """
Excuse:
原谅、打扰。

Excuse me 是固定礼貌表达，
用于引起别人注意。
""",

        "grammar_analysis": """
这是省略结构。

完整形式：
Please excuse me.

英语中习惯直接使用：
Excuse me.
""",

        "ai_explanation": """
这是英语交流中最常用的礼貌开场。

常用于：
1. 引起别人注意
2. 请求帮助
3. 礼貌打断别人
""",

        "example_sentences": """
Excuse me, where is the station?

打扰一下，请问车站在哪里？
"""
    },


    2: {

        "word_analysis": """
Yes:
表示肯定。

这里表示：
有什么事情吗？
""",

        "grammar_analysis": """
单词句。

英语口语中，一个词也可以表达完整意思。
""",

        "ai_explanation": """
这里的 Yes 不是简单回答问题。

它表示礼貌回应别人。
""",

        "example_sentences": """
Yes, please.

好的，请。
"""
    },


    3: {

        "word_analysis": """
this:
这个

your:
你的

handbag:
手提包
""",

        "grammar_analysis": """
一般疑问句：

Is + 主语 + 表语?
""",

        "ai_explanation": """
这是询问物品归属的基础句型。

结构非常常见。
""",

        "example_sentences": """
Is this your book?

这是你的书吗？
"""
    }

}



for sentence_id, values in data.items():

    sentence = (
        db.query(Sentence)
        .filter(
            Sentence.id == sentence_id
        )
        .first()
    )


    if sentence:

        for key, value in values.items():

            setattr(
                sentence,
                key,
                value
            )


        print(
            f"Updated sentence {sentence_id}"
        )


db.commit()

db.close()


print(
    "Sentence AI data complete"
)