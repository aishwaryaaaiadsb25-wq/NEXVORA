import { useCallback, useEffect, useEffectEvent, useState } from "react";

/**
 * Load data from the API. Re-runs when `key` changes or reload() is called.
 * `loading` is derived (no setState inside the effect body), so it is always accurate.
 */
export function useApi(fetcher, key) {
  const [version, setVersion] = useState(0);
  const [state, setState] = useState({ id: null, data: null, error: null });
  const id = `${key}#${version}`;
  const run = useEffectEvent(() => fetcher());

  useEffect(() => {
    let cancelled = false;
    run()
      .then((data) => !cancelled && setState({ id, data, error: null }))
      .catch((error) => !cancelled && setState({ id, data: null, error }));
    return () => {
      cancelled = true;
    };
  }, [id]);

  const reload = useCallback(() => setVersion((v) => v + 1), []);
  const current = state.id === id;
  return {
    data: current ? state.data : null,
    error: current ? state.error : null,
    loading: !current,
    reload,
  };
}
