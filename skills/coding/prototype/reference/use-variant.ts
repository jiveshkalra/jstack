'use client';

/**
 * PROTOTYPE ONLY — throwaway. Delete when a variant wins.
 *
 * Edit VARIANTS and STORAGE_KEY. Everything else is fixed.
 * The first entry MUST be the untouched baseline.
 */
import { useCallback, useSyncExternalStore } from 'react';

export const VARIANTS = [
  { id: 'current', label: 'Current', thesis: 'Today’s UI — the baseline to beat.' },
  { id: 'a', label: 'A — <name>', thesis: '<one-line structural thesis>' },
  { id: 'b', label: 'B — <name>', thesis: '<one-line structural thesis>' },
  { id: 'c', label: 'C — <name>', thesis: '<one-line structural thesis>' },
  { id: 'd', label: 'D — <name>', thesis: '<one-line structural thesis>' },
] as const;

export type VariantId = (typeof VARIANTS)[number]['id'];

const STORAGE_KEY = 'prototype-<surface>-variant';
const PARAM = '<surface>';
const EVENT = 'prototype-<surface>-variant-change';

/** Scaffolding must be structurally incapable of shipping. */
export const variantsEnabled = process.env.NODE_ENV !== 'production';

function isVariantId(value: string | null): value is VariantId {
  return !!value && VARIANTS.some((v) => v.id === value);
}

/**
 * Pure: it only reads. Persisting a `?<surface>=b` link into storage is a write
 * and therefore belongs in `subscribe`, not here — `useSyncExternalStore` calls
 * this during render and on every store notification.
 */
function read(): VariantId {
  if (typeof window === 'undefined') return VARIANTS[0].id;
  // A `?<surface>=b` link wins on load so a variant is shareable, then persists
  // — the param alone would be lost on the first in-app navigation.
  const fromUrl = new URLSearchParams(window.location.search).get(PARAM);
  if (isVariantId(fromUrl)) return fromUrl;
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    return isVariantId(stored) ? stored : VARIANTS[0].id;
  } catch {
    return VARIANTS[0].id;
  }
}

/**
 * The variant lives in the URL and in `localStorage`, which are external
 * stores, so `useSyncExternalStore` models it. The older shape — `useState` on
 * the baseline plus an effect calling `setState(read())` — trips
 * `react-hooks/set-state-in-effect` (found 2026-09-18 on the Local SEO bench).
 * The server snapshot stays the baseline, so SSR and the first client render agree.
 */
function subscribe(onStoreChange: () => void): () => void {
  if (!variantsEnabled) return () => {};
  // One write, on subscribe: a shared `?<surface>=` link becomes the stored value.
  try {
    const fromUrl = new URLSearchParams(window.location.search).get(PARAM);
    if (isVariantId(fromUrl)) localStorage.setItem(STORAGE_KEY, fromUrl);
  } catch {
    // ignore private-mode failures
  }
  window.addEventListener(EVENT, onStoreChange);
  return () => window.removeEventListener(EVENT, onStoreChange);
}

function serverSnapshot(): VariantId {
  return VARIANTS[0].id;
}

export function useVariant() {
  const variant = useSyncExternalStore(subscribe, read, serverSnapshot);

  const setVariant = useCallback((next: VariantId) => {
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch {
      // ignore
    }
    const url = new URL(window.location.href);
    if (next === VARIANTS[0].id) url.searchParams.delete(PARAM);
    else url.searchParams.set(PARAM, next);
    window.history.replaceState(null, '', url.toString());
    window.dispatchEvent(new Event(EVENT));
  }, []);

  return { variant: variantsEnabled ? variant : VARIANTS[0].id, setVariant };
}
