import type { ComponentProps } from "react"
import { cva, type VariantProps } from "class-variance-authority"

import { Badge, badgeVariants } from "@/components/ui/badge"
import { cn } from "@/lib/utils"

const chipVariants = cva("", {
  variants: {
    tone: {
      default: "",
      success:
        "border-transparent bg-emerald-500/15 text-emerald-700 dark:text-emerald-300",
      warning:
        "border-transparent bg-amber-500/15 text-amber-700 dark:text-amber-300",
      danger: "border-transparent bg-red-500/15 text-red-700 dark:text-red-300",
      info: "border-transparent bg-sky-500/15 text-sky-700 dark:text-sky-300",
    },
  },
  defaultVariants: {
    tone: "default",
  },
})

type ChipProps = ComponentProps<typeof Badge> & VariantProps<typeof chipVariants>

function Chip({ className, tone, variant = "secondary", ...props }: ChipProps) {
  return (
    <Badge
      data-slot="chip"
      variant={variant}
      className={cn(chipVariants({ tone }), className)}
      {...props}
    />
  )
}

export { Chip, chipVariants, badgeVariants }
