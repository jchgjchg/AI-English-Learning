export interface Sentence {
  id: number
  lesson_id: number
  sentence_number: number
  english: string
  chinese: string
  audio_url: string
  start_time: number | null
  end_time: number | null
  word_analysis: string
  grammar_analysis: string
  ai_explanation: string
  example_sentences: string
}

export async function getSentences(lessonId: number): Promise<Sentence[]> {
  const response = await fetch(`/api/lessons/${lessonId}/sentences`)
  if (!response.ok) {
    throw new Error("Failed to fetch sentences")
  }
  return response.json()
}
