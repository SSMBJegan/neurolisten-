import React, { useState } from "react";
import { Link } from "react-router-dom";
import "../styles/Navbar.css";

export default function Navbar() {
  const [showModal, setShowModal] = useState(false);
  const [isLogin, setIsLogin] = useState(true);

  const toggleModal = () => {
    setShowModal(!showModal);
  };

  return (
    <>
      <nav className="navbar">
        <div className="logo">
          <Link to="/">NeuroListen</Link>
        </div>
        <ul className="nav-links">
          <li><Link to="/">Home</Link></li>
          <li><Link to="/about">About</Link></li>
          <li><Link to="/services">Services</Link></li>
        </ul>
        <div className="auth-buttons">
          <button onClick={() => { setIsLogin(true); toggleModal(); }}>Login</button>
          <button onClick={() => { setIsLogin(false); toggleModal(); }}>Sign Up</button>
        </div>
      </nav>

      {showModal && (
        <div className="modal-overlay">
          <div className="modal">
            <h2>{isLogin ? "Login" : "Sign Up"}</h2>
            <input type="text" placeholder="Email" />
            <input type="password" placeholder="Password" />
            {!isLogin && <input type="password" placeholder="Confirm Password" />}
            <button className="modal-submit">{isLogin ? "Login" : "Sign Up"}</button>
            <p onClick={() => setIsLogin(!isLogin)} className="switch-mode">
              {isLogin ? "Don't have an account? Sign Up" : "Already have an account? Login"}
            </p>
            <span className="close-btn" onClick={toggleModal}>×</span>
          </div>
        </div>
      )}
    </>
  );
}
