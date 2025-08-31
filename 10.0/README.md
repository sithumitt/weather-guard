# WeatherGuard Harvest

A Flask-based weather forecasting application designed for farmers in Sri Lanka, specifically focused on the Anuradhapura region.

## Features

- **Real-time Weather Data**: Get current weather conditions and 7-day forecasts for 12 Sri Lankan cities
- **User Authentication**: Secure user registration, login, and profile management
- **Agricultural Focus**: Tailored for farming communities with location-specific weather data
- **Responsive Design**: Mobile-friendly interface with modern UI/UX
- **Weather API Integration**: Uses Open-Meteo API for accurate weather data

## Supported Cities

- Anuradhapura, Mihintale, Kekirawa, Medawachchiya
- Habarana, Eppawala, Galenbindunuwewa, Galnewa
- Horowupotana, Kahatagasdigiliya, Bulnewa, Ganewalpola

## Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://localhost:5000`

## Testing

Run the test script to verify everything is working:
```bash
python test_app.py
```

## Troubleshooting

### Database Schema Issues

If you encounter errors like `no such column: user.profile_picture`, the database schema is out of sync with the current models.

**Quick Fix:**
```bash
python fix_database.py
```

**Manual Fix:**
1. Delete the database file: `instance/users.db`
2. Restart the application: `python app.py`

**Advanced Migration:**
```bash
python migrate_db.py
```

## Recent Fixes Applied

### 1. **Missing Template Filters**
- Added `weather_code_to_text` filter to convert weather codes to human-readable text
- Added `datetime_format` filter to format dates properly

### 2. **Missing Template Functions**
- Made `weather_code_to_icon` function available in templates
- Fixed template syntax errors

### 3. **File Organization**
- Moved `requirements.txt` from `templates/` to root directory
- Added missing `pytz` dependency

### 4. **Error Handling**
- Added try-catch blocks for database operations
- Improved error handling for weather API calls
- Added 500 error handler

### 5. **CSS Styling**
- Added missing user menu styling
- Added search section styling
- Replaced missing weather icon images with emoji-based icons
- Fixed footer formatting across all templates

### 6. **Template Improvements**
- Added flash message display to index page
- Fixed weather search functionality
- Updated all footers to use consistent branding
- Removed duplicate macro definitions

### 7. **Database Safety**
- Added database rollback on errors
- Improved user loader error handling

## Project Structure

```
WeatherGuard Harvest/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── test_app.py           # Test script
├── README.md             # This file
├── instance/
│   └── users.db         # SQLite database
├── static/
│   ├── style.css        # Main stylesheet
│   └── images/
│       └── background.jpg
└── templates/
    ├── index.html        # Home page
    ├── weather.html      # Weather forecast page
    ├── login.html        # Login page
    ├── signup.html       # Registration page
    ├── profile.html      # User profile
    ├── settings.html     # User settings
    ├── support.html      # Support page
    └── 404.html         # Error page
```

## API Integration

The application integrates with the Open-Meteo API to provide:
- Current weather conditions (temperature, humidity, wind, precipitation)
- 7-day weather forecasts
- Weather code mapping to user-friendly descriptions

## Security Features

- Password hashing using PBKDF2 with SHA256
- CSRF protection with Flask-WTF
- User session management with Flask-Login
- Input validation and sanitization

## Browser Compatibility

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Mobile-responsive design
- Progressive enhancement approach

## Development

The application runs in debug mode by default. For production:
1. Set `SECRET_KEY` environment variable
2. Disable debug mode
3. Use a production WSGI server
4. Configure proper logging

## License

© 2024 WeatherGuard Harvest. All rights reserved.
