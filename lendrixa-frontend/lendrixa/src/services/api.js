import axios from 'axios';
const baseURL = process.env.REACT_APP_API_URL?.trim();
const http = axios.create({ baseURL, timeout: 60000 });

// Set a path here if auto-detection picks the wrong one.
const OVERRIDES = { predict: null, explain: null, metrics: null };
const PATTERNS = { predict: ['post', /predict|assess/i], explain: ['post', /shap|explain/i], metrics: ['get', /metric|performance/i] };

export async function loadContract() {
  if (!baseURL) throw new Error('REACT_APP_API_URL is not set.');
  const { data: spec } = await http.get('/openapi.json');
  if (!spec?.paths) throw new Error('The backend did not return an OpenAPI schema.');
  const paths = {};
  Object.entries(PATTERNS).forEach(([key, [method, re]]) => {
    paths[key] = OVERRIDES[key] || Object.keys(spec.paths).find((p) => spec.paths[p][method] && re.test(p) && !p.includes('{'));
  });
  return { spec, paths };
}

function resolve(spec, s = {}) {
  if (s.$ref) return resolve(spec, s.$ref.slice(2).split('/').reduce((o, k) => o[k], spec));
  const alt = s.allOf || s.anyOf || s.oneOf;
  if (alt) {
    const { allOf, anyOf, oneOf, ...rest } = s;
    return { ...resolve(spec, alt.find((a) => a.type !== 'null')), ...rest };
  }
  return s;
}

// Returns null when the request body is not a flat object of simple values.
export function requestFields(spec, path) {
  const body = resolve(spec, spec.paths[path]?.post?.requestBody?.content?.['application/json']?.schema);
  if (!body.properties) return null;
  const fields = Object.entries(body.properties).map(([name, raw]) => ({
    ...resolve(spec, raw), name, required: body.required?.includes(name),
  }));
  return fields.every((f) => f.enum || ['string', 'number', 'integer', 'boolean'].includes(f.type)) ? fields : null;
}

export const post = async (path, payload) => (await http.post(path, payload)).data;
export const get = async (path) => (await http.get(path)).data;
export const message = (e) => e.response ? `Backend returned ${e.response.status}: ${JSON.stringify(e.response.data?.detail ?? e.response.data)}` : e.message;
