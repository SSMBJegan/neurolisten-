import React from "react";
import { useEffect } from "react";
import { motion } from "framer-motion";
import { Upload } from "lucide-react";

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import "../styles/AlzheimerPredictionApp.css";

const confidenceData = [
  { time: '0s', confidence: 0.2 },
  { time: '5s', confidence: 0.45 },
  { time: '10s', confidence: 0.65 },
  { time: '15s', confidence: 0.8 },
  { time: '20s', confidence: 0.9 },
];



export default function AlzheimerPredictionApp() {

  return (

    <div className="app-container">
      {/* Hero Section */}
      <section className="hero-section">
        <motion.h1
          initial={{ opacity: 0, y: -30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
          className="hero-title"
        >
          Alzheimer's Disease Predictor
        </motion.h1>
        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5, duration: 1 }}
          className="hero-subtext"
        >
          Upload a voice or sleep audio file to detect early signs of Alzheimer's using our intelligent prediction model.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 1, duration: 1 }}
          className="neural-net-placeholder"
        >
          <span className="placeholder-text">[ Neural Net Animation ]</span>
        </motion.div>
      </section>

      {/* Upload Section */}
      <section className="upload-section">
        <div className="upload-box">
          <h2 className="upload-title">Upload Your Audio</h2>
          <div className="upload-area">
            <Upload className="upload-icon" size={32} />
            <p className="upload-instruction">Click or drag a .wav file here</p>
          </div>
          <button className="analyze-button">Analyze Now</button>
        </div>
      </section>

      {/* Timeline Section */}
      <section className="timeline-section">
        <h2 className="section-title">Progression Timeline</h2>
        <div className="timeline-grid">
          <motion.div initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }} className="timeline-card">
            <h3 className="timeline-title">Healthy</h3>
            <p className="timeline-description">
              Individuals show normal memory, attention, and speech patterns. No cognitive decline or signs of neurological degradation are present. Brain regions remain well-structured with strong neural activity.
            </p>
          </motion.div>
          <motion.div initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }} className="timeline-card">
            <h3 className="timeline-title">Mild Cognitive Impairment (MCI)</h3>
            <p className="timeline-description">
              Noticeable forgetfulness and changes in thinking or behavior. Voice patterns may exhibit pauses, hesitations, and reduced fluency. Early neural disruption detected in hippocampus and frontal lobes.
            </p>
          </motion.div>
          <motion.div initial={{ opacity: 0, y: 30 }} whileInView={{ opacity: 1, y: 0 }} transition={{ delay: 0.6 }} className="timeline-card">
            <h3 className="timeline-title">Alzheimer's Stage</h3>
            <p className="timeline-description">
              Significant memory loss, language impairment, and disturbed sleep. Audio analysis reveals speech fragmentation, slower articulation, and emotional flattening. Brain imaging shows marked atrophy and synaptic dysfunction.
            </p>
          </motion.div>
        </div>
      </section>

      {/* Confidence Graph */}
      <section className="confidence-section">
        <h2 className="section-title">Prediction Confidence</h2>
        <div className="confidence-box">
          <p className="confidence-text">Your model's confidence score over time</p>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={confidenceData}>
              <CartesianGrid stroke="#ccc" />
              <XAxis dataKey="time" />
              <YAxis domain={[0, 1]} />
              <Tooltip />
              <Line type="monotone" dataKey="confidence" stroke="#00bfa6" strokeWidth={3} dot={{ r: 4 }} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </section>

      


      {/* Footer */}
      <footer className="footer">
        <div className="footer-content">
          <div className="footer-left">
            <h3>NeuroListen</h3>
            <p>Early Alzheimer's Detection with AI</p>
          </div>
          <div className="footer-links">
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/services">Services</a>
            <a href="/contact">Contact</a>
          </div>
          <div className="footer-contact">
            <p>Email: support@neurolisten.ai</p>
            <p>Phone: +91 98765 43210</p>
          </div>
        </div>
        <div className="footer-bottom">
          © 2025 NeuroListen | All Rights Reserved
        </div>
      </footer>
    </div>
  );
}
