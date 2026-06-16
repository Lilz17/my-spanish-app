const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static('public')); // This serves your index.html

// Route to serve the homepage
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(3000, () => {
    console.log('Frontend server running on http://localhost:3000');
});