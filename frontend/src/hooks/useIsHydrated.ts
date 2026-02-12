'use client';

import { useEffect, useState } from 'react';

/**
 * Custom hook to detect if the component is hydrated (client-side)
 */
export function useIsHydrated() {
  const [isHydrated, setIsHydrated] = useState(false);

  useEffect(() => {
    setIsHydrated(true);
  }, []);

  return isHydrated;
}