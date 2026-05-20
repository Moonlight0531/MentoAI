"use client";

type RangeFieldProps = {
  id: string;
  label: string;
  hint?: string;
  value: number;
  minLabel?: string;
  maxLabel?: string;
  onChange: (value: number) => void;
};

export function RangeField({
  id,
  label,
  hint,
  value,
  minLabel = "Low",
  maxLabel = "High",
  onChange,
}: RangeFieldProps) {
  return (
    <div className="slider-card">
      <div className="slider-card__header">
        <div>
          <label htmlFor={id}>{label}</label>
          {hint ? <p className="field-hint">{hint}</p> : null}
        </div>
        <div className="slider-value" aria-live="polite">
          {value}
        </div>
      </div>
      <input
        id={id}
        type="range"
        min="1"
        max="5"
        step="1"
        value={value}
        onChange={(event) => onChange(Number(event.target.value))}
      />
      <div className="slider-scale" aria-hidden="true">
        <span>{minLabel}</span>
        <span>Balanced</span>
        <span>{maxLabel}</span>
      </div>
    </div>
  );
}
