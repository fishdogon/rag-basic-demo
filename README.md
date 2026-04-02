# RAG-BASIC-DEMO

第四周练习项目，核心目标是实现一个最小 RAG 系统：从本地文档中检索相关内容，并基于检索结果回答问题。

## 当前功能

- 加载本地 txt 文档
- 对文档进行 chunk 切分
- 使用 sentence-transformers 生成向量
- 使用 Chroma 建立本地向量库
- 根据用户问题检索相关文本块
- 基于检索结果生成回答

## 目录结构

- app/config.py：环境变量配置
- app/loader.py：文档加载
- app/chunker.py：文本切分
- app/embedder.py：向量生成
- app/retriever.py：向量检索
- app/generator.py：答案生成
- app/pipeline.py：RAG 流程整合
- app/main.py：程序入口
- docs/：测试文档
- storage/：本地向量库
- notes/：学习笔记

## 安装依赖

```bash
pip install -r requirements.txt

## 运行方式

python -m app.main


---

## 2）补 `notes/week4.md`

```md
# Week4 学习笔记

## 本周目标
- 实现最小 RAG 系统
- 理解文档切分、embedding、检索、生成的完整链路
- 实现基于本地资料的知识问答

## 我学到了什么
- RAG 不是把整篇文档直接丢给模型，而是先检索相关片段再作答
- chunk 的切分方式会明显影响检索质量
- embedding 的作用是把文本转成可比较相似度的向量
- Chroma 负责向量存储和检索
- 检索命中不够准时，答案也会受到影响

## 本周完成内容
- 文档加载器
- chunk 切分器
- embedding 生成
- Chroma 本地建库
- 相似检索
- 基于检索结果回答
- 最小 RAG demo 跑通

## 我遇到的问题
- 初始 chunk 切分过碎，导致检索不到关键答案
- 检索排序不总是最理想
- 即使最终回答正确，检索顺序也可能还需要优化

## 下一步
- 把 RAG 升级到更真实的资料场景
- 支持 PDF 学习资料
- 做综合项目：面向学习资料的智能问答与讲解助手