const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

type ApiResponse<T> = {
  code: number;
  message: string;
  data: T;
};

async function request<T>(path: string, body: unknown): Promise<ApiResponse<T>> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return response.json() as Promise<ApiResponse<T>>;
}

export async function chatApi(payload: {
  content: string;
  system_prompt?: string;
}) {
  return request<{ content: string }>("/ai/chat", payload);
}

export async function summaryApi(payload: { content: string }) {
  return request<{ content: string }>("/docs/summary", payload);
}

export async function reportApi(payload: {
  weekly_work: string;
  problems: string;
  next_plan: string;
}) {
  return request<{ content: string }>("/docs/report", payload);
}

export async function improveApi(payload: { content: string; style?: string }) {
  return request<{ content: string }>("/docs/improve", payload);
}

export async function generateCodeApi(payload: {
  requirement: string;
  language: string;
}) {
  return request<{ content: string }>("/ai/generate-code", payload);
}
