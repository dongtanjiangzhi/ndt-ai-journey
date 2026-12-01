# ndt-ai-journey

无损检测 × 人工智能：从零开始的学习与实践记录。

- 学生：陈志远（南昌航空大学 仪器科学与光电工程学院 无损检测方向 2026 级）
- 目标：用算法替检测人员先看一遍，把人眼判读推进到「机器初判 + 人终判」
- 方法：每个学期一个闭环——数据 → 方法 → 评价 → 报告

## 进度

| 专题 | 内容 | 状态 |
| --- | --- | --- |
| L0-1 | 工作台：Python + VS Code + Git | 进行中 |
| L0-2 | 表达底座：Markdown、截图、录屏 | 未开始 |
| L0-3 | 时间与证据：让进度看得见 | 未开始 |

## 环境

Python 3.11（项目内 `.venv`），依赖：numpy、opencv-python、matplotlib、scikit-learn。

```powershell
cd F:\ndt-ai
.\.venv\Scripts\python.exe -c "import cv2, numpy, matplotlib, sklearn; print('ok')"
```

## 目录

- `notes/` 学习笔记（每完成一个专题写 200 字：做了什么 / 看到什么 / 下一步）
- `tools/` 能直接运行的小脚本
- `docs/` 报告与图

## 记录规则

1. 每周至少一次提交；
2. 提交信息用「动词 + 对象」，例如 `add image resize script`；
3. 数据集和模型权重不上传。
