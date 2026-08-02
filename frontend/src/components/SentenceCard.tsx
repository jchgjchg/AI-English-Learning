import { useEffect, useRef, useState } from "react"
import PronunciationPractice from "./PronunciationPractice"

interface Props {
  id: number
  sequenceNumber: number
  totalCount: number
  number: number | null
  english: string
  chinese: string
  lessonAudioUrl: string | null
  startTime: number | null
  endTime: number | null
  wordAnalysis: string
  grammarAnalysis: string
  aiExplanation: string
  examples: string
  expanded: boolean
  onToggle: () => void
}

export default function SentenceCard({
  id,
  sequenceNumber,
  totalCount,
  english,
  chinese,
  lessonAudioUrl,
  startTime,
  endTime,
  wordAnalysis,
  grammarAnalysis,
  aiExplanation,
  examples,
  expanded,
  onToggle,
}: Props) {
  const audioRef = useRef<HTMLAudioElement | null>(null)
  const [isPlaying, setIsPlaying] = useState(false)

  const segmentStart = startTime ?? 0
  const segmentEnd = endTime ?? null

  useEffect(() => {
    const audioElement = audioRef.current
    if (!audioElement) return

    const player = audioElement

    function handleTimeUpdate() {
      if (segmentEnd !== null && player.currentTime >= segmentEnd) {
        player.pause()
        player.currentTime = segmentStart
        setIsPlaying(false)
      }
    }

    function handleEnded() {
      setIsPlaying(false)
    }

    player.addEventListener("timeupdate", handleTimeUpdate)
    player.addEventListener("ended", handleEnded)

    return () => {
      player.removeEventListener("timeupdate", handleTimeUpdate)
      player.removeEventListener("ended", handleEnded)
    }
  }, [segmentEnd, segmentStart])

  async function playSentence() {
    const audioElement = audioRef.current
    if (!audioElement) return

    if (isPlaying) {
      audioElement.pause()
      setIsPlaying(false)
      return
    }

    audioElement.currentTime = segmentStart
    await audioElement.play()
    setIsPlaying(true)
  }

  return (
    <div className="mb-5 rounded-2xl border bg-white p-5 shadow-sm">
      <div className="flex items-center justify-between">
        <div className="text-sm text-gray-400">
          第 {sequenceNumber} 句 / 共 {totalCount} 句
        </div>
        {startTime != null && endTime != null && (
          <div className="text-xs text-gray-400">
            {startTime.toFixed(1)}s - {endTime.toFixed(1)}s
          </div>
        )}
      </div>

      <div className="mt-2 text-2xl font-semibold">{english}</div>

      <div className="mt-3 text-lg text-gray-600">{chinese}</div>

      <div className="mt-4 flex items-center gap-3">
        <button
          type="button"
          onClick={playSentence}
          disabled={!lessonAudioUrl}
          className="
            rounded-lg bg-slate-900 px-4 py-2 text-white
            hover:bg-slate-700
            disabled:opacity-50 disabled:cursor-not-allowed
          "
        >
          {isPlaying ? "暂停" : "🔊 播放这一句"}
        </button>

        {lessonAudioUrl && (
          <audio
            ref={audioRef}
            preload="auto"
            src={lessonAudioUrl}
          />
        )}
      </div>

      <button
        onClick={onToggle}
        className="mt-4 rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
      >
        {expanded ? "收起学习内容" : "展开学习"}
      </button>

      {expanded && (
        <>
          <PronunciationPractice
            target={english}
            sentenceId={id}
            lessonAudioUrl={lessonAudioUrl}
            startTime={startTime}
            endTime={endTime}
          />

          <div className="mt-6 rounded-xl bg-slate-50 p-4">
            <h4 className="font-bold mb-2">📖 单词</h4>
            <div className="whitespace-pre-line text-gray-700">
              {wordAnalysis}
            </div>
          </div>

          <div className="mt-4 rounded-xl bg-slate-50 p-4">
            <h4 className="font-bold mb-2">📐 语法</h4>
            <div className="whitespace-pre-line text-gray-700">
              {grammarAnalysis}
            </div>
          </div>

          <div className="mt-4 rounded-xl bg-blue-50 p-4">
            <h4 className="font-bold mb-2">🤖 AI老师</h4>
            <div className="whitespace-pre-line text-gray-700">
              {aiExplanation}
            </div>
          </div>

          <div className="mt-4 rounded-xl bg-green-50 p-4">
            <h4 className="font-bold mb-2">🗣 例句</h4>
            <div className="whitespace-pre-line text-gray-700">{examples}</div>
          </div>
        </>
      )}
    </div>
  )
}
