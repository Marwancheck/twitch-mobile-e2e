# Twitch Mobile E2E Test

This project contains an automated test using:

- Python
- Pytest
- Selenium
- Chrome Mobile Emulation

 # Test Scenario

1. Open Twitch
2. Accept cookies
3. Click search field
4. Search for "StarCraft II"
5. Scroll down twice
6. Open a streamer
7. Wait for page load
8. Take screenshot

# How to Run

```bash
pip install -r requirements.txt
pytest