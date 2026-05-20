import React from "react";

type SliderProps = {
  id: string;
  label: string;
  value: number;
  min?: number;
  max?: number;
  step?: number;
  minLabel?: string;
  maxLabel?: string;
  onChange: (value: number) => void;
};

export function Slider({
  id,
  label,
  value,
  min = 1,
  max = 5,
  step = 1,
  minLabel = "Low",
  maxLabel = "High",
  onChange,
}: SliderProps) {
  const percentage = ((value - min) / (max - min)) * 100;

  return (
    <div className="space-y-4 p-4 bg-surface-strong/50 rounded-xl border border-border/50 transition-colors hover:border-primary/30 group">
      <div className="flex justify-between items-center">
        <label htmlFor={id} className="text-sm font-bold text-text-main group-hover:text-primary transition-colors">
          {label}
        </label>
        <span className="flex items-center justify-center w-10 h-10 rounded-full bg-primary/10 text-primary font-bold shadow-inner">
          {value}
        </span>
      </div>

      <div className="relative pt-1">
        <input
          type="range"
          id={id}
          min={min}
          max={max}
          step={step}
          value={value}
          onChange={(e) => onChange(Number(e.target.value))}
          className="w-100 h-2 bg-border rounded-lg appearance-none cursor-pointer accent-primary"
          style={{
            background: `linear-gradient(to right, var(--primary) ${percentage}%, var(--border) ${percentage}%)`,
          }}
        />
        <div className="flex justify-between mt-2 text-[10px] font-bold uppercase tracking-wider text-text-muted">
          <span>{minLabel}</span>
          <span>Balanced</span>
          <span>{maxLabel}</span>
        </div>
      </div>
    </div>
  );
}
