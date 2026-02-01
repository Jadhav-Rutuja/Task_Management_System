import React, { useState } from "react";
import API from "../api";

function Register({ onRegister }) {
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const response = await API.post("/users/register/", { username, email, password });
      alert("Registered successfully! Please login.");
      setUsername("");
      setEmail("");
      setPassword("");
      onRegister(); 
    } catch (err) {
      console.error(err);
      const errorMsg = err.response?.data?.error || err.response?.data?.password?.[0] || "Registration failed";
      setError(errorMsg);
      alert(`Registration failed: ${errorMsg}`);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="auth-form">
      <h2>Register</h2>
      {error && <div className="error-message">{error}</div>}
      <input
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        required
      />
      <input
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        type="email"
        required
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        minLength="8"
        required
      />
      <button type="submit">Register</button>
      
    </form>
  );
}

export default Register;
