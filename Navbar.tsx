import React from "react";
import { Bell } from "lucide-react";
import { ThemeToggle } from "../ThemeToggle";

export function Navbar() {
  return (
    <header className="fixed top-0 right-0 left-0 h-16 bg-background/80 backdrop-blur-md border-b border-border z-30 flex items-center justify-between px-6">
      <div className="flex items-center gap-4 text-text-muted text-sm font-medium">
        <span>Workspace</span>
        <span>/</span>
        <span className="text-text-main font-bold">Dashboard</span>
      </div>
      <div className="flex items-center gap-4">
        <button className="p-2 rounded-full hover:bg-surface-strong transition-colors relative text-text-muted">
          <Bell className="w-5 h-5" />
          <span className="absolute top-2 right-2 w-2 h-2 bg-primary rounded-full ring-2 ring-background"></span>
        </button>
        <ThemeToggle />
        <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center text-primary font-bold border border-primary/20">
          U
        </div>
      </div>
    </header>
  );
}
