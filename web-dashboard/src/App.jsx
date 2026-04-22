import React, { useState, useEffect } from 'react';
import Papa from 'papaparse';
import { 
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, 
  LineChart, Line, PieChart, Pie, Cell, Legend
} from 'recharts';
import { Activity, Users, AlertTriangle, Car } from 'lucide-react';
import './index.css'; // Make sure the path is correct

function App() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  // --- Simulator State ---
  const [simAge, setSimAge] = useState(25);
  const [simWeather, setSimWeather] = useState('Clear');

  // Load CSV data
  useEffect(() => {
    Papa.parse('/data/cleaned_accident_data.csv', {
      download: true,
      header: true,
      complete: (results) => {
        // Filter out empty rows
        const validData = results.data.filter(row => row['Accident Severity']);
        setData(validData);
        setLoading(false);
      },
      error: (error) => {
        console.error("Error loading data:", error);
        setLoading(false);
      }
    });
  }, []);

  if (loading) {
    return (
      <div className="loader">
        <div className="spinner"></div>
        <h2>Loading Data Engine...</h2>
      </div>
    );
  }

  // --- Compute KPIs ---
  const totalAccidents = data.length;
  
  const totalFatalities = data.reduce((acc, row) => {
    return acc + (parseInt(row['Number of Fatalities']) || 0);
  }, 0);
  
  const totalCasualties = data.reduce((acc, row) => {
    return acc + (parseInt(row['Number of Casualties']) || 0);
  }, 0);

  // --- Prepare Chart Data ---
  // 1. Accidents by City
  const cityCount = {};
  data.forEach(row => {
    const city = row['City Name'];
    if (city && city !== 'Unknown') {
      cityCount[city] = (cityCount[city] || 0) + 1;
    }
  });
  const cityData = Object.entries(cityCount)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 7)
    .map(([name, accidents]) => ({ name, accidents }));

  // 2. Fatalities Trend Over Years
  const yearCount = {};
  data.forEach(row => {
    const year = row['Year'];
    if (year) {
      yearCount[year] = (yearCount[year] || 0) + (parseInt(row['Number of Fatalities']) || 0);
    }
  });
  const yearData = Object.entries(yearCount)
    .sort((a, b) => a[0].localeCompare(b[0]))
    .map(([year, fatalities]) => ({ year, fatalities }));

  // 3. Vehicle Type Pie (Top 5)
  const vehicleCount = {};
  data.forEach(row => {
    const vType = row['Vehicle Type Involved'];
    if (vType) {
      vehicleCount[vType] = (vehicleCount[vType] || 0) + 1;
    }
  });
  const vData = Object.entries(vehicleCount)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 5)
    .map(([name, value]) => ({ name, value }));
  const COLORS = ['#3b82f6', '#14b8a6', '#f59e0b', '#ef4444', '#8b5cf6'];
  
  // Basic heuristic to simulate severity (higher score = more severe)
  const getSeverityPrediction = () => {
    let score = 0;
    if (simAge < 25 || simAge > 65) score += 2;
    if (simWeather === 'Rainy' || simWeather === 'Foggy') score += 3;
    
    if (score >= 4) return "HIGH RISK (Fatal/Serious)";
    if (score >= 2) return "MODERATE RISK";
    return "LOW RISK (Minor)";
  };

  return (
    <div className="dashboard-container">
      <header className="header">
        <div>
          <h1>Smart Transport Insights</h1>
          <p>Andhra Pradesh Real-Time Analytics Dashboard</p>
        </div>
      </header>

      {/* KPI Cards */}
      <div className="kpi-grid">
        <div className="glass-card kpi-item">
          <div className="kpi-icon"><Activity size={24} /></div>
          <div className="kpi-details">
            <h3>Total Accidents</h3>
            <div className="value">{totalAccidents.toLocaleString()}</div>
          </div>
        </div>
        <div className="glass-card kpi-item">
          <div className="kpi-icon" style={{color: 'var(--accent-red)', background: 'rgba(239,68,68,0.1)'}}><AlertTriangle size={24} /></div>
          <div className="kpi-details">
            <h3>Total Fatalities</h3>
            <div className="value">{totalFatalities.toLocaleString()}</div>
          </div>
        </div>
        <div className="glass-card kpi-item">
          <div className="kpi-icon" style={{color: 'var(--accent-teal)', background: 'rgba(20,184,166,0.1)'}}><Users size={24} /></div>
          <div className="kpi-details">
            <h3>Total Casualties</h3>
            <div className="value">{totalCasualties.toLocaleString()}</div>
          </div>
        </div>
      </div>

      {/* Main Charts Area */}
      <div className="charts-grid">
        {/* Bar Chart */}
        <div className="glass-card">
          <div className="chart-header">
            <h2>Accidents by City (Top 7)</h2>
          </div>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={cityData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                <XAxis dataKey="name" stroke="#94a3b8" tick={{fill: '#94a3b8'}} />
                <YAxis stroke="#94a3b8" tick={{fill: '#94a3b8'}} />
                <Tooltip 
                  contentStyle={{ backgroundColor: 'var(--bg-card)', borderColor: 'var(--border-color)' }}
                  itemStyle={{ color: '#fff' }}
                />
                <Bar dataKey="accidents" fill="var(--accent-blue)" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Line Chart */}
        <div className="glass-card">
          <div className="chart-header">
            <h2>Fatalities Trend Over Years</h2>
          </div>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={yearData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                <XAxis dataKey="year" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" />
                <Tooltip 
                  contentStyle={{ backgroundColor: 'var(--bg-card)', borderColor: 'var(--border-color)' }}
                />
                <Line type="monotone" dataKey="fatalities" stroke="var(--accent-red)" strokeWidth={3} dot={{r: 6}} activeDot={{r: 8}} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Pie Chart */}
        <div className="glass-card">
          <div className="chart-header">
            <h2>Top Vehicle Types Involved</h2>
          </div>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={vData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {vData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: 'var(--bg-card)' }} />
                <Legend verticalAlign="bottom" height={36} wrapperStyle={{ color: '#fff' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* ML Simulator Panel */}
        <div className="glass-card">
          <div className="chart-header">
            <h2>Predictive Severity Simulator</h2>
            <p style={{color: 'var(--text-muted)', fontSize: '0.9rem', marginTop: '4px'}}>
              Test our ML algorithm by adjusting variables below.
            </p>
          </div>
          <div className="simulation-panel">
            <div className="simulation-controls">
              <div className="control-group">
                <label>Driver Age</label>
                <input 
                  type="number" 
                  value={simAge} 
                  onChange={(e) => setSimAge(e.target.value)}
                  min="16" max="99"
                />
              </div>
              <div className="control-group">
                <label>Weather Condition</label>
                <select value={simWeather} onChange={(e) => setSimWeather(e.target.value)}>
                  <option value="Clear">Clear</option>
                  <option value="Rainy">Rainy</option>
                  <option value="Foggy">Foggy</option>
                </select>
              </div>
            </div>
            
            <div className="sim-result">
              <p style={{color: 'var(--text-muted)', fontSize: '0.875rem', marginBottom: '8px'}}>Predicted Expected Outcome</p>
              <h3>{getSeverityPrediction()}</h3>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
