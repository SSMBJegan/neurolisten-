import React from "react";
import "../styles/About.css";

export default function About() {
  return (
    <div className="about-container">
      <h1 className="about-title">
        About <span className="brand-name">NeuroListen</span>
      </h1>

      <p className="about-description">
        <strong>NeuroListen</strong> is an AI-powered diagnostic companion that
        utilizes non-invasive audio biomarkers — such as voice modulation and
        sleep irregularities — to detect early signs of Alzheimer’s disease.
        Built by researchers, neurologists, and engineers, it bridges the gap
        between accessible healthcare and advanced diagnostics.
      </p>

      <div className="mission-vision">
        <div className="mission-box">
          <h2>Our Mission</h2>
          <p>
            To democratize access to early neurological screening using smart,
            affordable, and scalable technology — empowering individuals to take
            control of their brain health before it’s too late.
          </p>
        </div>
        <div className="vision-box">
          <h2>Our Vision</h2>
          <p>
            A world where every individual can detect the risk of Alzheimer’s
            disease in its earliest stages — leading to improved quality of
            life, reduced burden on families, and enhanced long-term care
            outcomes.
          </p>
        </div>
      </div>

      <h2 className="highlight-title">Project Highlights</h2>
      <div className="highlights">
        <div className="highlight-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752774609/voice_assist_ku8zlq.png" alt="Voice Analysis" />
          <h3>Voice Pattern Recognition</h3>
          <p>
            Uses subtle shifts in pitch, pause, and fluency to detect early
            cognitive changes linked to Alzheimer's.
          </p>
        </div>
        <div className="highlight-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752774936/sleep_gxd2pc.jpg" alt="Sleep Monitoring" />
          <h3>Sleep Rhythm Monitoring</h3>
          <p>
            Identifies fragmented or disrupted sleep cycles — a critical
            neurodegenerative marker.
          </p>
        </div>
        <div className="highlight-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752775019/Predict_nrxaz4.webp" alt="AI Model" />
          <h3>AI-Driven Prediction</h3>
          <p>
            Delivers personalized confidence scores through deep learning models
            trained on diverse datasets.
          </p>
        </div>
        <div className="highlight-card">
          <img src="https://res.cloudinary.com/dglupqugv/image/upload/v1752775107/neuro_ejq58g.jpg" alt="Neuro Impact" />
          <h3>Neural Behavior Mapping</h3>
          <p>
            Highlights brain regions impacted by audio biomarkers, improving
            medical interpretability.
          </p>
        </div>
      </div>

      <h2 className="highlight-title">Impact on Human Life</h2>
      <div className="impact-section">
        <p>
          <strong>NeuroListen</strong> has the potential to transform lives by
          detecting Alzheimer’s up to **5 years earlier** than traditional
          clinical symptoms appear. Early intervention can help patients delay
          progression, retain cognitive function longer, and make informed
          decisions about their care and future.
        </p>
        <ul>
          <li>
            🔍 Empowers rural and low-income communities with remote
            screening tools.
          </li>
          <li>🧠 Reduces emotional and financial strain on families.</li>
          <li>
            📊 Enhances longitudinal tracking for researchers and neurologists.
          </li>
        </ul>
      </div>
    </div>
  );
}
