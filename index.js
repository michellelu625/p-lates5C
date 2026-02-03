// index.js
require('dotenv').config();
const express = require('express');

const app = express();
app.get('/', (_req, res) => res.send('Server is running ✅'));
app.listen(3000, () => console.log('http://localhost:3000'));


