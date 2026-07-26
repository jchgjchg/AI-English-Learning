from app.database import SessionLocal
from app.models.lesson import Lesson


db = SessionLocal()


lesson = (
    db.query(Lesson)
    .filter(
        Lesson.id == 1
    )
    .first()
)


lesson.translation = """
打扰一下！
是的？
这是你的手提包吗？
"""


lesson.grammar_note = """
Excuse me 是英语中的礼貌表达。

常见用途：

1. 引起别人注意
Excuse me, sir.

2. 请求帮助
Excuse me, where is the station?

3. 礼貌打断别人
"""


lesson.ai_explanation = """
本课是新概念英语第一册第一课。

核心目标：

学习如何礼貌开启英语交流。

重点句型：

Excuse me + 问句
"""


db.commit()

db.close()


print("Lesson 1 updated")