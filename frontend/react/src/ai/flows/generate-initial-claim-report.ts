import { runFlow } from '../genkit';

export async function generateInitialClaimReport(data: {
  user: string;
  type: string;
  details: string;
  location?: string;
}) {
  const res = await runFlow('generate-initial-claim-report', data);
  return res;
}
