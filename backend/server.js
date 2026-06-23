const express = require('express');
const axios = require('axios');
const cors = require('cors');

const app = express();

app.use(cors());
app.use(express.json());

// Get movie list from Flask
app.get('/movies', async (req, res) => {

    try {

        const response = await axios.get(
            'http://localhost:5000/movies'
        );

        res.json(response.data);

    }

    catch (err) {

        console.log(err);

        res.status(500).json({

            success: false,

            message: "Cannot fetch movies"

        });

    }

});


// Get recommendations from Flask
app.post('/recommend', async (req, res) => {

    try {

        const response = await axios.post(

            'http://localhost:5000/recommend',

            req.body

        );

        res.json(response.data);

    }

    catch (err) {

        console.log(err);

        res.status(500).json({

            success: false,

            message: "Recommendation failed"

        });

    }

});

app.listen(3001, () => {

    console.log("Node server running on port 3001");

});