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
 * 获取课程列表
 */
export async function getLessons(): Promise<LessonSummary[]> {
  const response = await fetch("/api/lessons")
  if (!response.ok) {
    throw new Error("Failed to fetch lessons")
  }
  return response.json()
}

/**
 * 获取课程详情
 */
export async function getLesson(id: number): Promise<Lesson> {
  const response = await fetch(`/api/lessons/${id}`)
  if (!response.ok) {
    throw new Error("Failed to fetch lesson")
  }
  return response.json()
}
