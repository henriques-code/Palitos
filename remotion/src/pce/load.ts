import { useEffect, useState } from "react";
import { cancelRender, continueRender, delayRender, staticFile } from "remotion";
import type { Episode } from "./types";

const cache: Record<string, Promise<Episode>> = {};

export const episodeUrl = (id: string) => staticFile(`episodes/${id}/episode.json`);

export const fetchEpisode = (id: string): Promise<Episode> => {
  if (!cache[id]) {
    cache[id] = fetch(episodeUrl(id)).then((r) => {
      if (!r.ok) throw new Error(`episode.json de ${id} não encontrado (corre: python -m pce export …)`);
      return r.json() as Promise<Episode>;
    });
  }
  return cache[id];
};

/** Carrega o episódio uma vez por processo de render (delayRender até estar pronto). */
export const useEpisode = (id: string): Episode | null => {
  const [ep, setEp] = useState<Episode | null>(null);
  const [handle] = useState(() => delayRender(`a carregar o episódio ${id}`));
  useEffect(() => {
    fetchEpisode(id)
      .then((e) => {
        setEp(e);
        continueRender(handle);
      })
      .catch((err) => cancelRender(err));
  }, [id, handle]);
  return ep;
};
