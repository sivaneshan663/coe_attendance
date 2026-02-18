import { useState } from "react";
import { signupAPI } from "../api";
import "../App.css";

export default function Signup({ goLogin }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [sheetId, setSheetId] = useState("");
  const [show, setShow] = useState(false);

  const submit = async () => {
    if (!sheetId) {
      alert("Google Sheet ID is required");
      return;
    }

    try {
      const res = await signupAPI({
        name,
        email,
        username,
        password,
        sheet_id: sheetId
      });

      const data = await res.json();

      if (data.success) {
        alert("Signup successful. Please login.");
        goLogin();
      } else {
        alert(data.message || "Signup failed");
      }
    } catch (err) {
      alert("Server error. Try again.");
      console.error(err);
    }
  };

  return (
    <div className="page-center">
      <div className="auth-container">
        <h2>Create COE Account</h2>

        <input
          placeholder="Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <input
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <input
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />

        <input
          placeholder="Google Sheet ID"
          value={sheetId}
          onChange={(e) => setSheetId(e.target.value)}
        />

        <div className="password-box">
          <input
            type={show ? "text" : "password"}
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
          <span onClick={() => setShow(!show)}>👁</span>
        </div>

        <button onClick={submit}>Sign Up</button>

        <p className="link" onClick={goLogin}>
          Already have an account? Login
        </p>
      </div>
    </div>
  );
}
