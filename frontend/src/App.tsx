import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [status, setStatus] = useState("Checking...");
  const [project, setProject] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/health")
      .then((response) => response.json())
      .then((data) => {
        setStatus("OK");
        setProject(data.project);
      })
      .catch((error) => {
        console.error(error);
        setStatus("Offline");
      });
  }, []);

  return (
    <div className="container">
      <h1>AI-English-Learning</h1>

      <p>
        AI powered English learning platform
      </p>

      <hr />

      <h2>Backend Status</h2>

      <p>Status: {status}</p>

      <p>Project: {project}</p>
    </div>
  );
}

export default App;