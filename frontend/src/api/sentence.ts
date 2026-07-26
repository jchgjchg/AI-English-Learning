export interface Sentence {

  id:number

  lesson_id:number

  sentence_number:number

  english:string

  chinese:string

  audio_url:string

}


export async function getSentences(
  lessonId:number
):Promise<Sentence[]> {


  const response = await fetch(
    `http://localhost:8000/api/lessons/${lessonId}/sentences`
  )


  if(!response.ok){

    throw new Error(
      "Failed to fetch sentences"
    )

  }


  return response.json()

}