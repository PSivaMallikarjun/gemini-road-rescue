import { runFlow } from '../genkit';

export async function analyzeAudioDeepfake(transcript: string) {
  const res = await runFlow('analyze-audio-deepfake', { transcript });
  return JSON.parse(res);
}
