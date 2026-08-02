export interface StatsSummary {
  today: {
    practices: number
    avg_score: number
    duration: number
    plays: number
  }
  cumulative: {
    total_practices: number
    avg_score: number
    max_score: number
    total_duration: number
    total_plays: number
    practiced_sentences: number
    practiced_lessons: number
    total_lessons: number
  }
}

export interface DailyStat {
  date: string
  practices: number
  avg_score: number
  duration: number
}

export interface RecentScore {
  id: number
  score: number
  sentence_id: number
  sentence_text: string
  created_at: string
}

export async function getStatsSummary(): Promise<StatsSummary> {
  const resp = await fetch("/api/stats/summary")
  if (!resp.ok) throw new Error("Failed to fetch stats")
  return resp.json()
}

export async function getDailyStats(days: number = 14): Promise<DailyStat[]> {
  const resp = await fetch(`/api/stats/daily?days=${days}`)
  if (!resp.ok) throw new Error("Failed to fetch daily stats")
  return resp.json()
}

export async function getRecentScores(limit: number = 20): Promise<RecentScore[]> {
  const resp = await fetch(`/api/stats/recent-scores?limit=${limit}`)
  if (!resp.ok) throw new Error("Failed to fetch recent scores")
  return resp.json()
}

export async function recordPlayEvent(
  lessonId?: number,
  sentenceId?: number,
  duration: number = 0,
) {
  await fetch("/api/stats/record-play", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      lesson_id: lessonId,
      sentence_id: sentenceId,
      duration,
    }),
  })
}
