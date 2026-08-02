import { BrowserRouter, Routes, Route } from "react-router-dom"
import LessonListPage from "./pages/LessonListPage"
import LessonPage from "./pages/LessonPage"
import StatsPage from "./pages/StatsPage"

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LessonListPage />} />
        <Route path="/lesson/:id" element={<LessonPage />} />
        <Route path="/stats" element={<StatsPage />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
