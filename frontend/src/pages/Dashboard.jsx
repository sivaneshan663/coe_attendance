import "../App.css";

export default function Dashboard({ setPage }) {
  return (
    <div className="page-center">
      <div className="dashboard">
        <h2>COE Dashboard</h2>

        <div className="dashboard-boxes">
          <div
            className="dashboard-box"
            onClick={() => setPage("view")}
          >
            📊 View Attendance
          </div>

          <div
            className="dashboard-box"
            onClick={() => setPage("mark")}
          >
            ✍️ Mark Attendance
          </div>
        </div>
      </div>
    </div>
  );
}
