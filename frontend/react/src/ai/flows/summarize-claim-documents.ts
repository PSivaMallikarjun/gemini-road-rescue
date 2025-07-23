import { runFlow } from '../genkit';

export async function summarizeClaimDocuments(text: string) {
  const res = await runFlow('summarize-claim-documents', { text });
  return JSON.parse(res);
}
