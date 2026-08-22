# EduVerse

An Academic & Career Ecosystem.

## Local Development (Windows)

1. Make sure you have Python 3.12+ installed.
2. Run the `run.bat` script to automatically setup the environment, install dependencies, and start the application.
3. Open your browser and go to `http://localhost:8000`.

## Production Deployment (Docker)

To deploy this application on a server (e.g., AWS, VPS, Render), we recommend using Docker and Docker Compose.

### Prerequisites
- Install [Docker](https://docs.docker.com/get-docker/)
- Install [Docker Compose](https://docs.docker.com/compose/install/)

### Build and Run

1. Clone this repository to your production server.
2. Run the following command in the project root:
   ```bash
   docker-compose up -d --build
   ```
3. The server will start in detached mode and will be accessible at `http://YOUR_SERVER_IP:8000`.
4. To view logs:
   ```bash
   docker-compose logs -f
   ```
5. To stop the server:
   ```bash
   docker-compose down
   ```

### Database
In Docker, the application uses a SQLite database mounted to `./data` on your host machine to ensure your data persists across container restarts.

## Automated Testing

To run the automated test suite:
1. Ensure dependencies are installed.
2. Run `pytest`:
   ```bash
   set PYTHONPATH=.
   pytest backend/tests
   ```
