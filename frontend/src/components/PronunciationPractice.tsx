import { useState, useRef, useCallback } from "react"

interface Props {
  target: string
  sentenceId: number
  lessonAudioUrl: string | null
  startTime: number | null
  endTime: number | null
}

interface ScoreResult {
  score: number
  recognized_text: string
  audio_similarity: number
  accuracy: number
  feedback: string
  errors: { missing: string[]; extra: string[]; wrong: { expected: string; got: string }[] }
  learner_audio_url: string
  lesson_audio_url: string
  sentence_start_time: number
  sentence_end_time: number
}

export default function PronunciationPractice({
  target,
  sentenceId,
  lessonAudioUrl,
  startTime,
  endTime,
}: Props) {
  const [recording, setRecording] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [result, setResult] = useState<ScoreResult | null>(null)
  const [records, setRecords] = useState<
    { id: number; score: number; recognized_text: string; feedback: string; created_at: string }[]
  >([])
  const [showHistory, setShowHistory] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [browserSupported, setBrowserSupported] = useState<boolean | null>(null)
  const [playingType, setPlayingType] = useState<"learner" | "original" | null>(null)

  const learnerAudioRef = useRef<HTMLAudioElement | null>(null)
  const originalAudioRef = useRef<HTMLAudioElement | null>(null)
  const mediaRecorderRef = useRef<MediaRecorder | null>(null)
  const chunksRef = useRef<Blob[]>([])

  useState(() => {
    const hasMediaDevices = !!(
      navigator.mediaDevices && navigator.mediaDevices.getUserMedia
    )
    const hasMediaRecorder = !!window.MediaRecorder
    setBrowserSupported(hasMediaDevices && hasMediaRecorder)
  })

  // =========================
  // 录音
  // =========================

  const startRecording = useCallback(async () => {
    setError(null)
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      setError("当前浏览器不支持麦克风访问。请用 Safari 或 Chrome 打开此页面访问。")
      return
    }
    if (!window.MediaRecorder) {
      setError("当前浏览器不支持录音功能。请用 Safari 或 Chrome 打开此页面访问。")
      return
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mimeType = MediaRecorder.isTypeSupported("audio/webm;codecs=opus")
        ? "audio/webm;codecs=opus"
        : MediaRecorder.isTypeSupported("audio/webm")
        ? "audio/webm"
        : ""
      const mediaRecorder = new MediaRecorder(stream, mimeType ? { mimeType } : undefined)
      chunksRef.current = []
      mediaRecorderRef.current = mediaRecorder
      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunksRef.current.push(e.data)
      }
      mediaRecorder.onstop = async () => {
        stream.getTracks().forEach((t) => t.stop())
        const blob = new Blob(chunksRef.current, { type: mimeType || "audio/webm" })
        await uploadAndScore(blob)
      }
      mediaRecorder.start()
      setRecording(true)
      setResult(null)
    } catch (err: any) {
      console.error("录音失败:", err)
      if (err.name === "NotAllowedError" || err.name === "PermissionDeniedError") {
        setError("麦克风权限被拒绝。请在浏览器地址栏左侧点击🔒或⚠️图标，开启麦克风权限后重试。")
      } else if (err.name === "NotFoundError") {
        setError("未检测到麦克风设备，请连接麦克风后重试。")
      } else if (err.name === "NotReadableError") {
        setError("麦克风被其他应用占用，请关闭其他使用麦克风的程序后重试。")
      } else {
        setError(`麦克风访问失败 (${err.name})，请确保已授予麦克风权限。`)
      }
    }
  }, [])

  const stopRecording = useCallback(() => {
    if (mediaRecorderRef.current && mediaRecorderRef.current.state !== "inactive") {
      mediaRecorderRef.current.stop()
      setRecording(false)
      setUploading(true)
    }
  }, [])

  // =========================
  // 上传并评分
  // =========================

  const uploadAndScore = async (audioBlob: Blob) => {
    setError(null)
    try {
      const formData = new FormData()
      formData.append("sentence_id", String(sentenceId))
      formData.append("audio", audioBlob, "recording.webm")
      const response = await fetch("/api/pronunciation/score", {
        method: "POST",
        body: formData,
      })
      if (!response.ok) {
        const err = await response.json()
        throw new Error(err.detail || "评分失败")
      }
      const data = await response.json()
      setResult({
        score: data.score,
        recognized_text: data.recognized_text,
        audio_similarity: data.audio_similarity,
        accuracy: data.accuracy,
        feedback: data.feedback,
        errors: data.errors,
        learner_audio_url: data.learner_audio_url,
        lesson_audio_url: data.lesson_audio_url,
        sentence_start_time: data.sentence_start_time,
        sentence_end_time: data.sentence_end_time,
      })
    } catch (err: any) {
      console.error("评分失败:", err)
      setError(`评分失败: ${err.message}。请确保后端服务已启动。`)
    } finally {
      setUploading(false)
    }
  }

  // =========================
  // 播放对比
  // =========================

  const playLearnerAudio = () => {
    if (!result?.learner_audio_url) return
    if (playingType === "learner") {
      learnerAudioRef.current?.pause()
      setPlayingType(null)
      return
    }
    // 停止其他播放
    originalAudioRef.current?.pause()
    const audio = learnerAudioRef.current
    if (audio) {
      audio.currentTime = 0
      audio.play()
      setPlayingType("learner")
    }
  }

  const playOriginalSentence = () => {
    if (!result?.lesson_audio_url) return
    if (playingType === "original") {
      originalAudioRef.current?.pause()
      setPlayingType(null)
      return
    }
    // 停止其他播放
    learnerAudioRef.current?.pause()
    const audio = originalAudioRef.current
    if (audio) {
      audio.currentTime = result.sentence_start_time || 0
      audio.play()
      setPlayingType("original")
    }
  }

  const handleLearnerEnded = () => {
    setPlayingType(null)
    // 自动播放原音对比
    if (result?.lesson_audio_url) {
      const audio = originalAudioRef.current
      if (audio) {
        audio.currentTime = result.sentence_start_time || 0
        audio.play()
        setPlayingType("original")
      }
    }
  }

  // =========================
  // 历史记录
  // =========================

  const loadHistory = async () => {
    if (showHistory) {
      setShowHistory(false)
      return
    }
    try {
      const response = await fetch(`/api/pronunciation/records/${sentenceId}`)
      if (!response.ok) throw new Error("获取历史记录失败")
      const data = await response.json()
      setRecords(data)
      setShowHistory(true)
    } catch (err) {
      console.error(err)
    }
  }

  // =========================
  // 评分等级
  // =========================

  const getScoreColor = (score: number) => {
    if (score >= 85) return "text-green-600"
    if (score >= 70) return "text-blue-600"
    if (score >= 55) return "text-yellow-600"
    return "text-red-600"
  }

  const getScoreBg = (score: number) => {
    if (score >= 85) return "bg-green-50 border-green-200"
    if (score >= 70) return "bg-blue-50 border-blue-200"
    if (score >= 55) return "bg-yellow-50 border-yellow-200"
    return "bg-red-50 border-red-200"
  }

  const getScoreLabel = (score: number) => {
    if (score >= 90) return "🏆 波形高度匹配"
    if (score >= 85) return "🌟 波形很接近"
    if (score >= 70) return "👍 波形基本一致"
    if (score >= 55) return "💪 波形有差距"
    return "📖 继续练习"
  }

  const getBarColor = (score: number) => {
    if (score >= 85) return "bg-green-500"
    if (score >= 70) return "bg-blue-500"
    if (score >= 55) return "bg-yellow-500"
    return "bg-red-500"
  }

  // =========================
  // 渲染
  // =========================

  return (
    <div className="mt-5 border-t pt-4">
      <h4 className="font-bold mb-3">🎤 跟读练习</h4>

      <p className="text-sm text-gray-500 mb-3">
        点击录音按钮，朗读以下句子：
      </p>

      <p className="text-lg font-medium text-gray-800 mb-4 italic">
        "{target}"
      </p>

      {browserSupported === false && (
        <div className="mb-4 rounded-xl border border-yellow-200 bg-yellow-50 p-4 text-sm">
          <p className="font-medium text-yellow-800">⚠️ 当前浏览器不支持录音功能</p>
          <p className="mt-1 text-yellow-700">请在独立浏览器中打开此页面：</p>
          <p className="mt-2 font-mono text-base text-yellow-900">{window.location.href}</p>
        </div>
      )}

      <div className="flex items-center gap-3">
        {!recording ? (
          <button
            onClick={startRecording}
            disabled={uploading || browserSupported === false}
            className="flex items-center gap-2 rounded-lg bg-red-500 px-5 py-2.5 text-white font-medium hover:bg-red-600 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            <span className="text-lg">🎙️</span>
            {uploading ? "评分中..." : "开始录音"}
          </button>
        ) : (
          <button
            onClick={stopRecording}
            className="flex items-center gap-2 rounded-lg bg-gray-800 px-5 py-2.5 text-white font-medium hover:bg-gray-700 animate-pulse transition-colors"
          >
            <span className="text-lg">⏹️</span>
            停止录音
          </button>
        )}

        <button
          onClick={loadHistory}
          className="rounded-lg border border-gray-300 bg-white px-4 py-2.5 text-sm text-gray-600 hover:bg-gray-50 transition-colors"
        >
          {showHistory ? "收起历史" : "历史记录"}
        </button>
      </div>

      {recording && (
        <div className="mt-3 flex items-center gap-2 text-red-500">
          <span className="h-3 w-3 rounded-full bg-red-500 animate-pulse inline-block" />
          <span className="text-sm font-medium">录音中... 读完请点击停止</span>
        </div>
      )}

      {error && (
        <div className="mt-4 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
          <div className="flex items-start gap-2">
            <span className="mt-0.5">❌</span>
            <div className="whitespace-pre-line">{error}</div>
          </div>
        </div>
      )}

      {result && (
        <div className={`mt-4 rounded-xl border p-5 ${getScoreBg(result.score)}`}>
          {/* 总分 */}
          <div className="flex items-center justify-between">
            <div>
              <span className="text-lg font-bold">评分结果</span>
              <span className="ml-2 text-sm text-gray-500">{getScoreLabel(result.score)}</span>
            </div>
            <span className={`text-3xl font-bold ${getScoreColor(result.score)}`}>
              {result.score}分
            </span>
          </div>

          <div className="mt-3 h-2 w-full rounded-full bg-gray-200">
            <div
              className={`h-2 rounded-full transition-all duration-500 ${getBarColor(result.score)}`}
              style={{ width: `${result.score}%` }}
            />
          </div>

          {/* 评分维度 */}
          <div className="mt-4 grid grid-cols-2 gap-3 text-center text-sm">
            <div className="rounded-lg bg-white/60 p-3">
              <div className="text-lg font-bold text-gray-700">
                {Math.round(result.audio_similarity * 100)}%
              </div>
              <div className="text-gray-500">🎵 波形相似度</div>
              <div className="text-gray-400 mt-0.5">MFCC + DTW 对比</div>
            </div>
            <div className="rounded-lg bg-white/60 p-3">
              <div className="text-lg font-bold text-gray-700">
                {Math.round(result.accuracy * 100)}%
              </div>
              <div className="text-gray-500">📝 单词准确率</div>
              <div className="text-gray-400 mt-0.5">Whisper 识别</div>
            </div>
          </div>

          {/* 对比播放按钮 */}
          {(result.learner_audio_url || result.lesson_audio_url) && (
            <div className="mt-4 rounded-xl bg-white/60 p-4">
              <h5 className="font-bold text-sm mb-3">🔊 对比播放</h5>

              <div className="flex flex-col gap-2">
                {result.learner_audio_url && (
                  <button
                    onClick={playLearnerAudio}
                    className={`flex items-center gap-2 rounded-lg px-4 py-2.5 text-sm font-medium transition-colors ${
                      playingType === "learner"
                        ? "bg-red-100 text-red-700 border border-red-300"
                        : "bg-gray-100 text-gray-700 border border-gray-200 hover:bg-gray-200"
                    }`}
                  >
                    <span>{playingType === "learner" ? "⏹️" : "▶️"}</span>
                    {playingType === "learner" ? "停止" : "播放你的录音"}
                  </button>
                )}

                {result.lesson_audio_url && (
                  <button
                    onClick={playOriginalSentence}
                    className={`flex items-center gap-2 rounded-lg px-4 py-2.5 text-sm font-medium transition-colors ${
                      playingType === "original"
                        ? "bg-blue-100 text-blue-700 border border-blue-300"
                        : "bg-gray-100 text-gray-700 border border-gray-200 hover:bg-gray-200"
                    }`}
                  >
                    <span>{playingType === "original" ? "⏹️" : "▶️"}</span>
                    {playingType === "original" ? "停止" : "播放原音"}
                  </button>
                )}
              </div>

              <p className="mt-2 text-xs text-gray-400">
                💡 先听你的录音，再听原音，对比两者的差异
              </p>

              {/* 隐藏的音频元素 */}
              <audio
                ref={learnerAudioRef}
                src={result.learner_audio_url}
                onEnded={handleLearnerEnded}
                onPause={() => setPlayingType((prev) => prev === "learner" ? null : prev)}
              />
              <audio
                ref={originalAudioRef}
                src={result.lesson_audio_url}
                onEnded={() => setPlayingType(null)}
                onPause={() => setPlayingType((prev) => prev === "original" ? null : prev)}
              />
            </div>
          )}

          {/* 识别结果对比 */}
          <div className="mt-4 space-y-2 text-sm">
            <div className="flex gap-2">
              <span className="text-gray-500 w-12 shrink-0">原文：</span>
              <span className="text-gray-800">{target}</span>
            </div>
            <div className="flex gap-2">
              <span className="text-gray-500 w-12 shrink-0">你读：</span>
              <span className="text-gray-800">{result.recognized_text}</span>
            </div>
          </div>

          {/* 反馈 */}
          <div className="mt-4 whitespace-pre-line rounded-lg bg-white/60 p-3 text-sm text-gray-700">
            {result.feedback}
          </div>

          {(result.errors.missing.length > 0 ||
            result.errors.extra.length > 0 ||
            result.errors.wrong.length > 0) && (
            <div className="mt-3 text-sm">
              {result.errors.missing.length > 0 && (
                <p className="text-red-600">⚠️ 漏读：{result.errors.missing.join("、")}</p>
              )}
              {result.errors.extra.length > 0 && (
                <p className="text-yellow-600">➕ 多读：{result.errors.extra.join("、")}</p>
              )}
              {result.errors.wrong.map((w, i) => (
                <p key={i} className="text-orange-600">🔀 原文「{w.expected}」→ 你读「{w.got}」</p>
              ))}
            </div>
          )}
        </div>
      )}

      {showHistory && (
        <div className="mt-4 rounded-xl border border-gray-200 bg-white p-4">
          <h5 className="font-bold text-sm mb-3">📊 练习历史</h5>
          {records.length === 0 ? (
            <p className="text-sm text-gray-500">暂无历史记录</p>
          ) : (
            <div className="space-y-2 max-h-60 overflow-y-auto">
              {records.map((r) => (
                <div key={r.id} className="flex items-center justify-between rounded-lg bg-gray-50 p-3 text-sm">
                  <div className="flex items-center gap-3">
                    <span className={`font-bold ${getScoreColor(r.score)}`}>{r.score}分</span>
                    <span className="text-gray-600 truncate max-w-[200px]">{r.recognized_text}</span>
                  </div>
                  <span className="text-gray-400 text-xs shrink-0">
                    {new Date(r.created_at).toLocaleString("zh-CN", {
                      month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit",
                    })}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  )
}
