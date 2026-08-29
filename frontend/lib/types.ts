export type Impact = "critical" | "serious" | "moderate" | "minor";

export interface ImpactCounts {
  critical?: number;
  serious?: number;
  moderate?: number;
  minor?: number;
}

export interface ViolationNode {
  target: string[];
  html: string;
  failureSummary: string;
}

export interface Violation {
  id: string;
  impact: Impact | null;
  help: string;
  description: string;
  helpUrl: string;
  wcag: string[];
  nodeCount: number;
  nodes: ViolationNode[];
}

export interface CorpusCase {
  id: string;
  title: string;
  persona: string;
  difficulty: "medium" | "hard" | "unknown" | string;
  why: string;
  seeded: string[];
  counts: { nodes: number; rules: number; impact: ImpactCounts } | null;
}

export interface ScanResult {
  title: string;
  nodeCount: number;
  ruleCount: number;
  weightedSeverity: number;
  impactCounts: ImpactCounts;
  violations: Violation[];
  incomplete: string[];
  axeVersion: string | null;
  words: number;
}

export interface Gate {
  name: string;
  passed: boolean;
  detail: string;
}

export interface CaseScore {
  case_id: string;
  nodes_before: number;
  nodes_after: number;
  weighted_before: number;
  weighted_after: number;
  resolved_nodes: number;
  resolution_rate: number;
  weighted_resolution_rate: number;
  new_rule_ids: string[];
  word_retention: number;
  lost_affordances: Record<string, string[]>;
  pixel_drift: number;
  height_delta: number;
  gates: Gate[];
  safe: boolean;
  usable_fix_rate: number;
  error: string | null;
}

export interface JobMeta {
  case_id: string;
  wall_seconds: number;
  verify_calls: number;
  scan_calls: number;
  memory_writes: number;
  summary: string;
  cost_usd: number | null;
  turns: number | null;
  error: string | null;
}

export interface JobState {
  id: string;
  title: string;
  status: "queued" | "running" | "done" | "error";
  error: string | null;
  result: { score: CaseScore; meta: JobMeta } | null;
  eventCount: number;
}

/** One entry from the agent's captured trajectory, streamed live. */
export interface TrajectoryEvent {
  kind:
    | "config"
    | "baseline_scan"
    | "prompt"
    | "assistant_text"
    | "tool_use"
    | "tool_result"
    | "result"
    | "score"
    | "exception"
    | "status";
  t: number;
  tool?: string;
  input?: Record<string, unknown>;
  text?: string;
  nodes?: number;
  rules?: string[];
  cost_usd?: number;
  turns?: number;
  status?: string;
  error?: string;
  [key: string]: unknown;
}

export interface EvidencePerCase {
  caseId: string;
  before: number;
  after: number;
  usable: number;
  safe: boolean;
  drift: number;
  gates: Gate[];
}

export interface EvidenceConfig {
  config: string;
  label: string;
  incomplete: boolean;
  cases: number;
  usableFixRate: number;
  rawResolution: number;
  nodesBefore: number;
  nodesAfter: number;
  safeCases: number;
  meanDrift: number;
  meanCost: number | null;
  beyond: { repaired: number; total: number; rate: number } | null;
  perCase: EvidencePerCase[];
}
