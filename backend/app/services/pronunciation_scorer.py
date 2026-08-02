"""
发音评分服务

评分方法：MFCC 特征提取 + DTW (Dynamic Time Warping) 波形相似度比较

流程：
  1. 从原课音频中提取句子片段
  2. 提取原句和学习者录音的 MFCC 特征
  3. 用 DTW 对齐两个特征序列，计算相似度
  4. 同时用 Whisper 识别文本，提供单词级反馈
"""

import re
import json
import tempfile
from pathlib import Path
from typing import Dict, Optional

import numpy as np
import librosa


def _extract_mfcc(audio_path: str, sr: int = 16000) -> np.ndarray:
    """
    提取音频的 MFCC 特征

    Args:
        audio_path: 音频文件路径
        sr: 采样率

    Returns:
        MFCC 特征矩阵 (n_mfcc, n_frames)
    """
    y, _ = librosa.load(audio_path, sr=sr)
    if len(y) == 0:
        return np.zeros((13, 1))

    # 提取 13 维 MFCC
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, n_fft=512, hop_length=256)

    # 加上一阶差分（delta）和二阶差分（delta-delta），得到 39 维特征
    delta = librosa.feature.delta(mfcc)
    delta2 = librosa.feature.delta(mfcc, order=2)
    features = np.vstack([mfcc, delta, delta2])

    # 归一化
    features = (features - features.mean(axis=1, keepdims=True)) / (
        features.std(axis=1, keepdims=True) + 1e-10
    )

    return features


def _dtw_distance(X: np.ndarray, Y: np.ndarray) -> float:
    """
    计算两个特征序列的 DTW 距离

    使用快速 DTW，通过动态规划计算最优对齐路径的累积距离
    """
    n, m = X.shape[1], Y.shape[1]

    # 距离矩阵 (n x m)
    D = np.zeros((n + 1, m + 1))
    D[0, 1:] = np.inf
    D[1:, 0] = np.inf

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # 欧氏距离
            cost = np.sqrt(np.sum((X[:, i - 1] - Y[:, j - 1]) ** 2))
            D[i, j] = cost + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])

    # 归一化距离：除以对齐路径长度
    path_length = n + m
    normalized_distance = D[n, m] / path_length

    return normalized_distance


def _audio_similarity_score(
    original_audio_path: str,
    learner_audio_path: str,
    start_time: float,
    end_time: float,
) -> float:
    """
    计算原句音频和学习者录音的波形相似度

    1. 从原课音频中裁剪出句子片段
    2. 提取两者的 MFCC 特征
    3. DTW 对齐计算相似度

    Returns:
        0-1 的相似度分数，越高表示越相似
    """
    try:
        # 1. 从原音频提取句子片段
        y_orig, sr = librosa.load(original_audio_path, sr=16000, offset=start_time, duration=end_time - start_time)

        # 2. 加载学习者录音
        y_learner, _ = librosa.load(learner_audio_path, sr=sr)

        # 3. 提取 MFCC 特征
        mfcc_orig = _extract_mfcc_from_wave(y_orig, sr)
        mfcc_learner = _extract_mfcc_from_wave(y_learner, sr)

        # 4. DTW 距离
        distance = _dtw_distance(mfcc_orig, mfcc_learner)

        # 5. 将距离映射到 0-1 分数
        # 经验值：距离 < 0.5 为很好，1.0 为一般，> 2.0 为差
        # 使用 sigmoid 风格的映射
        similarity = 1.0 / (1.0 + distance * 1.5)

        return float(max(0.0, min(1.0, similarity)))

    except Exception as e:
        print(f"Audio similarity calculation failed: {e}")
        return 0.5  # 出错时返回中等分数


def _extract_mfcc_from_wave(y: np.ndarray, sr: int) -> np.ndarray:
    """从波形数据提取 MFCC 特征"""
    if len(y) == 0:
        return np.zeros((39, 1))

    # 提取 13 维 MFCC
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, n_fft=512, hop_length=256)

    # 加上 delta 和 delta-delta
    delta = librosa.feature.delta(mfcc)
    delta2 = librosa.feature.delta(mfcc, order=2)
    features = np.vstack([mfcc, delta, delta2])

    # 归一化
    features = (features - features.mean(axis=1, keepdims=True)) / (
        features.std(axis=1, keepdims=True) + 1e-10
    )

    return features


