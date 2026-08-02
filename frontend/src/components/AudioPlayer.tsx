import { useRef, useState } from "react"

interface Props {
  src: string
}

const SPEEDS = [0.5, 0.75, 1, 1.25, 1.5]

export default function AudioPlayer({ src }: Props) {
  const audioRef = useRef<HTMLAudioElement | null>(null)
  const [speed, setSpeed] = useState(1)

  function changeSpeed(newSpeed: number) {
    setSpeed(newSpeed)
    if (audioRef.current) {
      audioRef.current.playbackRate = newSpeed
    }
  }

  return (
    <div className="mt-6">
      <h3 className="font-bold mb-3">🔊 课文朗读</h3>

      <audio
        ref={audioRef}
        controls
        className="w-full"
        src={src}
      />

      {/* 语速控制 */}
      <div className="mt-3 flex items-center gap-2">
        <span className="text-sm text-gray-500 mr-1">语速：</span>
        {SPEEDS.map((s) => (
          <button
            key={s}
            onClick={() => changeSpeed(s)}
            className={`
              px-3 py-1 rounded-lg text-sm font-medium transition-colors
              ${
                speed === s
                  ? "bg-blue-600 text-white shadow"
                  : "bg-gray-100 text-gray-600 hover:bg-gray-200"
              }
            `}
          >
            {s}x
          </button>
        ))}
      </div>
    </div>
  )
}
