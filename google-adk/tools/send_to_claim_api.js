const axios = require("axios");

module.exports = async function sendToClaimAPI({ claimData }) {
  const url = process.env.CLAIM_API_URL; // e.g., https://your-backend/submit_claim
  const response = await axios.post(url, claimData);
  return response.data;
};
