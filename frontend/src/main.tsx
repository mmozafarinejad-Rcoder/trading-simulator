import React from 'react';
import { createRoot } from 'react-dom/client';
import './styles.css';

function App() {
  return <main className="shell">
    <header><div className="brand">TS <span>Trading Simulator</span></div><span className="tag">EDUCATION MODE</span></header>
    <section className="welcome"><p className="eyebrow">MARKET PRACTICE LAB</p><h1>Learn by experiencing the market.</h1><p>Practice on historical markets without risking real capital.</p></section>
    <section className="grid">
      <article><small>01 / MARKET</small><h2>Choose a dataset</h2><p>Start with XAUUSD historical data imported from your MT5 CSV export.</p><button disabled>Import dataset · API scaffold ready</button></article>
      <article><small>02 / REPLAY</small><h2>Replay the market</h2><p>OHLC replay first. M1-based intrabar playback is planned next.</p><button disabled>Replay workspace · Coming next</button></article>
      <article><small>03 / LEARN</small><h2>Review decisions</h2><p>Annotations, virtual trades and performance journal will build on the replay engine.</p><button disabled>Practice journal · Coming next</button></article>
    </section>
    <footer>Starter interface · Trading Simulator v0.1.0</footer>
  </main>;
}

createRoot(document.getElementById('root')!).render(<React.StrictMode><App /></React.StrictMode>);
