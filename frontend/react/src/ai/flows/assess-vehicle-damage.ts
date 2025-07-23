import { runFlow } from '../genkit';

export async function assessVehicleDamage(description: string) {
  const res = await runFlow('assess-vehicle-damage', { description });
  return JSON.parse(res);
}
