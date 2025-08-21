# Dota 2 MMR Predictor - Project Structure

```
Dota_mmr_prediction/
├── README.md                 # Main project documentation
├── setup.md                  # Detailed setup instructions
├── PROJECT_STRUCTURE.md      # This file - project structure overview
├── requirements.txt          # Python backend dependencies
├── env.example              # Environment variables template
├── start.py                 # Automated startup script
│
├── backend/                 # Python Flask backend
│   ├── app.py              # Main Flask application
│   ├── venv/               # Python virtual environment (created during setup)
│   └── .env                # Environment variables (created from env.example)
│
├── frontend/                # React TypeScript frontend
│   ├── package.json        # Node.js dependencies and scripts
│   ├── public/             # Static assets
│   │   └── index.html      # Main HTML template
│   ├── src/                # React source code
│   │   ├── index.tsx       # React entry point
│   │   ├── index.css       # Global styles
│   │   ├── App.tsx         # Main App component
│   │   └── App.css         # App-specific styles
│   └── node_modules/       # Node.js dependencies (created during setup)
│
└── .git/                   # Git version control
```

## Key Components

### Backend (`backend/`)
- **Flask API Server**: Handles Steam profile lookup and MMR prediction
- **Dota2MMRPredictor Class**: Core prediction algorithm implementation
- **API Endpoints**:
  - `/api/predict-mmr` (POST): Main prediction endpoint
  - `/api/health` (GET): Health check endpoint

### Frontend (`frontend/`)
- **React Application**: Modern, responsive web interface
- **Dota 2 Themed UI**: Custom styling with Dota 2 colors and animations
- **Components**:
  - Search form for Steam nickname input
  - MMR prediction display with confidence levels
  - Performance statistics breakdown
  - Error handling and loading states

### Core Features

#### MMR Prediction Algorithm
1. **Steam Profile Lookup**: Resolves Steam nickname to Steam ID
2. **Match Data Collection**: Fetches recent matches from OpenDota API
3. **Statistics Calculation**: Analyzes performance metrics
4. **MMR Prediction**: Uses weighted algorithm to predict future MMR
5. **Confidence Assessment**: Evaluates prediction reliability

#### Key Statistics Analyzed
- **Win Rate**: Overall and recent performance
- **KDA Ratio**: Kill/Death/Assist efficiency
- **GPM/XPM**: Gold and experience per minute
- **Support Actions**: Warding and dewarding
- **Performance Trends**: Recent vs. overall performance

#### UI/UX Features
- **Responsive Design**: Works on desktop and mobile
- **Dota 2 Theme**: Authentic game styling
- **Smooth Animations**: Framer Motion powered transitions
- **Real-time Feedback**: Loading states and error handling
- **Performance Visualization**: Clear breakdown of prediction factors

## Technology Stack

### Backend
- **Python 3.8+**: Core programming language
- **Flask**: Web framework for API
- **Requests**: HTTP client for API calls
- **Pandas/NumPy**: Data processing and analysis
- **Scikit-learn**: Machine learning utilities (for future enhancements)

### Frontend
- **React 18**: UI framework
- **TypeScript**: Type-safe JavaScript
- **Framer Motion**: Animation library
- **React Icons**: Icon library
- **Axios**: HTTP client for API communication

### APIs
- **Steam Web API**: Profile information and Steam ID resolution
- **OpenDota API**: Dota 2 match statistics and player data

## Development Workflow

### Setup Process
1. Clone repository
2. Install Python dependencies (`pip install -r requirements.txt`)
3. Install Node.js dependencies (`npm install` in frontend/)
4. Configure API keys in `.env` file
5. Run startup script (`python start.py`)

### Development Commands
```bash
# Backend development
cd backend
python app.py

# Frontend development
cd frontend
npm start

# Automated startup (both servers)
python start.py
```

### Production Deployment
- **Backend**: Deploy with Gunicorn + Nginx
- **Frontend**: Build with `npm run build` and serve static files
- **Environment**: Configure production API keys and settings

## Future Enhancements

### Planned Features
- **Hero Analysis**: Performance by specific heroes
- **Role Prediction**: Carry/Support/Mid specialization
- **Historical Tracking**: MMR progression over time
- **Team Analysis**: Performance in different team compositions
- **Advanced ML**: More sophisticated prediction models
- **Performance Charts**: Visual trend analysis
- **Improvement Tips**: Personalized recommendations

### Technical Improvements
- **Caching**: Redis for API response caching
- **Database**: PostgreSQL for user data storage
- **Authentication**: User accounts and prediction history
- **Rate Limiting**: API usage management
- **Monitoring**: Application performance tracking
- **Testing**: Unit and integration tests

## Contributing

### Development Guidelines
1. Follow Python PEP 8 style guide for backend
2. Use TypeScript strict mode for frontend
3. Add comprehensive error handling
4. Include docstrings for all functions
5. Test thoroughly before submitting PR

### Code Organization
- **Backend**: Modular class-based structure
- **Frontend**: Component-based architecture
- **Styling**: CSS custom properties for theming
- **API**: RESTful endpoint design

## Security Considerations

### API Security
- **Rate Limiting**: Prevent API abuse
- **Input Validation**: Sanitize all user inputs
- **Error Handling**: Don't expose sensitive information
- **CORS**: Configure for production domains

### Data Privacy
- **No Data Storage**: Currently doesn't store user data
- **API Key Security**: Keep keys in environment variables
- **Public Data Only**: Only accesses publicly available match data

## Performance Optimization

### Backend
- **Caching**: Cache API responses to reduce external calls
- **Async Processing**: Handle multiple requests efficiently
- **Connection Pooling**: Optimize database connections (future)

### Frontend
- **Code Splitting**: Lazy load components
- **Image Optimization**: Compress and optimize assets
- **Bundle Analysis**: Monitor bundle size
- **CDN**: Use CDN for static assets (production)

## Monitoring and Maintenance

### Health Checks
- **API Endpoints**: `/api/health` for backend status
- **Error Logging**: Comprehensive error tracking
- **Performance Metrics**: Response time monitoring
- **API Limits**: Track usage against rate limits

### Updates
- **Dependencies**: Regular security updates
- **API Changes**: Monitor Steam/OpenDota API changes
- **Algorithm Improvements**: Continuous model refinement
- **User Feedback**: Incorporate user suggestions
