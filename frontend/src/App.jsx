import React, { useState } from 'react';
import './App.css';

function App() {
  const [a, setA] = useState('');
  const [b, setB] = useState('');
  const [c, setC] = useState('');
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleCalculate = async (e) => {
    e.preventDefault();
    setError('');
    setResult(null);

    // Conversion en entiers pour respecter la vérification backend
    const valA = parseInt(a, 10);
    const valB = parseInt(b, 10);
    const valC = parseInt(c, 10);

    if (isNaN(valA) || isNaN(valB) || isNaN(valC)) {
      setError(
        'Veuillez saisir des nombres entiers valides pour a, b et c.'
      );
      return;
    }

    try {
      // Appel de l'API Flask de Fidelia sur /api/calculer
      const response = await fetch('http://127.0.0.1:5000/api/calculer', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          a: valA,
          b: valB,
          c: valC,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        // Affiche l'erreur retournée par Flask
        // (ex: "Le coefficient a doit être différent de 0.")
        setError(data.error || 'Une erreur est survenue.');
      } else {
        setResult(data);
      }
    } catch (err) {
      setError(
        "Impossible de contacter l'API Flask. Vérifiez qu'elle tourne bien sur le port 5000."
      );
    }
  };

  return (
    <div className="container">
      <h1>Calculatrice du Second Degré</h1>
      <p className="subtitle">Résolution de ax² + bx + c = 0</p>

      <form onSubmit={handleCalculate} className="form-card">
        <div className="input-group">
          <label>a =</label>
          <input
            type="number"
            value={a}
            onChange={(e) => setA(e.target.value)}
            placeholder="Ex: 1"
            step="1"
            required
          />
        </div>

        <div className="input-group">
          <label>b =</label>
          <input
            type="number"
            value={b}
            onChange={(e) => setB(e.target.value)}
            placeholder="Ex: -3"
            step="1"
            required
          />
        </div>

        <div className="input-group">
          <label>c =</label>
          <input
            type="number"
            value={c}
            onChange={(e) => setC(e.target.value)}
            placeholder="Ex: 2"
            step="1"
            required
          />
        </div>

        <button type="submit" className="btn-submit">
          Calculer
        </button>
      </form>

      {error && <div className="alert-error">{error}</div>}

      {result && (
        <div className="result-card">
          <h3>Résultat :</h3>

          <p className="message-status">
            <strong>{result.message}</strong>
          </p>

          <p>
            <strong>Discriminant (Δ) :</strong> {result.delta}
          </p>

          {result.solutions.length === 2 && (
            <div className="solutions-list">
              <p>x₁ = {result.solutions[0]}</p>
              <p>x₂ = {result.solutions[1]}</p>
            </div>
          )}

          {result.solutions.length === 1 && (
            <div className="solutions-list">
              <p>x = {result.solutions[0]}</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default App;