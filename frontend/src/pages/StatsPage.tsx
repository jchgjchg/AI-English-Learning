import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  getStatsSummary,
  getDailyStats,
  getRecentScores,
  type StatsSummary,
  type DailyStat,
  type RecentScore,
} from "../api/stats"

function formatDuration(seconds: number): string {
  if (seconds < 60) return `${Math.round(seconds)}秒`
  if (seconds < 3600) {
    const m = Math.floor(seconds / 60)
    const s = Math.round(seconds % 60)
    return `${m}分${s}秒`
  }
  const h = Math.floor(seconds / 3600)
  const m = Math.floor((seconds % 3600) / 60)
  return `${h}小时${m}分`
}

function getScoreColor(score: number) {
  if (score >= 85) return "text-green-600"
  if (score >= 70) return "text-blue-600"
  if (score >= 55) return "text-yellow-600"
  return "text-red-600"
}

function getScoreBg(score: number) {
  if (score >= 85) return "bg-green-500"
  if (score >= 70) return "bg-blue-500"
  if (score >= 55) return "bg-yellow-500"
  return "bg-red-500"
}

export default function StatsPage() {
  const [summary, setSummary] = useState<StatsSummary | null>(null)
  const [daily, setDaily] = useState<DailyStat[]>([])
  const [recent, setRecent] = useState<RecentScore[]>([])
  const [loading, setLoading] = useState(true)
  const [view, setView] = useState<"overview" | "daily" | "scores">("overview")

  useEffect(() => {
    async function load() {
      try {
        const [s, d, r] = await Promise.all([
          getStatsSummary(),
          getDailyStats(14),
          getRecentScores(20),
        ])
        setSummary(s)
        setDaily(d)
        setRecent(r)
      } catch (err) {
        console.error(err)
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  if (loading) {
    return <div className="p-10 text-xl">Loading stats...</div>
  }

  if (!summary) {
    return <div className="p-10">Failed to load stats</div>
  }

  const maxPractices = Math.max(...daily.map((d) => d.practices), 1)

  return (
    <main className="min-h-screen bg-slate-50 p-6">
      <div className="max-w-3xl mx-auto">
        {/* 导航 */}
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-3xl font-bold">📊 学习统计</h1>
          <Link
            to="/"
            className="text-sm text-blue-600 hover:text-blue-800"
          >
            ← 返回课程列表
          </Link>
        </div>

        {/* 今日概览 */}
        <section className="bg-white rounded-2xl shadow p-6 mb-6">
          <h2 className="text-lg font-bold mb-4">📅 今日学习</h2>
          <div className="grid grid-cols-4 gap-4 text-center">
            <div className="rounded-xl bg-blue-50 p-4">
              <div className="text-2xl font-bold text-blue-700">
                {summary.today.practices}
              </div>
              <div className="text-sm text-gray-500 mt-1">练习次数</div>
            </div>
            <div className="rounded-xl bg-green-50 p-4">
              <div className="text-2xl font-bold text-green-700">
                {summary.today.avg_score || "-"}
              </div>
              <div className="text-sm text-gray-500 mt-1">平均分</div>
            </div>
            <div className="rounded-xl bg-purple-50 p-4">
              <div className="text-2xl font-bold text-purple-700">
                {formatDuration(summary.today.duration)}
              </div>
              <div className="text-sm text-gray-500 mt-1">学习时长</div>
            </div>
            <div className="rounded-xl bg-orange-50 p-4">
              <div className="text-2xl font-bold text-orange-700">
                {summary.today.plays}
              </div>
              <div className="text-sm text-gray-500 mt-1">播放次数</div>
            </div>
          </div>
        </section>

        {/* 累计概览 */}
        <section className="bg-white rounded-2xl shadow p-6 mb-6">
          <h2 className="text-lg font-bold mb-4">📈 累计数据</h2>
          <div className="grid grid-cols-3 gap-4 text-center">
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {summary.cumulative.total_practices}
              </div>
              <div className="text-sm text-gray-500 mt-1">总练习次数</div>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {summary.cumulative.avg_score}
              </div>
              <div className="text-sm text-gray-500 mt-1">总平均分</div>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {summary.cumulative.max_score}
              </div>
              <div className="text-sm text-gray-500 mt-1">最高分</div>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {formatDuration(summary.cumulative.total_duration)}
              </div>
              <div className="text-sm text-gray-500 mt-1">总学习时长</div>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {summary.cumulative.total_plays}
              </div>
              <div className="text-sm text-gray-500 mt-1">总播放次数</div>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <div className="text-2xl font-bold text-slate-800">
                {summary.cumulative.practiced_sentences}
              </div>
              <div className="text-sm text-gray-500 mt-1">练习句子数</div>
            </div>
          </div>
        </section>

        {/* 每日趋势图 */}
        <section className="bg-white rounded-2xl shadow p-6 mb-6">
          <h2 className="text-lg font-bold mb-4">📊 每日趋势（近14天）</h2>
          <div className="space-y-2">
            {daily.map((day) => {
              const pct = maxPractices > 0 ? (day.practices / maxPractices) * 100 : 0
              return (
                <div key={day.date} className="flex items-center gap-3 text-sm">
                  <span className="w-20 text-gray-500 shrink-0">
                    {day.date.slice(5)}
                  </span>
                  <div className="flex-1 h-6 bg-gray-100 rounded-full overflow-hidden">
                    <div
                      className="h-full bg-blue-500 rounded-full transition-all"
                      style={{ width: `${Math.max(pct, 2)}%` }}
                    />
                  </div>
                  <span className="w-16 text-right text-gray-700 shrink-0">
                    {day.practices}次
                  </span>
                  <span className={`w-10 text-right shrink-0 ${getScoreColor(day.avg_score)}`}>
                    {day.avg_score || "-"}
                  </span>
                </div>
              )
            })}
          </div>
          <div className="flex justify-end gap-4 mt-2 text-xs text-gray-400">
            <span>条形 = 练习次数</span>
            <span>数字 = 日均分</span>
          </div>
        </section>

        {/* 最近评分 */}
        <section className="bg-white rounded-2xl shadow p-6">
          <h2 className="text-lg font-bold mb-4">🕐 最近练习</h2>
          {recent.length === 0 ? (
            <p className="text-sm text-gray-500">暂无练习记录</p>
          ) : (
            <div className="space-y-2 max-h-80 overflow-y-auto">
              {recent.map((r) => (
                <div
                  key={r.id}
                  className="flex items-center justify-between rounded-lg bg-gray-50 p-3 text-sm"
                >
                  <div className="flex items-center gap-3 min-w-0">
                    <span className={`font-bold shrink-0 ${getScoreColor(r.score)}`}>
                      {r.score}分
                    </span>
                    <span className="text-gray-600 truncate">
                      {r.sentence_text || `句子 #${r.sentence_id}`}
                    </span>
                  </div>
                  <span className="text-gray-400 text-xs shrink-0 ml-3">
                    {new Date(r.created_at).toLocaleString("zh-CN", {
                      month: "2-digit",
                      day: "2-digit",
                      hour: "2-digit",
                      minute: "2-digit",
                    })}
                  </span>
                </div>
              ))}
            </div>
          )}
        </section>
      </div>
    </main>
  )
}
