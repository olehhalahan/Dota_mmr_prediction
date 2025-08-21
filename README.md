# Dota 2 MMR Prediction Website

## Overview
This website predicts a player's future MMR (Matchmaking Rating) in Dota 2 based on their current statistics and performance metrics.

## How MMR Works in Dota 2

### MMR System Basics
- **MMR (Matchmaking Rating)**: A numerical value that represents a player's skill level
- **Two Types**: Solo MMR and Party MMR (separate ratings)
- **Calibration**: New accounts play 10 calibration matches to establish initial MMR
- **Range**: Typically 0-8000+ MMR, with most players between 1000-4000

### MMR Calculation Factors
1. **Win/Loss Record**: Primary factor - winning increases MMR, losing decreases it
2. **Performance Metrics**:
   - KDA (Kills/Deaths/Assists ratio)
   - GPM (Gold Per Minute)
   - XPM (Experience Per Minute)
   - Hero Damage
   - Tower Damage
   - Support Actions (wards, courier usage)
3. **Match Quality**:
   - Average MMR of both teams
   - Expected win probability
   - Performance relative to team average
4. **Recent Performance**: Recent matches weighted more heavily than older ones

### Key Statistics for Prediction
- **Win Rate**: Overall and recent win percentage
- **Hero Performance**: Win rate with specific heroes
- **Role Performance**: Performance in different roles (carry, support, etc.)
- **Game Impact Metrics**: Damage, healing, vision score
- **Consistency**: Standard deviation of performance metrics
- **Trend Analysis**: Recent performance trajectory

## Technical Implementation

### Data Sources
- **Steam Web API**: Basic profile information
- **OpenDota API**: Detailed Dota 2 match statistics
- **Stratz API**: Additional performance metrics

### Prediction Algorithm
1. **Data Collection**: Fetch player's recent matches (last 100-200 games)
2. **Feature Extraction**: Calculate relevant statistics from match data
3. **Trend Analysis**: Identify performance patterns and trajectory
4. **MMR Estimation**: Use statistical models to predict future MMR
5. **Confidence Intervals**: Provide prediction ranges with confidence levels

### Features
- Steam profile lookup by nickname
- Detailed match history analysis
- Performance trend visualization
- MMR prediction with confidence intervals
- Hero and role-specific insights
- Improvement recommendations

## Project Structure
```
Dota_mmr_prediction/
├── frontend/          # React-based UI
├── backend/           # Python Flask API
├── models/            # ML prediction models
├── data/              # Data processing scripts
└── docs/              # Documentation
```

## Technologies Used
- **Frontend**: React, TypeScript, Tailwind CSS
- **Backend**: Python Flask, SQLAlchemy
- **Data Processing**: Pandas, NumPy
- **ML Models**: Scikit-learn, XGBoost
- **APIs**: Steam Web API, OpenDota API, Stratz API
