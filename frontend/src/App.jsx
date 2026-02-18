import { useState } from "react";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Dashboard from "./pages/Dashboard";
import ViewAttendance from "./pages/ViewAttendance";
import MarkAttendance from "./pages/MarkAttendance";
import Navbar from "./components/Navbar";
import "./App.css";

function App() {
  const [logged, setLogged] = useState(false);
  const [page, setPage] = useState("login");

  // -------- NOT LOGGED IN --------
  if (!logged) {
    return page === "login"
      ? <Login onLogin={() => setLogged(true)} goSignup={() => setPage("signup")} />
      : <Signup goLogin={() => setPage("login")} />;
  }

  // -------- LOGGED IN (WITH NAVBAR) --------
  return (
    <>
      <Navbar setPage={setPage} />

      {page === "dashboard" && <Dashboard setPage={setPage} />}
      {page === "view" && <ViewAttendance />}
      {page === "mark" && <MarkAttendance />}
    </>
  );
}

export default App;
