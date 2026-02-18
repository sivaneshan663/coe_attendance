import "../App.css";

export default function Navbar({ page, setPage }) {
  return (
    <div className="navbar">
      <div className="navbar-title">COE Attendance</div>

      <div className="navbar-links">
        <button
          className={page === "dashboard" ? "active" : ""}
          onClick={() => setPage("dashboard")}
        >
          Dashboard
        </button>

        <button
          className={page === "view" ? "active" : ""}
          onClick={() => setPage("view")}
        >
          View Attendance
        </button>

        <button
          className={page === "mark" ? "active" : ""}
          onClick={() => setPage("mark")}
        >
          Mark Attendance
        </button>
      </div>
    </div>
  );
}
