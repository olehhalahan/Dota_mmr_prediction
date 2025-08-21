# Dota 2 MMR Predictor - Setup Guide

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn package manager

## API Keys Required

### 1. Steam Web API Key
1. Go to https://steamcommunity.com/dev/apikey
2. Sign in with your Steam account
3. Accept the terms and enter a domain name (can be localhost for development)
4. Copy your API key

### 2. OpenDota API Key (Optional but Recommended)
1. Go to https://docs.opendota.com/
2. Register for an account
3. Generate an API key for higher rate limits

## Installation Steps

### 1. Clone and Setup Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r ../requirements.txt

# Create .env file
cp ../env.example .env

# Edit .env file with your API keys
# STEAM_API_KEY=your_actual_steam_api_key
# OPENDOTA_API_KEY=your_actual_opendota_api_key
```

### 2. Setup Frontend

```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install
```

### 3. Run the Application

#### Start Backend Server
```bash
# From backend directory
python app.py
```
The backend will run on http://localhost:5000

#### Start Frontend Development Server
```bash
# From frontend directory
npm start
```
The frontend will run on http://localhost:3000

## How It Works

### MMR Prediction Algorithm

The prediction system analyzes several key factors:

1. **Win Rate (40% weight)**
   - Overall win percentage
   - Recent win rate (last 20 matches)
   - Win rate trend

2. **Performance Metrics (35% weight)**
   - KDA ratio (Kills + Assists / Deaths)
   - GPM (Gold Per Minute)
   - XPM (Experience Per Minute)
   - Hero damage and tower damage

3. **Support Actions (15% weight)**
   - Wards placed
   - Wards dewarded
   - Support actions bonus

4. **Consistency (10% weight)**
   - Performance variance
   - Match count reliability

### Data Sources

- **Steam Web API**: Basic profile information and Steam ID resolution
- **OpenDota API**: Detailed match statistics and player performance data

### Prediction Accuracy

The system provides:
- **Predicted MMR**: Estimated future MMR based on current performance
- **Confidence Level**: How reliable the prediction is (based on match count and consistency)
- **Impact Factors**: Breakdown of what contributed to the prediction

## Features

### Current Features
- Steam nickname lookup
- MMR prediction with confidence intervals
- Detailed performance statistics
- Impact factor breakdown
- Responsive Dota 2 themed UI
- Real-time data from OpenDota API

### Planned Features
- Hero-specific performance analysis
- Role-based predictions (carry, support, etc.)
- Historical MMR tracking
- Performance trend visualization
- Improvement recommendations
- Team composition analysis

## Troubleshooting

### Common Issues

1. **"Steam profile not found"**
   - Ensure the Steam nickname is correct
   - Check if the profile is public
   - Verify Steam API key is valid

2. **"No match data found"**
   - Player might not have recent public matches
   - Check if Dota 2 profile is public
   - Verify OpenDota API key

3. **API Rate Limits**
   - Get an OpenDota API key for higher limits
   - Wait between requests
   - Check API status

### Performance Tips

- Use OpenDota API key for better performance
- Cache results for frequently searched players
- Implement rate limiting for production use

## Production Deployment

### Backend (Python Flask)
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend (React)
```bash
# Build for production
npm run build

# Serve with nginx or similar
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Not affiliated with Valve Corporation.
