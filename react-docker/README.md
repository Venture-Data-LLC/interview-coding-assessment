# Coding Problem: React Application & Docker Containerization

## Background & Goal

At our company, we build modular front-end interfaces using **React** and package our services using **Docker** containers.

This assessment evaluates your ability to build a client-side application using modern React paradigms (functional components and hooks) and package it into a containerized build that can be pulled and run anywhere.

---

## Task Requirements

### Part 1: Modern React Web Application

Build an interactive web application using **React** (standard toolings such as Vite, Next.js, or Create React App, using TypeScript or JavaScript).

> 💡 **Tech Stack Note:**  
> In our internal projects, we primarily use **TypeScript**, **pnpm**, and [**Vite+**](https://viteplus.dev) (`vp create`).  
> Feel free to use **TypeScript**, **pnpm**, or **Vite+** for this problem if you would like to showcase experience with our stack! However, standard JavaScript, `npm`/`yarn`, and standard Vite/React bootstrappers are completely acceptable.

- **App Option A (Recommended): Tic-Tac-Toe Game**
  - Build a functional 3x3 Tic-Tac-Toe game.
  - You are welcome to follow the official [React Tic-Tac-Toe Tutorial](https://react.dev/learn/tutorial-tic-tac-toe) as a starting guide!
  - **Requirements:**
    - Alternating player turns (`X` and `O`).
    - Display game status (e.g., current player's turn, winner notification, or a draw).
    - Functional reset/restart button to clear the board.

- **App Option B: Interactive Dashboard / Simple UI**
  - If you prefer not to build Tic-Tac-Toe, you may build a small interactive dashboard app (e.g., a filterable item list, a dynamic counter/timer, or a form with dynamic field validation).

- **Code Guidelines:**
  - Must use modern React practices: **Functional Components** and **React Hooks** (`useState`, `useEffect`, etc.).
  - Avoid legacy class-based components.

---

### Part 2: Containerization with Docker

Once your React application is built, package it so it can run inside a Docker container.

1. **`Dockerfile` Setup:**
   - Create a `Dockerfile` in this folder (`react-docker/`) that builds the React project and serves the static build output (e.g., using `nginx`, `serve`, or a simple HTTP server).
2. **Container Behavior:**
   - The container should map to a standard HTTP port (e.g., port `80` or `8080`) so it can be viewed in a web browser upon running.
3. **Publishing / Shareable Deliverable:**
   - Provide a way for our team to run your containerized app. You can do this in **one of two ways**:
     - **Option 1 (Preferred):** Build and push your image to a public registry (such as [Docker Hub](https://hub.docker.com/) or [GHCR](https://gist.github.com/yokawasa/841b6db379aa68b2859846da84a9643c)), and include the `docker pull` command in your README.
     - **Option 2:** Export your Docker image to a tarball file (`docker save -o app_image.tar ...`) or include a `compose.yaml` file with clear instructions on how to build and run locally.

---

## Deliverables

Place all files for this problem in this directory (`react-docker/`):

1. **React Source Code:** Source files for your application (e.g., `src/`, `package.json`).
2. **`Dockerfile`:** The configuration file to containerize the application.
3. **`README.md`:** Update this file with:
   - Instructions on how to run your React app locally (e.g., `pnpm install`, `pnpm run dev`, `vp dev`).
   - Instructions on how to build and run your Docker container (e.g., `docker build -t react-app .`, `docker run -p 8080:80 react-app`).
   - The `docker pull` command or path to your published image/deliverable.

---

## What We Look For

- **Modern React Fundamentals:** Clean state management, clear component structure, and proper use of JSX and hooks.
- **Tooling Adaptability:** How effectively you approach learning new concepts (like Docker containerization) and follow documentation.
- **Documentation & Reproducibility:** Clear, easy-to-follow instructions in your README for building and running your application.


## To Run the React App Locally

1. Install Node.js via their website, `choco install nodejs` or `nvm install -lts`. (These may require their own installations)
2. In terminal, navigate to the project directory and install dependencies using `npm install`.
   - node.js
   - react
   - react-dom
   - react-scripts
3. In terminal, type `npm start`.
4. Hit 'Enter'.

## To Build and Run Docker Container

1. Install Docker Desktop
2. In terminal, navigate to the project directory.
3. Run `docker build -t react-docker .` to build the container.
4. Run `docker run -p 8080:8080 react-docker` to run the container.
5. Navigate to localhost:8080 in a browser.

## To Access Published Image

- Run `docker pull westleya/react-docker:1.0.0` 
    OR
- Go to https://hub.docker.com/r/westleya/react-docker/tags
