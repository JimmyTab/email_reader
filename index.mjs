import express from 'express';
import bodyParser from 'body-parser';
import { exec } from 'child_process';

const app = express ();
const port = 3000;

app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));
app.use(express.static('public'));

function fetchEmailsAndSummarize() {
    return new Promise( (resolve, reject) => {
        exec('python email_reader.py "" 10', (error, stdout, stderr) => {
            if (error) {
                reject(stderr);
            } else {
                resolve(JSON.parse(stdout));
            }
        });
    });
}

// Endpoint to handle drafting AI responses
app.post('/api/draft-response', async (req, res) => {
    const { snippet } = req.body; // Get the email snippet from the request
    try {
        console.log('Fetching response...');
        const aiResponse = await generateAIResponse(snippet); // Replace with your actual AI call
        console.log('Response generated...', aiResponse );
        res.send(aiResponse); // Return AI response
    } catch (error) {
        console.error ('Error generating AI response:', error);
        res.status(500).send({error: 'Failed to generate response' });
    }
});

// Function to generate AI response
async function generateAIResponse(snippet) {
    return new Promise((resolve, reject) => {
        exec(`python generate_response.py "${snippet}" "informal"`, (error, stdout, stderr) => {
            if (error) {
                reject (stderr);
             } else {   
                resolve(JSON. parse(stdout));
             }
    });
});
} 

function fetchImportantEmailsAndSummarize() {
    return new Promise((resolve, reject) => {
        exec('python email_reader.py "leena" 10', (error, stdout, stderr) => {
            if (error) {
                reject(stderr);
            } else {
                resolve(JSON.parse(stdout));
            }
        });
    });
}

app.get('/api/emails', async (req, res) => {
    try {
        console.log('Fetching emails...');
        const emails = await fetchEmailsAndSummarize();
        console.log('Emails fetched:', emails); // Log the returned emails
        res.json(emails);
    } catch (error) {
        res.status(500).send(error);
    }
});

app.get('/api/emailsimportant', async (reg, res) => {
    try {
        console.log( 'Fetching emails,..');
        const emails = await fetchImportantEmailsAndSummarize();
        console.log('Emails fetched:', emails); // Log the returned emails res.json(emails);
    } catch (error) {
        res.status(500).send(error);
    }
});
    
app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}/`);
});