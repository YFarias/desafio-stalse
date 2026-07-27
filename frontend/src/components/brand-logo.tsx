import Image from "next/image";
import Link from "next/link";

import { appRoutes } from "@/lib/api/routes";
import { cn } from "@/lib/utils";

type BrandLogoProps = {
  className?: string;
  priority?: boolean;
  size?: "sm" | "md" | "lg";
};

const sizes = {
  sm: { box: "size-10", px: 40 },
  md: { box: "size-14", px: 56 },
  lg: { box: "size-28", px: 112 },
} as const;

export function BrandLogo({
  className,
  priority = false,
  size = "lg",
}: BrandLogoProps) {
  const { box, px } = sizes[size];

  return (
    <Link
      href={appRoutes.dashboard}
      className={cn("inline-flex items-center justify-center", className)}
      aria-label="Stalse Analytics"
    >
      <Image
        src="/stalseanalytics_logo.png"
        alt="Stalse Analytics"
        width={px}
        height={px}
        className={cn(box, "rounded-md object-contain")}
        priority={priority}
      />
    </Link>
  );
}
