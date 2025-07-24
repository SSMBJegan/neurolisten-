import React from "react";
import "../styles/Services.css";

export default function Services() {
  return (
    <div className="services-container">
      <h1>Our Services</h1>
      <p className="intro">
        We provide AI-powered tools to help detect, monitor, and understand Alzheimer's at its earliest stages.
      </p>

      <div className="service-cards">
        <div className="service-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752775269/brain_szxdr1.avif" alt="Voice Analysis" />
          <h3>Voice-based Alzheimer Prediction</h3>
          <p>
            Our ML model analyzes subtle voice patterns to detect early signs of cognitive impairment.
          </p>
        </div>

        <div className="service-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752775432/sleep1_jxpzvy.png" alt="Sleep Pattern Analysis" />
          <h3>Sleep Pattern Analysis</h3>
          <p>
            Using wearables, we track and analyze sleep disruptions often linked with neurodegenerative disorders.
          </p>
        </div>

        <div className="service-card">
          <img src="/images/timeline.png" alt="Progression Reports" />
          <h3>Progression Timeline Reports</h3>
          <p>
            Visual reports and graphs help track the progression over time, aiding doctors in treatment planning.
          </p>
        </div>

        <div className="service-card">
          <img src="/images/confidence.png" alt="Confidence Scoring" />
          <h3>Confidence Scoring with Visualization</h3>
          <p>
            We provide explainable AI insights with confidence scores and intuitive visualization tools.
          </p>
        </div>
      </div>

      <h2 className="roadmap-title">Diagnosis Roadmap</h2>
      <ol className="roadmap">
        <li>🗣️ Step 1: Submit voice samples or sleep data</li>
        <li>🧠 Step 2: Our AI model processes and analyzes patterns</li>
        <li>📊 Step 3: Receive real-time diagnosis results & scores</li>
        <li>📁 Step 4: Access detailed reports and predictions</li>
        <li>👨‍⚕️ Step 5: Consult doctors using our visual insights</li>
      </ol>
    </div>
  );
}
