# AI-English-Learning 系统架构设计

版本：V0.1

状态：Draft


# 1. 架构目标

系统目标：

构建一个：

- 可扩展
- 可维护
- AI友好
- 支持多教材

的英语学习平台。


核心设计：

Frontend + Backend + AI Service


# 2. 总体架构


                    iPad / Browser

                          |

                          |

                  React PWA Frontend

                          |

                          |

                    FastAPI Backend

                          |

        ----------------------------------

        |              |                 |

    Course        Learning          AI Service

    Service       Service


        |              |                 |

        ----------------------------------

                          |

                       Database


                          |

                    SQLite / PostgreSQL



# 3. 前端架构


技术：

- React
- TypeScript
- Vite
- Tailwind CSS
- PWA


职责：

负责：

- 页面展示
- 用户交互
- 播放控制
- 学习体验


不负责：

- AI调用
- 数据处理
- 业务规则


# 4. 后端架构


技术：

- FastAPI
- Python


目录设计：


backend/app/


api/

负责：

HTTP接口


core/

负责：

配置、安全、基础能力


models/

数据库模型


schemas/

API数据结构


services/

业务逻辑



# 5. 核心业务模块


## Course Service


负责教材管理。


结构：


Book

↓

Lesson

↓

Sentence



## Learning Service


负责：

- 学习记录
- 完成状态
- 学习统计



## AI Service


负责：

AI能力统一入口。


业务层调用：


ai_service.explain(sentence)


不直接调用具体模型。


# 6. AI Provider设计


结构：


AI Service

↓

Provider Interface

↓

OpenAI

Gemini

Qwen

DeepSeek



目标：

方便切换模型供应商。



# 7. 数据设计原则


核心对象：


Book

Lesson

Sentence

User

LearningRecord



其中：

Sentence 是最小学习单位。


# 8. 数据流


## 播放流程


用户点击句子

↓

React

↓

FastAPI

↓

获取音频地址

↓

播放



## AI解释流程


用户点击解释

↓

React

↓

POST API

↓

AI Service

↓

LLM Provider

↓

返回解释



# 9. 部署架构


开发：

MacBook Pro


生产：

Mac mini


部署：

Docker


访问：

iPad Safari


形式：

PWA



# 10. 长期扩展


支持：

- Whisper语音识别
- 发音评分
- 个性化学习
- 多教材
- 云同步


End