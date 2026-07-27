import { redirect } from "next/navigation";

import { appRoutes } from "@/lib/api/routes";

export default function HomePage() {
  redirect(appRoutes.dashboard);
}
