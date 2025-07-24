import React, { useState } from "react";
import "../styles/Auth.css";
import { FaEnvelope, FaLock } from "react-icons/fa";

export default function Login() {
  const [showPassword, setShowPassword] = useState(false);

  return (
    <div className="auth-container">
      <h2>Login</h2>
      <form className="auth-form">
        <div className="input-group">
          <FaEnvelope className="input-icon" />
          <input type="email" placeholder="Email" required />
        </div>
        <div className="input-group">
          <FaLock className="input-icon" />
          <input
            type={showPassword ? "text" : "password"}
            placeholder="Password"
            required
          />
          <span
            className="toggle-password"
            onClick={() => setShowPassword(!showPassword)}
          >
            {showPassword ? "🙈" : "👁️"}
          </span>
        </div>
        <div className="auth-options">
          <label>
            <input type="checkbox" /> Remember me
          </label>
          <a href="/">Forgot password?</a>
        </div>
        <button type="submit">Login</button>
      </form>
    </div>
  );
}
