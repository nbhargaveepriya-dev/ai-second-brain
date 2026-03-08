import { useState } from "react";
import "./index.css";

import Home from "./pages/Home";
import SubmitComplaint from "./pages/SubmitComplaint";
import Dashboard from "./pages/Dashboard";

function App() {
  const [page, setPage] = useState("home");

  const renderPage = () => {
    if (page === "home") return <Home setPage={setPage} />;
    if (page === "submit") return <SubmitComplaint />;
    if (page === "dashboard") return <Dashboard />;
  };

  return (
    <div className="app">

      <div className="topbar">
        Civic Issue Reporting System
      </div>

      <div className="sidebar">
        <a onClick={() => setPage("home")}>Home</a>
        <a onClick={() => setPage("submit")}>Submit Complaint</a>
        <a onClick={() => setPage("dashboard")}>Admin Dashboard</a>
        <a>Settings</a>
      </div>

      <div className="main">
        {renderPage()}
      </div>

    </div>
  );
}

export default App;