# AI-English-Learning 架构决策记录（ADR）

版本：V0.1

状态：Accepted


# ADR-001

## 决定

采用前后端分离架构。

技术：

Frontend:
- React
- TypeScript

Backend:
- FastAPI
- Python


## 背景

项目需要同时支持：

- iPad学习体验
- AI能力扩展
- 学习数据记录
- 长期维护


## 选择原因

React：

- 适合PWA
- 用户体验好
- 生态成熟


FastAPI：

- Python AI生态优势
- API开发效率高
- 方便接入模型服务



# ADR-002

## 决定

不直接Fork现有新概念英语项目。


## 原因

已有项目通常：

- 缺少用户系统
- 缺少学习记录
- 缺少AI架构


采用：

借鉴教材结构和交互方式。

重新设计：

- 后端
- 数据模型
- AI系统



# ADR-003

## 决定

Sentence作为最小学习单位。


## 原因

真实学习流程：

听一句

↓

理解一句

↓

跟读一句

↓

练习一句


因此：

Book

↓

Lesson

↓

Sentence


所有核心功能围绕Sentence。



# ADR-004

## 决定

AI能力必须通过统一接口调用。


错误方式：

业务代码直接调用某个模型。


正确方式：


Business

↓

AI Service

↓

Provider

↓

LLM


支持：

- OpenAI
- Gemini
- Qwen
- DeepSeek



# ADR-005

## 决定

采用PWA，而不是第一阶段开发原生App。


原因：

一次开发：

Web

↓

iPad

↓

Mac


未来如果需要：

可以通过Tauri或其他方案封装。



# ADR-006

## 决定

教材数据和程序代码分离。


教材：

data/courses/


程序：

frontend/

backend/


新增教材：

只增加数据。


# ADR-007

## 决定

第一阶段优先完成学习流程，不优先开发AI。


原因：

稳定学习体验优先。


开发顺序：

播放器

↓

学习记录

↓

AI增强

↓

语音训练



End