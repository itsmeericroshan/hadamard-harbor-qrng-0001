# User guide

1. Run `setup.bat` once to create the project virtual environment and install dependencies.
2. Run `start.bat` to launch the dashboard.
3. Open `http://localhost:8501` in a browser.
4. Choose a shot count from 1 to 100,000.
5. Optionally enter a simulator seed from 0 to 4,294,967,295, or leave it blank.
6. Select **Generate bitstream**.
7. Review the bitstream, integer preview, circuit, counts, probabilities, and entropy.
8. Use the Downloads tab to export CSV or JSON.
9. Run `test.bat` to execute the automated tests.
10. Press Ctrl+C in the Streamlit terminal to stop the application.

The application stores run history only in the current Streamlit session. It does not silently upload generated results.

## Publish to GitHub

Create an empty GitHub repository, then run `publish_github.bat` and paste its HTTPS URL. The script stages the project, makes the initial commit, and pushes the `main` branch. If Git needs an author identity, configure `git config --global user.name` and `git config --global user.email`, then rerun the script.
