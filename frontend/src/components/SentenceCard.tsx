interface Props {

  number: number

  english: string

  chinese: string

  audio: string

}



export default function SentenceCard({

  number,

  english,

  chinese,

  audio

}: Props) {


  const audioUrl =
    audio.startsWith("http")
      ? audio
      : `http://127.0.0.1:8000${audio}`



  return (

    <div
      className="
        border
        rounded-xl
        p-5
        mb-4
        bg-white
        shadow-sm
      "
    >


      {/* 句子编号 */}

      <div
        className="
          text-sm
          text-gray-400
          mb-3
        "
      >

        Sentence {String(number).padStart(2,"0")}

      </div>




      {/* 英文 */}

      <div
        className="
          text-xl
          font-bold
          text-slate-800
        "
      >

        {english}

      </div>




      {/* 中文 */}

      <div
        className="
          mt-3
          text-gray-600
          text-lg
        "
      >

        {chinese}

      </div>





      {/* 音频 */}

      <div
        className="
          mt-5
        "
      >

        <audio

          controls

          className="
            w-full
          "

          src={audioUrl}

        />


      </div>



    </div>

  )

}