def _normalize(text: str) -> str:
    """归一化文本"""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s']", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _word_accuracy(reference: str, hypothesis: str) -> float:
    """计算单词准确率（基于 LCS）"""
    ref_words = _normalize(reference).split()
    hyp_words = _normalize(hypothesis).split()
    if not ref_words:
        return 1.0

    n, m = len(ref_words), len(hyp_words)
    lcs = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if ref_words[i - 1] == hyp_words[j - 1]:
                lcs[i][j] = lcs[i - 1][j - 1] + 1
            else:
                lcs[i][j] = max(lcs[i - 1][j], lcs[i][j - 1])

    return lcs[n][m] / len(ref_words)


def _find_error_words(reference: str, hypothesis: str) -> Dict:
    """找出错误单词"""
    ref_words = _normalize(reference).split()
    hyp_words = _normalize(hypothesis).split()

    missing = []
    extra = []
    wrong = []

    n, m = len(ref_words), len(hyp_words)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if ref_words[i - 1] == hyp_words[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)

    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + (0 if ref_words[i - 1] == hyp_words[j - 1] else 1):
            if ref_words[i - 1] != hyp_words[j - 1]:
                wrong.append({"expected": ref_words[i - 1], "got": hyp_words[j - 1]})
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            missing.append(ref_words[i - 1])
            i -= 1
        elif j > 0 and dp[i][j] == dp[i][j - 1] + 1:
            extra.append(hyp_words[j - 1])
            j -= 1
        else:
            break

    return {
        "missing": list(reversed(missing)),
        "extra": list(reversed(extra)),
        "wrong": list(reversed(wrong)),
    }


def _generate_feedback(
    score: float,
    audio_similarity: float,
    accuracy: float,
    errors: Dict,
) -> str:
    """生成反馈"""
    parts = []

    if score >= 90:
        parts.append("🎉 发音非常棒！波形和原音高度匹配。")
    elif score >= 75:
        parts.append("👍 发音不错，波形和原音基本一致。")
    elif score >= 60:
        parts.append("💪 继续加油！波形和原音还有差距，建议多听几遍原音。")
    else:
        parts.append("📖 建议先多听几遍原句，注意语调和节奏。")

    if errors.get("missing"):
        parts.append(f"⚠️ 漏读单词：{'、'.join(errors['missing'])}")
    if errors.get("extra"):
        parts.append(f"➕ 多读单词：{'、'.join(errors['extra'])}")
    if errors.get("wrong"):
        details = "；".join(
            [f"原文「{e['expected']}」→ 你读「{e['got']}」" for e in errors["wrong"]]
        )
        parts.append(f"🔀 发音可能不准：{details}")

    if accuracy < 0.8:
        parts.append("💡 建议：先逐词跟读，确保每个单词发音准确。")

    return "\n".join(parts)


def score_pronunciation(
    reference: str,
    learner_audio_path: str,
    original_audio_path: str = None,
    start_time: float = 0,
    end_time: float = 0,
) -> Dict:
    """
    对学习者的发音进行评分

    评分基于 MFCC + DTW 波形相似度比较（80%），
    辅以文本准确率（20%）提供单词级反馈。

    Args:
        reference: 原句文本
        learner_audio_path: 学习者录音文件路径
        original_audio_path: 原课音频文件路径（用于裁剪句子片段）
        start_time: 句子在原音频中的开始时间
        end_time: 句子在原音频中的结束时间

    Returns:
        {
            "recognized_text": str,
            "score": float (0-100),
            "audio_similarity": float,
            "accuracy": float,
            "errors": dict,
            "feedback": str,
        }
    """
    from app.services.whisper_service import transcribe_audio

    # 1. Whisper 转写（用于单词级反馈）
    result = transcribe_audio(learner_audio_path)
    recognized_text = result["text"]
    accuracy = _word_accuracy(reference, recognized_text)
    errors = _find_error_words(reference, recognized_text)

    # 2. MFCC + DTW 波形相似度比较（核心评分）
    audio_similarity = 0.5
    if original_audio_path and end_time > start_time:
        audio_similarity = _audio_similarity_score(
            original_audio_path=original_audio_path,
            learner_audio_path=learner_audio_path,
            start_time=start_time,
            end_time=end_time,
        )
    else:
        # 没有原音频时，用文本准确率作为音频相似度
        audio_similarity = accuracy

    # 3. 综合评分
    # 音频相似度占 80%，文本准确率占 20%
    score = round(audio_similarity * 80 + accuracy * 20, 1)

    # 4. 生成反馈
    feedback = _generate_feedback(
        score=score,
        audio_similarity=audio_similarity,
        accuracy=accuracy,
        errors=errors,
    )

    return {
        "recognized_text": recognized_text,
        "score": score,
        "audio_similarity": round(audio_similarity, 4),
        "accuracy": round(accuracy, 4),
        "errors": errors,
        "feedback": feedback,
    }
