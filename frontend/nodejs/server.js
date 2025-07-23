require('dotenv').config();
const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const axios = require('axios');

const app = express();
app.use(express.static('public'));
const server = http.createServer(app);
const io = new Server(server);

const VERTEX_AI_URL = process.env.VERTEX_AGENT_ENDPOINT; // e.g. https://us-central1-aiplatform.googleapis.com/v1/projects/.../predict

io.on('connection', socket => {
  socket.on('upload_media', async ({ gcsUri, metadata }) => {
    // Trigger backend or call agent directly
    const res = await axios.post(`${process.env.BACKEND_URL}/submit_claim/`, { gcsUri, metadata });
    socket.emit('upload_response', res.data);
  });

  socket.on('chat_message', async ({ prompt }) => {
    const resp = await axios.post(VERTEX_AI_URL, { prompt });
    socket.emit('agent_reply', resp.data);
  });
});

server.listen(5000, () => console.log('NodeJS server listening on port 5000'));
