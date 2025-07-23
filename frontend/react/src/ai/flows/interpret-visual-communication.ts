import { runFlow } from '../genkit';

export async function interpretVisualCommunication(imageUrl: string) {
  const res = await runFlow('interpret-visual-communication', { imageUrl });
  return JSON.parse(res);
}
