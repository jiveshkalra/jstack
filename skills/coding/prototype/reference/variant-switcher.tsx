'use client';

/**
 * PROTOTYPE ONLY — throwaway. Delete when a variant wins.
 *
 * THIS IS A FIXED SPEC. Do not restyle it, do not "improve" it, do not swap the
 * colours. Jivesh ruled on this control once. Change only the icon import if a
 * different surface glyph reads better.
 *
 * Deliberately dark, monospace, and dashed magenta so it can never be mistaken
 * for product UI.
 */
import { useEffect } from 'react';
import { ChevronLeft, ChevronRight, PanelLeft } from 'lucide-react';
import { VARIANTS, useVariant, variantsEnabled, type VariantId } from './use-variant';

export function VariantSwitcher() {
  const { variant, setVariant } = useVariant();

  const index = VARIANTS.findIndex((v) => v.id === variant);
  const current = VARIANTS[index] ?? VARIANTS[0];

  useEffect(() => {
    if (!variantsEnabled) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      // Never hijack arrows while the user is typing in the real app.
      const el = document.activeElement as HTMLElement | null;
      if (
        el &&
        (el.tagName === 'INPUT' ||
          el.tagName === 'TEXTAREA' ||
          el.tagName === 'SELECT' ||
          el.isContentEditable)
      ) {
        return;
      }
      e.preventDefault();
      const delta = e.key === 'ArrowRight' ? 1 : -1;
      const nextIndex =
        (VARIANTS.findIndex((v) => v.id === variant) + delta + VARIANTS.length) % VARIANTS.length;
      setVariant(VARIANTS[nextIndex].id as VariantId);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [variant, setVariant]);

  if (!variantsEnabled) return null;

  const step = (delta: number) => {
    const nextIndex = (index + delta + VARIANTS.length) % VARIANTS.length;
    setVariant(VARIANTS[nextIndex].id as VariantId);
  };

  return (
    <div className="pointer-events-none fixed inset-x-0 bottom-4 z-[100] flex justify-center">
      <div className="pointer-events-auto flex items-center gap-1 rounded-full border border-dashed border-fuchsia-400 bg-zinc-900/95 px-1.5 py-1.5 font-mono text-xs text-zinc-100 shadow-2xl backdrop-blur">
        <PanelLeft className="ml-2 h-3.5 w-3.5 text-fuchsia-400" />

        <button
          type="button"
          onClick={() => step(-1)}
          aria-label="Previous variant"
          className="rounded-full p-1.5 hover:bg-zinc-700"
        >
          <ChevronLeft className="h-4 w-4" />
        </button>

        <div className="min-w-[16rem] px-2 text-center leading-tight">
          <div className="font-semibold tracking-tight">{current.label}</div>
          <div className="text-[10px] text-zinc-400">{current.thesis}</div>
        </div>

        <button
          type="button"
          onClick={() => step(1)}
          aria-label="Next variant"
          className="rounded-full p-1.5 hover:bg-zinc-700"
        >
          <ChevronRight className="h-4 w-4" />
        </button>

        <div className="mx-1 h-5 w-px bg-zinc-700" />

        <div className="flex items-center gap-0.5 pr-1">
          {VARIANTS.map((v) => (
            <button
              key={v.id}
              type="button"
              onClick={() => setVariant(v.id as VariantId)}
              title={v.thesis}
              className={`rounded-full px-2 py-1 uppercase transition-colors ${
                v.id === variant
                  ? 'bg-fuchsia-500 text-white'
                  : 'text-zinc-400 hover:bg-zinc-700 hover:text-zinc-100'
              }`}
            >
              {v.id === VARIANTS[0].id ? 'now' : v.id}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
