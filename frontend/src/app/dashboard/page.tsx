import { TicketsPerDayChart } from "@/components/tickets-per-day-chart";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { getMetrics } from "@/lib/api/metrics";
import type { TopItem } from "@/lib/api/types";

function RecordList({ data }: { data: Record<string, number> }) {
  const entries = Object.entries(data);

  if (entries.length === 0) {
    return <p className="text-xs text-muted-foreground">Sem dados</p>;
  }

  return (
    <ul className="flex flex-col gap-1">
      {entries.map(([key, count]) => (
        <li key={key} className="flex items-center justify-between gap-2 text-xs">
          <span className="min-w-0 truncate capitalize text-muted-foreground">
            {key.replaceAll("_", " ")}
          </span>
          <span className="shrink-0 font-medium tabular-nums">{count}</span>
        </li>
      ))}
    </ul>
  );
}

function TopList({ items }: { items: TopItem[] }) {
  if (items.length === 0) {
    return <p className="text-xs text-muted-foreground">Sem dados</p>;
  }

  return (
    <ul className="flex flex-col gap-1">
      {items.map((item) => (
        <li
          key={item.name}
          className="flex items-center justify-between gap-2 text-xs"
        >
          <span className="min-w-0 truncate text-muted-foreground">
            {item.name}
          </span>
          <span className="shrink-0 font-medium tabular-nums">{item.count}</span>
        </li>
      ))}
    </ul>
  );
}

export default async function DashboardPage() {
  const metrics = await getMetrics();

  const ticketsPerDayEntries = Object.entries(metrics.tickets_per_day).sort(
    ([a], [b]) => a.localeCompare(b),
  );
  const recentDaysChart = ticketsPerDayEntries.slice(-14).map(([date, tickets]) => {
    const [, month, day] = date.split("-");
    return {
      date,
      label: `${day}/${month}`,
      tickets,
    };
  });

  const summary = [
    { label: "Total", value: metrics.total_tickets },
    { label: "Abertos", value: metrics.open_tickets },
    { label: "Pendentes", value: metrics.pending_tickets },
    { label: "Fechados", value: metrics.closed_tickets },
    {
      label: "Satisfação",
      value:
        metrics.avg_satisfaction != null
          ? metrics.avg_satisfaction.toFixed(2)
          : "—",
    },
  ];

  return (
    <div className="flex w-full min-w-0 flex-col gap-2">
      <div className="mb-2 flex flex-col gap-0.5 sm:mb-3 sm:flex-row sm:items-baseline sm:justify-between sm:gap-2">
        <h1 className="font-heading text-base font-medium tracking-tight sm:text-lg">
          Dashboard
        </h1>
        {metrics.source ? (
          <p className="text-xs text-muted-foreground">Fonte: Kaggle</p>
        ) : null}
      </div>

      <div className="grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-5">
        {summary.map((item) => (
          <Card
            key={item.label}
            size="sm"
            className="w-full min-w-0 gap-1.5 py-2.5 sm:gap-2 sm:py-3"
          >
            <CardHeader className="px-2.5 pb-0 sm:px-3">
              <CardTitle className="text-[11px] font-medium text-muted-foreground sm:text-xs">
                {item.label}
              </CardTitle>
            </CardHeader>
            <CardContent className="px-2.5 sm:px-3">
              <p className="text-lg font-medium tracking-tight tabular-nums sm:text-xl">
                {item.value}
              </p>
            </CardContent>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3">
        <Card size="sm" className="min-w-0 gap-2 py-3">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Por status</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <RecordList data={metrics.by_status} />
          </CardContent>
        </Card>

        <Card size="sm" className="min-w-0 gap-2 py-3">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Por prioridade</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <RecordList data={metrics.by_priority} />
          </CardContent>
        </Card>

        <Card size="sm" className="min-w-0 gap-2 py-3 sm:col-span-2 lg:col-span-1">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Por canal</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <RecordList data={metrics.by_channel} />
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3">
        <Card size="sm" className="min-w-0 gap-2 py-3">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Top tipos</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <TopList items={metrics.top_ticket_types} />
          </CardContent>
        </Card>

        <Card size="sm" className="min-w-0 gap-2 py-3">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Top assuntos</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <TopList items={metrics.top_subjects} />
          </CardContent>
        </Card>

        <Card size="sm" className="min-w-0 gap-2 py-3 sm:col-span-2 lg:col-span-1">
          <CardHeader className="border-b border-border px-3 pb-2">
            <CardTitle className="text-sm font-medium">Top produtos</CardTitle>
          </CardHeader>
          <CardContent className="px-3">
            <TopList items={metrics.top_products} />
          </CardContent>
        </Card>
      </div>

      <Card size="sm" className="min-w-0 gap-2 py-3">
        <CardHeader className="border-b border-border px-3 pb-2">
          <CardTitle className="text-sm font-medium">
            Tickets por dia (últimos 14)
          </CardTitle>
        </CardHeader>
        <CardContent className="overflow-hidden px-2 sm:px-3">
          <TicketsPerDayChart data={recentDaysChart} />
        </CardContent>
      </Card>
    </div>
  );
}
