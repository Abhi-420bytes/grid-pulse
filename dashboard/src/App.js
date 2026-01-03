import React, { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  CartesianGrid,
  LineChart,
  Line,
  ResponsiveContainer,
} from "recharts";

export default function App() {
  const [nodes, setNodes] = useState([]);
  const [error, setError] = useState(null);

  // 🔹 Backend Flask API URL (make sure your backend is running on this port)
  const backendURL = "http://127.0.0.1:55809"; // change if Flask runs elsewhere

  // 🔄 Fetch data from Flask backend every 5 seconds
  useEffect(() => {
    const fetchNodes = async () => {
      try {
        const res = await fetch(`${backendURL}/nodes`);
        if (!res.ok) throw new Error("Backend not reachable");
        const data = await res.json();
        setNodes(data);
        setError(null);
      } catch (err) {
        console.error("❌ Error fetching nodes:", err);
        setError("⚠️ Unable to connect to backend. Make sure Flask is running.");
      }
    };

    fetchNodes();
    const interval = setInterval(fetchNodes, 5000);
    return () => clearInterval(interval);
  }, [backendURL]);

  return (
    <div className="container mt-5">
      <h1 className="text-center text-success mb-4">
        🌿 Green-Aware Cloud Energy Scheduler
      </h1>

      {/* Error Alert */}
      {error && (
        <div className="alert alert-danger text-center fw-bold">
          {error}
        </div>
      )}

      {/* Node Statistics Section */}
      <div className="card shadow mb-5">
        <div className="card-header bg-success text-white fw-bold">
          ⚡ Real-Time Datacenter Energy Statistics
        </div>
        <div className="card-body">
          {nodes.length === 0 ? (
            <p className="text-center text-muted">Fetching energy data...</p>
          ) : (
            <ResponsiveContainer width="100%" height={350}>
              <BarChart data={nodes} margin={{ top: 20, right: 30, left: 20, bottom: 20 }}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="node" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="solar" fill="#ffb300" name="Solar Energy (W)" />
                <Bar dataKey="wind" fill="#00acc1" name="Wind Energy (W)" />
                <Bar dataKey="battery" fill="#4caf50" name="Battery (%)" />
                <Bar dataKey="assigned" fill="#ef5350" name="Assigned Energy (W)" />
              </BarChart>
            </ResponsiveContainer>
          )}
        </div>
      </div>

      {/* Energy Assignment Trend Section */}
      <div className="card shadow">
        <div className="card-header bg-info text-white fw-bold">
          📈 Energy Assignment Optimization
        </div>
        <div className="card-body">
          {nodes.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={nodes} margin={{ top: 20, right: 30, left: 20, bottom: 20 }}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="node" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="load"
                  stroke="#8e24aa"
                  name="Load Demand (W)"
                  strokeWidth={2}
                />
                <Line
                  type="monotone"
                  dataKey="assigned"
                  stroke="#43a047"
                  name="Assigned Energy (W)"
                  strokeWidth={2}
                />
              </LineChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-center text-muted">Waiting for data updates...</p>
          )}
        </div>
      </div>

      {/* Footer */}
      <footer className="text-center mt-5 text-muted">
        <small>
          Designed to simulate real-world cloud datacenter energy optimization
          using green energy sources 🌞💨🔋
        </small>
      </footer>
    </div>
  );
}


