export type CreateSessionRequest = {
  tenant_id: string;
  workspace: string;
};

export type CreateSessionResponse = {
  session_id: string;
};

export type HealthResponse = {
  status: "ok";
  version: string;
  dsh_profile: string;
  dsh_home: string;
  workspace: string;
};

export class ApiClient {
  constructor(private readonly baseUrl: string) {}

  async health(): Promise<HealthResponse> {
    const response = await fetch(`${this.baseUrl}/healthz`);
    if (!response.ok) throw new Error(`health failed: ${response.status}`);
    return (await response.json()) as HealthResponse;
  }

  async createSession(input: CreateSessionRequest): Promise<CreateSessionResponse> {
    const response = await fetch(`${this.baseUrl}/v1/sessions`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(input),
    });
    if (!response.ok) throw new Error(`create session failed: ${response.status}`);
    return (await response.json()) as CreateSessionResponse;
  }
}