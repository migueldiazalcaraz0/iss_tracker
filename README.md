# ISS Overhead Notifier

Sends me an email when the International Space Station is passing over my location at night so I can go outside and spot it.

## How it works

- Pulls the ISS's current position from the Open Notify API
- Checks if it's within ~5 degrees of my coordinates
- Uses the Sunrise-Sunset API to confirm it's actually dark out
- If both conditions are met, fires off an email to myself

## Setup

1. Clone the repo
2. Create a `.env` file with your Gmail app password:
   ```
   PASSWORD="your app password here"
   ```
3. Update `MY_LAT` and `MY_LONG` in `main.py` to your location
4. Install dependencies:
   ```
   pip install requests
   ```
5. Run it:
   ```
   python main.py
   ```

## Notes

- Uses Gmail SMTP, so you need an [app password](https://support.google.com/accounts/answer/185833) (not your regular Gmail password)
- Run it on a loop (cron job, etc.) to actually catch the ISS in real time
