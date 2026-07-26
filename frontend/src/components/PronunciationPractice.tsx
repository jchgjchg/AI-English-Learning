import {
  useState
} from "react"



interface Props {

  target:string

}



export default function PronunciationPractice({

  target

}:Props){



  const [listening,setListening]
  =
  useState(false)



  const [result,setResult]
  =
  useState("")



  const [score,setScore]
  =
  useState<number | null>(null)




  function startRecognition(){


    const SpeechRecognition =
      window.SpeechRecognition ||
      window.webkitSpeechRecognition



    if(!SpeechRecognition){

      alert(
        "当前浏览器不支持语音识别，请使用Chrome"
      )

      return

    }



    const recognition =
      new SpeechRecognition()



    recognition.lang =
      "en-US"


    recognition.continuous =
      false



    recognition.interimResults =
      false




    recognition.onstart=()=>{

      setListening(true)

    }



    recognition.onend=()=>{

      setListening(false)

    }



    recognition.onresult=(event:any)=>{


      const text =
        event.results[0][0].transcript



      setResult(text)



      calculateScore(
        text
      )


    }




    recognition.start()


  }





  function calculateScore(
    text:string
  ){


    const a =
      target
      .toLowerCase()
      .replace(/[^\w\s]/g,"")


    const b =
      text
      .toLowerCase()
      .replace(/[^\w\s]/g,"")



    if(
      a===b
    ){

      setScore(100)

      return

    }



    const wordsA =
      a.split(" ")



    const wordsB =
      b.split(" ")



    let same=0



    wordsA.forEach(word=>{

      if(
        wordsB.includes(word)
      ){

        same++

      }

    })



    const value =
      Math.round(
        same /
        wordsA.length *
        100
      )



    setScore(value)

  }





  return (

    <div
      className="
      mt-5
      border-t
      pt-4
      "
    >


      <button

        onClick={
          startRecognition
        }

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
          ?
          "🎤 正在听..."
          :
          "🎤 开始跟读"
        }


      </button>



      {
        result && (

          <div
            className="
            mt-4
            space-y-2
            "
          >

            <p>

              👂 识别:
              {" "}
              {result}

            </p>


            <p>

              ⭐ 得分:
              {" "}
              {score}%

            </p>



            {
              score &&
              score>=90
              ?

              <p>

                ✅ 发音很好！

              </p>

              :

              <p>

                💡 建议多练习一次

              </p>

            }


          </div>

        )
      }



    </div>


  )

}