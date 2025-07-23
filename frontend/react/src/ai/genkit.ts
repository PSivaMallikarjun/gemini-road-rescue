import { VertexAI } from '@google-cloud/aiplatform';
import { MODEL, TEMPERATURE } from './dev';
import { loadTemplate } from './dev';

export class PromptTemplate {
  constructor(public template: string) {}
  format(vars: Record<string, any>): string {
    return Object.entries(vars).reduce(
      (txt, [k, v]) => txt.replace(new RegExp(`\\{\\{${k}\\}\\}`, 'g'), v),
      this.template
    );
  }
}

export async function runFlow(flowName: string, vars: Record<string, any>) {
  const prompt = loadTemplate(flowName).format(vars);
  const client = new VertexAI({
    model: MODEL,
    temperature: TEMPERATURE,
  });
  const response = await client.chat.prompt({
    messages: [{ role: 'system', content: prompt }]
  });
  return response.choices[0].message.content;
}
