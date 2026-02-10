#!/usr/bin/env node

/**
 * Full-Stack Server Starter
 * Starts both backend (FastAPI on 8000) and frontend (React on 3000)
 */

const { spawn } = require('child_process');
const path = require('path');
const os = require('os');

const isWindows = os.platform() === 'win32';
const rootDir = __dirname;
const frontendDir = path.join(rootDir, 'frontend');

console.log('\n');
console.log('============================================');
console.log('Starting Full-Stack Authentication System');
console.log('============================================');
console.log('');

// Start Backend (FastAPI)
console.log('Starting Backend (FastAPI) on port 8000...');

const backendCmd = isWindows ? 'cmd' : 'bash';
const backendArgs = isWindows 
  ? ['/c', '.venv\\Scripts\\activate.bat && uvicorn main:app --reload --host 0.0.0.0 --port 8000']
  : ['-c', 'source .venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000'];

const backend = spawn(backendCmd, backendArgs, {
  cwd: rootDir,
  stdio: 'inherit',
  shell: true
});

backend.on('error', (err) => {
  console.error('Failed to start backend:', err);
  process.exit(1);
});

// Wait a bit before starting frontend
setTimeout(() => {
  // Start Frontend (React)
  console.log('\n');
  console.log('Starting Frontend (React) on port 3000...');
  console.log('');

  const frontendCmd = isWindows ? 'cmd' : 'bash';
  const frontendArgs = isWindows
    ? ['/c', 'npm start']
    : ['-c', 'npm start'];

  const frontend = spawn(frontendCmd, frontendArgs, {
    cwd: frontendDir,
    stdio: 'inherit',
    shell: true
  });

  frontend.on('error', (err) => {
    console.error('Failed to start frontend:', err);
    process.exit(1);
  });

  console.log('\n');
  console.log('============================================');
  console.log('Both servers are running!');
  console.log('============================================');
  console.log('');
  console.log('Frontend:  http://localhost:3000');
  console.log('Backend:   http://localhost:8000');
  console.log('API Docs:  http://localhost:8000/docs');
  console.log('');
  console.log('Press Ctrl+C to stop all servers');
  console.log('');

}, 3000);

// Handle cleanup
process.on('SIGINT', () => {
  console.log('\n\nShutting down servers...');
  backend.kill();
  process.exit(0);
});
