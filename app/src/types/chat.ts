// Mirrors the backend's Answer and Source models (backend/app/agent/output.py).
export type Source = {
  source_url: string;
  fetched_at: string; // ISO timestamp
};

export type Answer = {
  answer: string;
  sources: Source[];
};
