const express = require('express');
const cors = require('cors');
const app = express();
const PORT = 3000;


app.use(cors()); 
app.use(express.json());


app.post('/track', (req, res) => {
    const { event, product, timestamp } = req.body;

    if (!product || !event) {
        return res.status(400).json({ status: 'error', message: 'Incomplete event data' });
    }

    console.log(`\n------`);
    console.log(`Timestamp: ${timestamp}`);
    console.log(`Engagement: ${event.toUpperCase()}`);
    console.log(`Target Product: ${product}`);
    console.log(`---------------------------\n`);

    res.status(200).json({
        status: 'success',
        message: 'Event captured by Jivox Analytics'
    });
});

app.listen(PORT, () => {
    console.log(`🚀 Jivox Tracker Node running at http://localhost:${PORT}`);
    console.log(`Waiting for engagement events from PHP Manager...`);
});