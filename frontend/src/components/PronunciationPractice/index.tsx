import { useRef, useState } from "react"

import { calculateScore } from "./score"
import { startSpeechRecognition } from "./speech"
import { Recorder } from "./recorder"

interface Props {

  target: string

}

export default function PronunciationPractice({

  target

}: Props) {

  const recorderRef =
    useRef(new Recorder())

  const [listening, setListening] =
    useState(false)

  const [recording, setRecording] =
    useState(false)

  const [result, setResult] =
    useState("")

  const [score, setScore] =
    useState<number | null>(null)

  const [audioUrl, setAudioUrl] =
    useState("")

  function startRecognition() {

    startSpeechRecognition(

      (text) => {

        setResult(text)

        setScore(
          calculateScore(
            target,
            text
          )
        )

      },

      setListening

    )

  }

  async function startRecording() {

    try {

      await recorderRef.current.start()

      setRecording(true)

    }
    catch (err) {

      console.error(err)

      alert("无法打开麦克风")

    }

  }

  async function stopRecording() {

    const blob =
      await recorderRef.current.stop()

    const url =
      URL.createObjectURL(blob)

    setAudioUrl(url)

    setRecording(false)

  }

  return (

    <div
      className="
        mt-5
        border-t
        pt-4
      "
    >

      <div
        className="
          flex
          gap-3
          flex-wrap
        "
      >

        <button

          onClick={startRecognition}

          className="
            px-4
            py-2
            rounded-lg
            bg-blue-500
            text-white
          "

        >

          {

            listening

              ? "🎤 正在识别..."

              : "🎤 跟读识别"

          }

        </button>

        {

          !recording

            ?

            <button

              onClick={startRecording}

              className="
                px-4
                py-2
                rounded-lg
                bg-green-600
                text-white
              "

            >

              🎙 开始录音

            </button>

            :

            <button

              onClick={stopRecording}

              className="
                px-4
                py-2
                rounded-lg
                bg-red-600
                text-white
              "

            >

              ⏹ 停止录音

            </button>

        }

      </div>

      {

        result &&

        <div
          className="
            mt-5
            space-y-2
          "
        >

          <p>

            👂 识别结果：

            {" "}

            {result}

          </p>

          <p>

            ⭐ 得分：

            {" "}

            {score}%

          </p>

          {

            score !== null &&

            (

              score >= 90

                ?

                <p className="text-green-600">

                  ✅ 发音很好！

                </p>

                :

                <p className="text-orange-600">

                  💡 建议再练习一次。

                </p>

            )

          }

        </div>

      }

      {

        audioUrl &&

        <div
          className="
            mt-5
          "
        >

          <p
            className="
              mb-2
              font-medium
            "
          >

            🎧 我的录音

          </p>

          <audio

            controls

            src={audioUrl}

            className="w-full"

          />

        </div>

      }

    </div>

  )

}