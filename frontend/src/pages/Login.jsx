import { useState } from "react";
import { loginAPI } from "../api";
import "../App.css";

export default function Login({ onLogin, goSignup }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const submit = async () => {
  console.log("Login clicked", username, password);

  try {
    const data = await loginAPI({ username, password });

    if (data.success) {
      onLogin();
    } else {
      alert("Invalid username or password");
    }
  } catch (err) {
    console.error(err);
    alert("Server error");
  }
};


  return (
    <div className="page-center">
      <div className="auth-container">
        <h2>COE Login</h2>

        <input
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button onClick={submit}>Login</button>

        <p className="link" onClick={goSignup}>
          Create account
        </p>
      </div>
    </div>
  );
}
