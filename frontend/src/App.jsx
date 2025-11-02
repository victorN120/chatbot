import { useState } from 'react';
import Results from './components/Results';
import './App.css';

function App() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);

  const sampleQuestions = [
    'Show all customers from Mumbai',
    'List all male customers',
    'Show customers whose age is above 30',
    'How many female customers are there?'
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!query.trim()) {
      alert('Please enter a question');
      return;
    }

    setLoading(true);
    setError(null);
    setData(null);

    try {
      const response = await fetch('/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: query.trim() })
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.detail || 'Error occurred');
      }

      setData(result);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const fillQuery = (text) => {
    setQuery(text);
  };

  return (
    <div className="container">
      <h1>Customer Database Chatbot</h1>
      <p className="subtitle">Ask questions about customers in natural language</p>

      <div className="sample-questions">
        <h3>Sample Questions:</h3>
        <div className="question-buttons">
          {sampleQuestions.map((question, index) => (
            <button
              key={index}
              className="sample-btn"
              onClick={() => fillQuery(question)}
            >
              {question}
            </button>
          ))}
        </div>
      </div>

      <form onSubmit={handleSubmit} className="query-form">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask a question about customers..."
          className="query-input"
        />
        <button type="submit" className="submit-btn" disabled={loading}>
          {loading ? 'Processing...' : 'Ask Question'}
        </button>
      </form>

      {loading && <div className="loading">Processing your question...</div>}

      {error && (
        <div className="error">
          <strong>Error:</strong> {error}
        </div>
      )}

      {data && <Results data={data} />}
    </div>
  );
}

export default App;
