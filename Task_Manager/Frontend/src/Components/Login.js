import React, { useState } from "react";
import API from "../api";

function Login({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const res = await API.post("/users/login/", { username, password });
      localStorage.setItem("user_id", res.data.user_id);
      localStorage.setItem("username", username);
      setUsername("");
      setPassword("");
      alert("Login successful!");
      onLogin(); 
    } catch (err) {
      console.error(err);
      const errorMsg = err.response?.data?.error || "Login failed";
      setError(errorMsg);
      alert(`Login failed: ${errorMsg}`);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="auth-form">
      <h2>Login</h2>
      {error && <div className="error-message">{error}</div>}
      <input
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        required
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        required
      />
      <button type="submit">Login</button>
    </form>
  );
}

export default Login;
