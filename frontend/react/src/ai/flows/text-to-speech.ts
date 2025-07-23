import { runFlow } from '../genkit';

export async function textToSpeech(text: string, voice: string = 'en-US-Wavenet-D') {
  const res = await runFlow('text-to-speech', { text, voice });
  return res;  // SSML string
}
