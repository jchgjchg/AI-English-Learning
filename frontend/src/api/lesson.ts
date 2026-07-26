export interface Lesson {

  id: number

  book: number

  lesson_number: number

  title: string

  content: string

  translation: string

  grammar_note: string

  ai_explanation: string

  audio_url: string

}


/**
 * 根据当前访问地址自动选择后端 API
 *
 * 本机:
 * localhost:5173
 * 127.0.0.1:5173
 *
 * 局域网:
 * 192.168.x.x:5173
 *
 */
function getApiBaseUrl(): string {

  const hostname = window.location.hostname


  if (
    hostname === "localhost" ||
    hostname === "127.0.0.1"
  ) {

    return "http://127.0.0.1:8000"

  }


  return `http://${hostname}:8000`

}



export async function getLesson(
  id: number
): Promise<Lesson> {


  const API_BASE_URL = getApiBaseUrl()


  const response = await fetch(
    `${API_BASE_URL}/api/lessons/${id}`
  )


  if (!response.ok) {

    throw new Error(
      "Failed to fetch lesson"
    )

  }


  return response.json()

}