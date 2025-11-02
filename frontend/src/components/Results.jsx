function Results({ data }) {
  const { sql_query, results, count } = data;

  return (
    <div className="results">
      <div className="sql-section">
        <h3>Generated SQL:</h3>
        <pre className="sql-query">{sql_query}</pre>
        <p className="count">{count} records found</p>
      </div>

      <div className="table-section">
        {results.length > 0 ? (
          <table className="results-table">
            <thead>
              <tr>
                {Object.keys(results[0]).map((key) => (
                  <th key={key}>{key.toUpperCase()}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {results.map((row, index) => (
                <tr key={index}>
                  {Object.values(row).map((value, i) => (
                    <td key={i}>{value}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p className="no-results">No results found</p>
        )}
      </div>
    </div>
  );
}

export default Results;
