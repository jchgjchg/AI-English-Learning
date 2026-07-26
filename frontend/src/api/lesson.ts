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

  created_at?: string | null

}



export interface LessonSummary {

  id: number

  book: number

  lesson_number: number

  title: string

}



/**
 * 自动获取后端 API 地址
 *
 * 支持:
 *
 * localhost
 * 127.0.0.1
 * 局域网 IP
 *
 */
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





/**
 * 获取课程列表
 *
 * GET /api/lessons
 */
export async function getLessons()
: Promise<LessonSummary[]> {


  const API_BASE_URL =
    getApiBaseUrl()



  const response =
    await fetch(
      `${API_BASE_URL}/api/lessons`
    )



  if (!response.ok) {

    throw new Error(
      "Failed to fetch lessons"
    )

  }



  return response.json()

}







/**
 * 获取课程详情
 *
 * GET /api/lessons/{id}
 */
export async function getLesson(
  id:number
)
: Promise<Lesson> {


  const API_BASE_URL =
    getApiBaseUrl()



  const response =
    await fetch(
      `${API_BASE_URL}/api/lessons/${id}`
    )



  if (!response.ok) {

    throw new Error(
      "Failed to fetch lesson"
    )

  }



  return response.json()

}