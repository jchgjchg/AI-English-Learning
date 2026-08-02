import { useEffect, useState } from "react"
import { getLessons, type LessonSummary } from "../api/lesson"
import { Link } from "react-router-dom"

export default function LessonListPage() {
  const [lessons, setLessons] = useState<LessonSummary[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    getLessons()
      .then((data) => setLessons(data))
      .catch((error) => console.error(error))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="p-10 text-xl">Loading lessons...</div>
  }

  return (
    <main className="min-h-screen bg-slate-50 p-6">
      <div className="max-w-3xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-3xl font-bold">📘 新概念英语</h1>
          <Link
            to="/stats"
            className="flex items-center gap-1 rounded-lg bg-white border border-gray-300 px-4 py-2 text-sm text-gray-600 hover:bg-gray-50 transition-colors"
          >
            📊 学习统计
          </Link>
        </div>

        <p className="text-gray-500">Lesson List</p>

        <div className="mt-6 space-y-4">
          {lessons.map((lesson) => (
            <Link
              key={lesson.id}
              to={`/lesson/${lesson.id}`}
              className="block bg-white rounded-xl shadow p-5 hover:shadow-lg"
            >
              <div className="text-sm text-gray-400">
                Book {lesson.book}
              </div>
              <div className="text-xl font-bold mt-1">
                Lesson {lesson.lesson_number}
              </div>
              <div className="mt-2 text-gray-600">{lesson.title}</div>
            </Link>
          ))}
        </div>
      </div>
    </main>
  )
}
