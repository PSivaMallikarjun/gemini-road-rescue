const admin = require("firebase-admin");

if (!admin.apps.length) {
  const cred = require(process.env.FIREBASE_CREDENTIALS_PATH);
  admin.initializeApp({ credential: admin.credential.cert(cred) });
}

module.exports = async function notifyFCM({ token, title, body }) {
  const message = {
    notification: { title, body },
    token
  };
  const response = await admin.messaging().send(message);
  return { messageId: response };
};
