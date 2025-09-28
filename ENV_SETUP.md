# Elevation Data Persistence and API Key Setup

## Configuration

### API Key Setup
1. Get a Google Elevation API key from: https://console.cloud.google.com/apis/credentials
2. Edit the `.env` file and replace `YOUR_API_KEY_HERE` with your actual API key:
   ```
   GOOGLE_ELEVATION_API_KEY=your_actual_api_key_here
   ```
3. Save the `.env` file

### First-time Data Fetch
After setting up your API key, run the main script once to fetch and cache the real elevation data:
```bash
python main.py
```

This will:
- Fetch real elevation data for coordinates 35.706667, 128.459361 (Daegu, South Korea)
- Save the data locally in a pickle file: `elevation_data_35.706667_128.459361.pkl`
- Use this cached data for all future runs

### Subsequent Runs
After the first run with your API key:
- The system will use the locally cached elevation data
- No more API calls are needed
- The application will run faster with persistent data

## Files

- `.env`: Contains your API key (keep this secure and don't commit to version control)
- `elevation_data_35.706667_128.459361.pkl`: Cached elevation data file
- `elevation_persistence.py`: Handles saving and loading cached data
- `elevation_integrator.py`: Handles real elevation data fetching and processing
- `main.py`: Main application that uses the cached data

## Notes

- The system will continue to work even if you remove your API key from the .env file after the first run
- The cached data will persist until you manually delete the .pkl file
- To update the cached data with a new API call, simply delete the .pkl file and run with a valid API key