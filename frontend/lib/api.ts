import type {
  CorpusCase,
  EvidenceConfig,
  JobState,
  ScanResult,
  TrajectoryEvent,
} from "./types";

export const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE ?? "http://127.0.0.1:8000";

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      ...init,
      headers: { "Content-Type": "application/json", ...(init?.headers ?? {}) },
    });
  } catch {
    throw new ApiError(
      `Cannot reach the Curbcut API at ${API_BASE}. Start it with \`python -m curbcut serve\`.`,
      0,
    );
  }
  if (!response.ok) {
    let detail = `Request failed (${response.status})`;
    try {
      const body = await response.json();
      if (typeof body?.detail === "string") detail = body.detail;
    } catch {
      /* response had no JSON body */
    }
    throw new ApiError(detail, response.status);
  }
  return (await response.json()) as T;
}

export type PageSource =
  | { caseId: string }
  | { html: string; title: string };

export const getCorpus = () => request<CorpusCase[]>("/api/corpus");

export const getEvidence = () => request<EvidenceConfig[]>("/api/evidence");

export const scanPage = (source: PageSource) =>
  request<ScanResult>("/api/scan", {
    method: "POST",
    body: JSON.stringify(source),
  });

export const startJob = (source: PageSource) =>
  request<{ jobId: string; title: string }>("/api/jobs", {
    method: "POST",
    body: JSON.stringify(source),
  });

export const getJob = (jobId: string) =>
  request<JobState>(`/api/jobs/${jobId}`);

export const jobFileUrl = (jobId: string, name: string) =>
  `${API_BASE}/api/jobs/${jobId}/file/${name}`;

/**
 * Subscribe to a run's trajectory.
 *
 * The backend replays everything that already happened before streaming new
 * events, so a listener that connects late still sees the whole run.
 * Returns an unsubscribe function.
 */
export function streamJob(
  jobId: string,
  handlers: {
    onEvent: (event: TrajectoryEvent) => void;
    onEnd?: (status: string) => void;
    onError?: (message: string) => void;
  },
): () => void {
  const source = new EventSource(`${API_BASE}/api/jobs/${jobId}/stream`);

  source.addEventListener("message", (raw) => {
    try {
      handlers.onEvent(JSON.parse((raw as MessageEvent).data) as TrajectoryEvent);
    } catch {
      /* a malformed frame should not tear down the stream */
    }
  });

  source.addEventListener("end", (raw) => {
    try {
      const { status } = JSON.parse((raw as MessageEvent).data) as {
        status: string;
      };
      handlers.onEnd?.(status);
    } finally {
      source.close();
    }
  });

  source.addEventListener("error", () => {
    // EventSource retries on its own; only report once it has actually given up.
    if (source.readyState === EventSource.CLOSED) {
      handlers.onError?.("Lost connection to the run stream.");
    }
  });

  return () => source.close();
}
