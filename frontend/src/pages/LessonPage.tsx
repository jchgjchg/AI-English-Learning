import { useEffect, useState } from "react"

import {
  useParams
} from "react-router-dom"


import {
  getLesson,
  type Lesson
} from "../api/lesson"


import {
  getSentences,
  type Sentence
} from "../api/sentence"


import AudioPlayer from "../components/AudioPlayer"
import AIExplanation from "../components/AIExplanation"
import GrammarCard from "../components/GrammarCard"
import SentenceCard from "../components/SentenceCard"



export default function LessonPage() {


  const {
    id
  } = useParams()



  const [lesson, setLesson] =
    useState<Lesson | null>(null)



  const [sentences, setSentences] =
    useState<Sentence[]>([])



  const [loading, setLoading] =
    useState(true)



  const [expandedSentence, setExpandedSentence] =
    useState<number | null>(null)





  useEffect(() => {


    async function loadData() {


      try {


        const lessonId =
          Number(id)



        if (!lessonId) {

          return

        }



        const lessonData =
          await getLesson(
            lessonId
          )



        const sentenceData =
          await getSentences(
            lessonId
          )



        setLesson(
          lessonData
        )



        setSentences(
          sentenceData
        )


      }
      catch (error) {


        console.error(error)


      }
      finally {


        setLoading(false)


      }


    }



    loadData()



  }, [id])







  if (loading) {


    return (

      <div
        className="
          p-10
          text-xl
        "
      >

        Loading lesson...

      </div>

    )

  }






  if (!lesson) {


    return (

      <div className="p-10">

        Lesson not found

      </div>

    )

  }






  return (

    <main
      className="
        min-h-screen
        bg-slate-50
        p-6
      "
    >


      <div
        className="
          max-w-3xl
          mx-auto
        "
      >


        <header>


          <h1
            className="
              text-3xl
              font-bold
            "
          >

            📘 新概念英语

          </h1>



          <p
            className="
              mt-2
              text-gray-500
            "
          >

            Book {lesson.book}
            {" "}
            Lesson {lesson.lesson_number}

          </p>


        </header>






        <section
          className="
            mt-6
            bg-white
            rounded-2xl
            shadow
            p-6
          "
        >



          <h2
            className="
              text-2xl
              font-bold
            "
          >

            {lesson.title}

          </h2>





          <AudioPlayer
            src={
              lesson.audio_url
            }
          />







          <div className="mt-8">


            <h3
              className="
                font-bold
                text-lg
              "
            >

              🇬🇧 English

            </h3>



            <p
              className="
                mt-3
                whitespace-pre-line
                text-lg
              "
            >

              {lesson.content}

            </p>


          </div>







          <div className="mt-8">


            <h3
              className="
                font-bold
                text-lg
              "
            >

              🇨🇳 中文

            </h3>



            <p
              className="
                mt-3
                whitespace-pre-line
                text-lg
              "
            >

              {lesson.translation}

            </p>


          </div>







          <div className="mt-10">


            <h3
              className="
                text-xl
                font-bold
                mb-4
              "
            >

              📖 逐句学习

            </h3>




            {
              sentences.map(
                (sentence) => (


                  <SentenceCard


                    key={
                      sentence.id
                    }



                    number={
                      sentence.sentence_number
                    }



                    english={
                      sentence.english
                    }



                    chinese={
                      sentence.chinese
                    }



                    audio={
                      sentence.audio_url
                    }



                    wordAnalysis={
                      sentence.word_analysis
                    }



                    grammarAnalysis={
                      sentence.grammar_analysis
                    }



                    aiExplanation={
                      sentence.ai_explanation
                    }



                    examples={
                      sentence.example_sentences
                    }



                    expanded={
                      expandedSentence === sentence.id
                    }



                    onToggle={() =>

                      setExpandedSentence(

                        expandedSentence === sentence.id

                          ? null

                          : sentence.id

                      )

                    }


                  />


                )

              )

            }


          </div>







          <AIExplanation

            content={
              lesson.ai_explanation
            }

          />







          <GrammarCard

            content={
              lesson.grammar_note
            }

          />




        </section>


      </div>


    </main>


  )

}