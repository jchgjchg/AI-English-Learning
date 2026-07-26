import PronunciationPractice from "./PronunciationPractice"

interface Props {

  number: number

  english: string

  chinese: string

  audio: string

  wordAnalysis: string

  grammarAnalysis: string

  aiExplanation: string

  examples: string

  expanded: boolean

  onToggle: () => void

}

const API_BASE =
  import.meta.env.VITE_API_BASE ??
  "http://localhost:8000"

export default function SentenceCard({

  number,

  english,

  chinese,

  audio,

  wordAnalysis,

  grammarAnalysis,

  aiExplanation,

  examples,

  expanded,

  onToggle

}: Props) {

  return (

    <div
      className="
        mb-5
        rounded-2xl
        border
        bg-white
        p-5
        shadow-sm
      "
    >

      <div
        className="
          text-sm
          text-gray-400
        "
      >

        Sentence {String(number).padStart(2, "0")}

      </div>

      <div
        className="
          mt-2
          text-2xl
          font-semibold
        "
      >

        {english}

      </div>

      <div
        className="
          mt-3
          text-lg
          text-gray-600
        "
      >

        {chinese}

      </div>

      <audio
        controls
        className="
          mt-4
          w-full
        "
        src={`${API_BASE}${audio}`}
      />

      <button
        onClick={onToggle}
        className="
          mt-4
          rounded-lg
          bg-blue-600
          px-4
          py-2
          text-white
          hover:bg-blue-700
        "
      >

        {expanded
          ? "收起学习内容"
          : "展开学习"}

      </button>

      {

        expanded && (

          <>

            <PronunciationPractice

              target={english}

            />

            <div
              className="
                mt-6
                rounded-xl
                bg-slate-50
                p-4
              "
            >

              <h4
                className="
                  font-bold
                  mb-2
                "
              >

                📖 单词

              </h4>

              <div
                className="
                  whitespace-pre-line
                  text-gray-700
                "
              >

                {wordAnalysis}

              </div>

            </div>

            <div
              className="
                mt-4
                rounded-xl
                bg-slate-50
                p-4
              "
            >

              <h4
                className="
                  font-bold
                  mb-2
                "
              >

                📐 语法

              </h4>

              <div
                className="
                  whitespace-pre-line
                  text-gray-700
                "
              >

                {grammarAnalysis}

              </div>

            </div>

            <div
              className="
                mt-4
                rounded-xl
                bg-blue-50
                p-4
              "
            >

              <h4
                className="
                  font-bold
                  mb-2
                "
              >

                🤖 AI老师

              </h4>

              <div
                className="
                  whitespace-pre-line
                  text-gray-700
                "
              >

                {aiExplanation}

              </div>

            </div>

            <div
              className="
                mt-4
                rounded-xl
                bg-green-50
                p-4
              "
            >

              <h4
                className="
                  font-bold
                  mb-2
                "
              >

                🗣 例句

              </h4>

              <div
                className="
                  whitespace-pre-line
                  text-gray-700
                "
              >

                {examples}

              </div>

            </div>

          </>

        )

      }

    </div>

  )

}