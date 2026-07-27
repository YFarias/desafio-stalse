export const API_BASE_URL =
  process.env.INTERNAL_API_URL ??
  process.env.NEXT_PUBLIC_API_URL ??
  "http://127.0.0.1:8000";

export const apiRoutes = {
  health: "/health",
  tickets: {
    list: "/tickets/",
    detail: (id: string) => `/tickets/${id}`,
    create: "/tickets/",
    update: (id: string) => `/tickets/${id}`,
  },
  metrics: "/metrics/",
} as const;

export const appRoutes = {
  home: "/",
  dashboard: "/dashboard",
  tickets: "/tickets",
} as const;

