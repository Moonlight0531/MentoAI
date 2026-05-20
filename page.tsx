"use client";

import React, { useState } from "react";
import { TrendingUp, BarChart3, ChevronRight } from "lucide-react";
import { ThemeToggle } from "../components/ThemeToggle";
import { Button } from "../components/ui/Button";
import { Card } from "../components/ui/Card";

export default function LoginPage() {
  const [isRegister, setIsRegister] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");
  const [role, setRole] = useState("student");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    const endpoint = isRegister ? "register" : "login";
    const body = isRegister ? { name, email, password, role } : { email, password };

    try {
      const resp = await fetch(`http://localhost:8000/${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      const data = await resp.json();
      if (data.access_token) {
        localStorage.setItem("token", data.access_token);
        localStorage.setItem("user", JSON.stringify(data));
        window.location.href = data.role === "mentor" ? "/mentor" : "/student";
      } else {
        alert(data.detail || "Authentication failed");
      }
    } catch (err) {
      alert("Could not connect to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen grid lg:grid-cols-2 bg-background relative overflow-hidden">
      <div className="absolute top-8 right-8 z-10">
        <ThemeToggle />
      </div>

      {/* Left side: Hero & Branding */}
      <div className="hidden lg:flex flex-col justify-center p-12 bg-surface-strong/30 border-r border-border relative">
        <div className="absolute inset-0 bg-gradient-to-br from-primary/5 via-transparent to-transparent opacity-50 transition-opacity duration-1000"></div>
        
        <div className="relative space-y-8 max-w-lg mx-auto">
          <div className="flex items-center gap-4 animate-in fade-in slide-in-from-left-4 duration-500">
            <div className="w-14 h-14 rounded-2xl bg-primary flex items-center justify-center text-white shadow-xl shadow-primary/30">
              <span className="text-3xl font-black">M</span>
            </div>
            <div>
              <h1 className="text-3xl font-black tracking-tight leading-none text-text-main">MentoAI</h1>
              <span className="text-xs font-bold text-primary uppercase tracking-[0.2em]">Wellbeing Intelligence</span>
            </div>
          </div>

          <div className="space-y-4 animate-in fade-in slide-in-from-left-6 duration-700">
            <h2 className="text-5xl font-black text-text-main leading-[1.1]">
              A calmer space for <span className="text-primary italic">clarity</span> and support.
            </h2>
            <p className="text-lg text-text-muted leading-relaxed">
              Designed for students to check in effortlessly and for mentors to identify risk signals before they become crises.
            </p>
          </div>

          <div className="grid grid-cols-2 gap-4 animate-in fade-in slide-in-from-left-8 duration-1000">
            <Card className="p-4 bg-background shadow-lg border-primary/20">
              <div className="w-10 h-10 rounded-lg bg-emerald-500/10 text-emerald-600 flex items-center justify-center mb-3">
                <TrendingUp className="w-6 h-6" />
              </div>
              <p className="text-sm font-bold text-text-main">Slider Check-ins</p>
              <p className="text-xs text-text-muted">Fast, intuitive, and stress-free responses.</p>
            </Card>
            <Card className="p-4 bg-background shadow-lg border-indigo-500/20">
              <div className="w-10 h-10 rounded-lg bg-indigo-500/10 text-indigo-600 flex items-center justify-center mb-3">
                <BarChart3 className="w-6 h-6" />
              </div>
              <p className="text-sm font-bold text-text-main">AI Risk Analysis</p>
              <p className="text-xs text-text-muted">Proactive signals and data-driven guidance.</p>
            </Card>
          </div>
        </div>
      </div>

      {/* Right side: Auth Form */}
      <div className="flex items-center justify-center p-8 bg-background relative overflow-hidden">
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[150%] h-[150%] bg-primary/[0.03] rounded-full blur-3xl pointer-events-none transition-transform duration-1000"></div>

        <div className="w-full max-w-md relative z-10 animate-in zoom-in-95 duration-500">
          <div className="mb-8 text-center lg:text-left">
            <h1 className="lg:hidden text-2xl font-black text-primary mb-4 tracking-tight">MentoAI</h1>
            <h3 className="text-3xl font-black text-text-main mb-2 tracking-tight">
              {isRegister ? "Start your journey" : "Welcome back"}
            </h3>
            <p className="text-text-muted text-sm font-medium">
              {isRegister ? "Create an account to join the community." : "Securely sign in to your mental health workspace."}
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            {isRegister && (
              <div className="space-y-2">
                <label className="text-xs font-black uppercase tracking-widest text-text-muted ml-1">Full Name</label>
                <input
                  className="w-full bg-surface-strong selection:bg-primary/30 border border-border px-4 py-3 rounded-2xl outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all text-sm font-medium placeholder:text-text-muted/50"
                  type="text"
                  placeholder="Enter your name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  required
                />
              </div>
            )}
            <div className="space-y-2">
              <label className="text-xs font-black uppercase tracking-widest text-text-muted ml-1">Email Address</label>
              <input
                className="w-full bg-surface-strong selection:bg-primary/30 border border-border px-4 py-3 rounded-2xl outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all text-sm font-medium placeholder:text-text-muted/50"
                type="email"
                placeholder="you@university.edu"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>
            <div className="space-y-2">
              <div className="flex justify-between items-center ml-1">
                <label className="text-xs font-black uppercase tracking-widest text-text-muted">Password</label>
                {!isRegister && <button type="button" className="text-[10px] font-bold text-primary hover:underline uppercase tracking-wider transition-all">Forgot password?</button>}
              </div>
              <input
                className="w-full bg-surface-strong selection:bg-primary/30 border border-border px-4 py-3 rounded-2xl outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all text-sm font-medium placeholder:text-text-muted/50"
                type="password"
                placeholder="••••••••"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            {isRegister && (
              <div className="space-y-2">
                <label className="text-xs font-black uppercase tracking-widest text-text-muted ml-1 font-bold">I am a...</label>
                <div className="grid grid-cols-2 gap-3 p-1 bg-surface-strong rounded-2xl border border-border">
                  <button
                    type="button"
                    onClick={() => setRole("student")}
                    className={`py-2 text-xs font-black uppercase tracking-tighter rounded-xl transition-all ${role === "student" ? "bg-background text-primary shadow-sm" : "text-text-muted hover:text-text-main"}`}
                  >
                    Student
                  </button>
                  <button
                    type="button"
                    onClick={() => setRole("mentor")}
                    className={`py-2 text-xs font-black uppercase tracking-tighter rounded-xl transition-all ${role === "mentor" ? "bg-background text-primary shadow-sm" : "text-text-muted hover:text-text-main"}`}
                  >
                    Mentor
                  </button>
                </div>
              </div>
            )}

            <Button
              variant="primary"
              size="lg"
              className="w-full h-14 rounded-2xl text-md tracking-tight active:scale-[0.98] shadow-lg shadow-primary/25 group transition-transform duration-300"
              type="submit"
              loading={loading}
            >
              {isRegister ? "Create my account" : "Sign in to MentoAI"}
              <ChevronRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </Button>
          </form>

          <footer className="mt-8 text-center pt-6 border-t border-border/50">
            <p className="text-text-muted text-xs font-bold uppercase tracking-widest">
              {isRegister ? "Already part of the community?" : "New to the platform?"}
              <button
                type="button"
                className="ml-2 text-primary hover:underline transition-all"
                onClick={() => setIsRegister(!isRegister)}
              >
                {isRegister ? "Log in" : "Create account"}
              </button>
            </p>
          </footer>
        </div>
      </div>
    </main>
  );
}
