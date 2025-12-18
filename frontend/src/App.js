import React, { useState, useEffect } from 'react';
import { 
  Cloud, 
  Sun, 
  CloudRain, 
  Wind, 
  Droplets, 
  Search, 
  MapPin, 
  Loader2,
  CloudLightning,
  CloudSnow,
  ThermometerSun
} from 'lucide-react';
import './App.css';

function App() {
  const [message, setMessage] = useState('');
  const [response, setResponse] = useState('');
  const [weatherData, setWeatherData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [currentTime, setCurrentTime] = useState(new Date());

  // Update time every minute
  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 60000);
    return () => clearInterval(timer);
  }, []);

  const parseWeatherData = (text) => {
    if (!text) return null;

    // Regex to extract data from the specific tool output format
    const tempMatch = text.match(/Temperature:\s*([\d.]+)/i);
    const conditionMatch = text.match(/Condition:\s*([^\n]+)/i);
    const humidityMatch = text.match(/Humidity:\s*(\d+)/i);
    const windMatch = text.match(/Wind Speed:\s*([\d.]+)/i);
    const cityMatch = text.match(/Current weather in\s+([^,:]+)/i);
    const feelsLikeMatch = text.match(/feels like\s*([\d.]+)/i);

    // If we have at least temp and condition, treat it as structured weather data
    if (tempMatch && conditionMatch) {
      return {
        temp: Math.round(parseFloat(tempMatch[1])),
        condition: conditionMatch[1].trim(),
        humidity: humidityMatch ? humidityMatch[1] : '--',
        wind: windMatch ? windMatch[1] : '--',
        city: cityMatch ? cityMatch[1].trim() : 'Unknown Location',
        feelsLike: feelsLikeMatch ? Math.round(parseFloat(feelsLikeMatch[1])) : null,
        isStructured: true
      };
    }
    
    return { isStructured: false, text };
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!message.trim()) return;

    setLoading(true);
    setError('');
    setResponse('');
    setWeatherData(null);

    try {
      const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';
      const res = await fetch(`${apiUrl}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.detail || 'Failed to get response');
      }

      if (data.error) {
        setError(data.error);
      } else {
        setResponse(data.response);
        setWeatherData(parseWeatherData(data.response));
      }
    } catch (err) {
      setError(err.message || 'An error occurred. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const getWeatherIcon = (condition) => {
    if (!condition) return <Sun className="weather-icon-large" />;
    const c = condition.toLowerCase();
    
    if (c.includes('rain') || c.includes('drizzle')) return <CloudRain className="weather-icon-large" />;
    if (c.includes('cloud')) return <Cloud className="weather-icon-large" />;
    if (c.includes('snow')) return <CloudSnow className="weather-icon-large" />;
    if (c.includes('storm') || c.includes('thunder')) return <CloudLightning className="weather-icon-large" />;
    if (c.includes('haze') || c.includes('mist') || c.includes('fog')) return <Wind className="weather-icon-large" />;
    return <Sun className="weather-icon-large" />;
  };

  const formatDate = (date) => {
    return date.toLocaleDateString('en-US', { 
      weekday: 'long', 
      year: 'numeric', 
      month: 'long', 
      day: 'numeric' 
    });
  };

  return (
    <div className="App">
      <div className="main-container">
        <header className="app-header">
          <div className="logo">
            <ThermometerSun size={28} />
            <h1>WeatherChat AI</h1>
          </div>
          <div className="date-display">
            {formatDate(currentTime)}
          </div>
        </header>

        <div className="content-wrapper">
          <div className="search-section">
            <h2 className="greeting">
              Hello! <br/>
              <span className="subtitle">Ask me about the weather anywhere.</span>
            </h2>
            
            <form onSubmit={handleSubmit} className="search-form">
              <div className="input-wrapper">
                <Search className="search-icon" size={20} />
                <input
                  type="text"
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  placeholder="Where do you want to check? (e.g., Pune, London)"
                  disabled={loading}
                />
              </div>
              <button 
                type="submit" 
                disabled={loading || !message.trim()}
                className="submit-btn"
              >
                {loading ? <Loader2 className="animate-spin" size={20} /> : 'Check'}
              </button>
            </form>
          </div>

          <div className="results-section">
            {error && (
              <div className="card error-card">
                <p>{error}</p>
              </div>
            )}

            {weatherData && weatherData.isStructured && (
              <div className="weather-card animate-slide-up">
                <div className="weather-header">
                  <div className="location-info">
                    <MapPin size={20} />
                    <h3>{weatherData.city}</h3>
                  </div>
                  <span className="current-time">
                    {currentTime.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </span>
                </div>

                <div className="weather-main">
                  <div className="weather-icon-container">
                    {getWeatherIcon(weatherData.condition)}
                  </div>
                  <div className="temperature-container">
                    <span className="temperature">{weatherData.temp}°</span>
                    <span className="condition">{weatherData.condition}</span>
                  </div>
                </div>

                <div className="weather-details">
                  <div className="detail-item">
                    <Droplets size={18} />
                    <span className="detail-label">Humidity</span>
                    <span className="detail-value">{weatherData.humidity}%</span>
                  </div>
                  <div className="detail-item">
                    <Wind size={18} />
                    <span className="detail-label">Wind</span>
                    <span className="detail-value">{weatherData.wind} m/s</span>
                  </div>
                  {weatherData.feelsLike && (
                    <div className="detail-item">
                      <ThermometerSun size={18} />
                      <span className="detail-label">Feels Like</span>
                      <span className="detail-value">{weatherData.feelsLike}°</span>
                    </div>
                  )}
                </div>
              </div>
            )}

            {weatherData && !weatherData.isStructured && (
              <div className="card message-card animate-slide-up">
                <p>{weatherData.text}</p>
              </div>
            )}
            
            {!weatherData && !loading && !error && (
              <div className="empty-state">
                <Cloud size={48} className="empty-icon" />
                <p>Enter a city name to see the magic happen</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;

