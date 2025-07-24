import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import AlzheimerPredictionApp from "./components/AlzheimerPredictionApp";
import About from "./components/About";
import Services from "./components/Services";
import Navbar from "./components/Navbar";
import Login from "./components/Login";
import Signup from "./components/Signup";

function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={<AlzheimerPredictionApp />} />
        <Route path="/about" element={<About />} />
        <Route path="/services" element={<Services />} />
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
      </Routes>
    </Router>
  );
}

export default App;
