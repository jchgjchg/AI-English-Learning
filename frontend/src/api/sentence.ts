export interface Sentence {

  id: number

  lesson_id: number

  sentence_number: number

  english: string

  chinese: string

  audio_url: string

  word_analysis: string

  grammar_analysis: string

  ai_explanation: string

  example_sentences: string

}





function getApiBaseUrl(): string {


  const hostname =
    window.location.hostname



  if (
    hostname === "localhost" ||
    hostname === "127.0.0.1"
  ) {

    return "http://127.0.0.1:8000"

  }



  return `http://${hostname}:8000`

}





export async function getSentences(
  lessonId: number
): Promise<Sentence[]> {


  const API_BASE_URL =
    getApiBaseUrl()



  const response =
    await fetch(
      `${API_BASE_URL}/api/lessons/${lessonId}/sentences`
    )



  if (!response.ok) {

    throw new Error(
      "Failed to fetch sentences"
    )

  }



  return response.json()

}