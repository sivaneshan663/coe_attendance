import { useEffect, useState } from "react";
import { getAttendanceAPI, downloadExcel } from "../api";
import "../App.css";

export default function ViewAttendance() {
  const [data, setData] = useState([]);
  const [date, setDate] = useState("");

  useEffect(() => {
    getAttendanceAPI().then(setData);
  }, []);

  return (
    <div className="dashboard-page">
      <div className="dashboard-content">

        <div className="attendance-header">
          <h2>View Attendance</h2>

          <div className="attendance-actions">
            <input
              type="date"
              value={date}
              onChange={(e) => {
                setDate(e.target.value);
                getAttendanceAPI(e.target.value).then(setData);
              }}
            />
            <button onClick={downloadExcel}>Download Excel</button>
          </div>
        </div>

        <div className="attendance-table-container">
          <table>
            <thead>
              <tr>
                <th>Student ID</th>
                <th>Name</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {data.map((row, i) => (
                <tr key={i}>
                  <td>{row.student_id}</td>
                  <td>{row.Name}</td>
                  <td>{date ? row[date] : "-"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

      </div>
    </div>
  );
}
