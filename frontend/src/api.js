const BASE = "http://localhost:5000";

/* ---------- SIGNUP ---------- */
export const signupAPI = (data) =>
  fetch(`${BASE}/signup`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  }).then((res) => res.json());

/* ---------- LOGIN ---------- */
export const loginAPI = (data) =>
  fetch(`${BASE}/login`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  }).then((res) => res.json());

/* ---------- VIEW ATTENDANCE ---------- */
export const getAttendanceAPI = (date = "") =>
  fetch(
    date
      ? `${BASE}/attendance?date=${date}`
      : `${BASE}/attendance`,
    {
      credentials: "include",
    }
  ).then((res) => res.json());

/* ---------- MARK BY STUDENT ID ---------- */
export const markAttendanceAPI = (data) =>
  fetch(`${BASE}/mark`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

/* ---------- MARK BY ROLL NO ---------- */
export const markByRollAPI = (data) =>
  fetch(`${BASE}/mark-by-roll`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  }).then((res) => res.json());

/* ---------- CHECK STUDENT ID ---------- */
export const checkStudentIdAPI = (studentId) =>
  fetch(`${BASE}/check-student-id/${studentId}`, {
    credentials: "include",
  }).then((res) => res.json());

/* ---------- ADD NEW STUDENT ---------- */
export const addStudentAPI = (data) =>
  fetch(`${BASE}/add-student`, {
    method: "POST",
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  }).then((res) => res.json());

/* ---------- DOWNLOAD EXCEL ---------- */
export const downloadExcel = () => {
  window.location.href = `${BASE}/download`;
};
