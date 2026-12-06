import React, { useState } from "react";

export default function EvaluationDashboard() {
  const [cases, setCases] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const uniqueCases = [
    ...new Map(cases?.map((item) => [item.reference, item])).values(),
  ];
  const ratings = uniqueCases.flatMap(({ rating }) =>
    rating == null ? [] : [rating],
  );
  const corrected = uniqueCases.filter(
    ({ expected_intent }) => expected_intent != null,
  ).length;
  const resolved = uniqueCases.filter(
    ({ outcome }) => outcome === "resolved",
  ).length;
  const unresolved = uniqueCases.filter(
    ({ outcome }) => outcome === "unresolved",
  ).length;

  async function loadReport(event) {
    event.preventDefault();
    const token = new FormData(event.currentTarget).get("token").trim();
    if (!token || loading) return;
    setLoading(true);
    setError("");
    setCases(null);
    try {
      const response = await fetch("/api/demo/evaluation", {
        headers: { "X-Demo-Agent-Token": token },
        cache: "no-store",
        signal: AbortSignal.timeout(5000),
      });
      if (response.status === 403) {
        setError("The demo agent token was rejected.");
        return;
      }
      if (!response.ok) throw new Error("Report request failed");
      const report = await response.json();
      setCases(report.cases);
    } catch {
      setError(
        "Could not load the evaluation report. Check FastAPI and PostgreSQL.",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <section aria-labelledby="evaluation-heading">
      <h2 id="evaluation-heading">Case evaluation</h2>
      <form onSubmit={loadReport}>
        <label htmlFor="agent-token">Demo agent token</label>{" "}
        <input
          id="agent-token"
          name="token"
          type="password"
          autoComplete="off"
          required
        />{" "}
        <button disabled={loading} type="submit">
          {loading ? "Loading…" : "Load report"}
        </button>
      </form>
      {error && <p role="alert">{error}</p>}
      {cases?.length === 0 && <p role="status">No audited cases yet.</p>}
      {uniqueCases.length > 0 && (
        <section aria-labelledby="summary-heading">
          <h3 id="summary-heading">Summary of displayed cases</h3>
          <dl>
            <dt>Customer ratings</dt>
            <dd>
              {ratings.length} of {uniqueCases.length} cases rated
            </dd>
            <dt>Average customer rating</dt>
            <dd>
              {ratings.length
                ? `${(ratings.reduce((sum, rating) => sum + rating, 0) / ratings.length).toFixed(1)}/5`
                : "No ratings yet"}
            </dd>
            <dt>Supervisor corrections</dt>
            <dd>
              {corrected} of {uniqueCases.length} cases corrected
            </dd>
            <dt>Resolution outcomes</dt>
            <dd>
              {resolved} resolved, {unresolved} unresolved,{" "}
              {uniqueCases.length - resolved - unresolved} awaiting an outcome
            </dd>
          </dl>
        </section>
      )}
      {cases?.length > 0 && (
        <div style={{ overflowX: "auto" }}>
          <table cellPadding={8}>
            <caption>Latest audited cases</caption>
            <thead>
              <tr>
                {[
                  "Reference",
                  "Event",
                  "Time",
                  "Rating",
                  "Expected intent",
                  "Outcome",
                ].map((label) => (
                  <th key={label} scope="col">
                    {label}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {cases.map((item) => (
                <tr key={`${item.reference}:${item.event_type}`}>
                  <th scope="row">{item.reference}</th>
                  <td>{item.event_type.replaceAll("_", " ")}</td>
                  <td>{new Date(item.occurred_at).toLocaleString()}</td>
                  <td>{item.rating == null ? "—" : `${item.rating}/5`}</td>
                  <td>{item.expected_intent ?? "—"}</td>
                  <td>{item.outcome ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
