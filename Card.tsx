import React from "react";
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

type CardProps = React.HTMLAttributes<HTMLDivElement> & {
  glass?: boolean;
};

export function Card({ className, glass = false, children, ...props }: CardProps) {
  return (
    <div
      className={cn(
        "bg-surface border border-border rounded-xl shadow-soft p-6 transition-all duration-300",
        glass && "bg-surface/80 backdrop-blur-md",
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
}
