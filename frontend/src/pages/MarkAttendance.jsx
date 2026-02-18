import { useState } from "react";
import "../App.css";

export default function MarkAttendance() {
  const [mode, setMode] = useState("");

  return (
    <div className="dashboard-page">
      <div className="dashboard-content">

        <div className="attendance-header">
          <h2>Mark Attendance</h2>
        </div>

        {/* TWO BOXES */}
        {!mode && (
          <div className="mark-choice-container">
            <div
              className="mark-choice-box"
              onClick={() => setMode("existing")}
            >
              Mark Pre-Existing Student
            </div>

            <div
              className="mark-choice-box"
              onClick={() => setMode("add")}
            >
              Add New Student
            </div>
          </div>
        )}

        {/* PLACEHOLDERS FOR NOW */}
        {mode === "existing" && (
          <div className="attendance-table-container">
            <h3>Mark Existing Student</h3>
            {/* existing logic stays here */}
          </div>
        )}

        {mode === "add" && (
          <div className="attendance-table-container">
            <h3>Add New Student</h3>
            {/* add student logic stays here */}
          </div>
        )}

      </div>
    </div>
  );
}
