import { apiClient } from "./client";
import { apiRoutes } from "./routes";
import type { Metrics } from "./types";

export function getMetrics(): Promise<Metrics> {
  return apiClient<Metrics>(apiRoutes.metrics);
}
