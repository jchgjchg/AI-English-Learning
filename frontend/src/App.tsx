import {
  BrowserRouter,
  Routes,
  Route
} from "react-router-dom"


import LessonListPage from "./pages/LessonListPage"

import LessonPage from "./pages/LessonPage"



function App(){


  return (

    <BrowserRouter>


      <Routes>


        <Route

          path="/"

          element={
            <LessonListPage/>
          }

        />



        <Route

          path="/lesson/:id"

          element={
            <LessonPage/>
          }

        />


      </Routes>


    </BrowserRouter>

  )

}



export default App