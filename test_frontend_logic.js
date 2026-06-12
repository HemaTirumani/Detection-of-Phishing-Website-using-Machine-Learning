const fetch = require('node-fetch'); // Ensure node-fetch is installed or use built-in fetch if Node >= 18

const API_URL = 'http://127.0.0.1:5001/predict';

async function testFetch() {
    console.log("Testing Frontend Fetch Logic against Local API...");

    const testUrl = "http://example.com";

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: testUrl }),
        });

        const data = await response.json();
        console.log("Response Status:", response.status);
        console.log("Parsed Data:", data);

        if (data.prediction) {
            console.log(`✅ Success! Model predicted: ${data.prediction}`);
        } else {
            console.log("❌ Failed to parse prediction.");
        }

    } catch (error) {
        console.error("❌ Fetch failed:", error);
    }
}

testFetch();
