import React from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import { Home, CheckCircle, Users, LogOut } from "lucide-react";

const NAV_ITEMS = [
  { label: "Dashboard", href: "/dashboard", icon: <Home className="w-5 h-5" /> },
  { label: "Check-in", href: "/student", icon: <CheckCircle className="w-5 h-5" /> },
  { label: "Mentor Workspace", href: "/mentor", icon: <Users className="w-5 h-5" /> },
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="fixed top-0 left-0 bottom-0 w-64 bg-surface border-r border-border flex flex-col z-40">
      <div className="p-6">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-primary flex items-center justify-center text-white shadow-lg">
            <span className="text-2xl font-black">M</span>
          </div>
          <div>
            <h1 className="text-lg font-black tracking-tight leading-none text-text-main">MentoAI</h1>
            <span className="text-[10px] font-bold text-primary uppercase tracking-widest">Wellbeing System</span>
          </div>
        </div>
      </div>

      <nav className="flex-1 px-4 space-y-2 py-4">
        {NAV_ITEMS.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 group ${
                isActive
                  ? "bg-primary text-white shadow-md shadow-primary/20"
                  : "text-text-muted hover:bg-surface-strong hover:text-text-main"
              }`}
            >
              <div className={`${isActive ? "text-white" : "text-primary group-hover:scale-110 transition-transform"}`}>
                {item.icon}
              </div>
              <span className="font-semibold text-sm">{item.label}</span>
            </Link>
          );
        })}
      </nav>

      <div className="p-6 border-t border-border">
        <button className="flex items-center gap-3 text-text-muted hover:text-danger hover:bg-red-50 dark:hover:bg-red-900/10 w-full p-2 rounded-lg transition-colors group">
          <LogOut className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
          <span className="text-sm font-semibold">Sign Out</span>
        </button>
      </div>
    </aside>
  );
}
