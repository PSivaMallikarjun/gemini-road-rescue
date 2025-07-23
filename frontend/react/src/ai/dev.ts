import { readFileSync } from 'fs';
import path from 'path';
import { PromptTemplate } from './genkit';

export const MODEL = 'gemini-1.5-pro';
export const TEMPERATURE = 0.2;

export function loadTemplate(flowName: string): PromptTemplate {
  const file = path.resolve(__dirname, 'flows', `${flowName}.prompt.txt`);
  const template = readFileSync(file, 'utf8');
  return new PromptTemplate(template);
}
